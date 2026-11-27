# Module 04: RAG Architecture & Retrieval Engineering

> **Basic RAG** is: split documents, embed them, take the top 5, paste into a prompt.
> **RAG engineering** is: knowing *why* that fails, and having a measured answer for every stage.

**Prerequisites:** Python, basic LLM API usage, a rough idea of what embeddings are
**Time to complete:** about 90 minutes
**Difficulty:** Intermediate
**Outcome:** You can design, build, debug, and evaluate a production-grade retrieval pipeline, and justify each trade-off.

---

## Table of Contents

1. [Introduction: Most RAG Failures Are Retrieval Failures](#introduction-most-rag-failures-are-retrieval-failures)
2. [RAG Architecture](#rag-architecture)
3. [Ingestion Pipelines](#ingestion-pipelines)
4. [Document Loaders and Parsing](#document-loaders-and-parsing)
5. [Cleaning and Normalization](#cleaning-and-normalization)
6. [Chunking Strategies](#chunking-strategies)
7. [Chunk Size and Overlap](#chunk-size-and-overlap)
8. [Metadata Design](#metadata-design)
9. [Embedding Models and Embedding Spaces](#embedding-models-and-embedding-spaces)
10. [Similarity Metrics](#similarity-metrics)
11. [Vector Databases and Indexes](#vector-databases-and-indexes)
12. [Retrieval Algorithms: Dense, Sparse, BM25, Hybrid](#retrieval-algorithms-dense-sparse-bm25-hybrid)
13. [Query Transformation](#query-transformation)
14. [Reranking](#reranking)
15. [Context Construction and Compression](#context-construction-and-compression)
16. [Search Quality: Measuring Retrieval](#search-quality-measuring-retrieval)
17. [Retrieval Optimization and Trade-offs](#retrieval-optimization-and-trade-offs)
18. [Reference Pipeline](#reference-pipeline)
19. [Self-Check](#self-check)
20. [Summary & Next Steps](#summary--next-steps)

---

## Introduction: Most RAG Failures Are Retrieval Failures

When a RAG app gives a bad answer, the instinct is to blame the model and try a bigger one. Usually that is the wrong diagnosis.

A RAG answer can only be as good as the context it was given. There are really only three ways it goes wrong:

| Failure | What Happened | Where the Fix Lives |
|---|---|---|
| **The right chunk was never in the index** | Bad parsing, bad chunking, missing document | Ingestion |
| **The right chunk was in the index but not retrieved** | Weak embeddings, wrong search method, bad query | Retrieval |
| **The right chunk was retrieved but the model misused it** | Buried in noise, contradicted, truncated | Context construction and generation |

Only the **third** is a model problem. The first two are **engineering** problems, and they are the majority.

> **The mental model for this module:** RAG is a **search engine** with a language model bolted on the end. Treat it like one. Search engines are built with indexing pipelines, ranking stages, and relentless measurement.

**The analogy:** A brilliant lawyer (the LLM) with a terrible paralegal (the retriever). If the paralegal brings the wrong files, the lawyer's brilliance does not help. Hiring a smarter lawyer is the most expensive way to fix it.

**Our goal:**

- Understand every stage of the pipeline and what can go wrong.
- Make each decision (chunk size, embedding model, search method) **on evidence**, not vibes.
- Build the habit of **measuring retrieval separately from generation**.

---

## RAG Architecture

A RAG system has **two pipelines** that meet at the vector index:

- **Offline (write path):** runs when documents change. Slow is fine. Quality matters most.
- **Online (read path):** runs on every question. Latency and cost matter.

### Mermaid Diagram 1: The Two Pipelines

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Arial, Helvetica, sans-serif',
    'fontSize': '16px',
    'primaryColor': '#e2e8f0',
    'primaryTextColor': '#0f172a',
    'primaryBorderColor': '#334155',
    'lineColor': '#94a3b8',
    'textColor': '#0f172a',
    'edgeLabelBackground': '#ffffff',
    'clusterBkg': '#f1f5f9',
    'clusterBorder': '#334155',
    'titleColor': '#0f172a'
  },
  'flowchart': { 'nodeSpacing': 60, 'rankSpacing': 70, 'padding': 30, 'htmlLabels': true }
}}%%
flowchart TB
    classDef off   fill:#bfdbfe,stroke:#1e3a8a,stroke-width:2px,color:#0f172a
    classDef on    fill:#bbf7d0,stroke:#14532d,stroke-width:2px,color:#0f172a
    classDef store fill:#fde68a,stroke:#78350f,stroke-width:3px,color:#0f172a
    classDef model fill:#ddd6fe,stroke:#4c1d95,stroke-width:3px,color:#0f172a
    classDef endpt fill:#e2e8f0,stroke:#0f172a,stroke-width:3px,color:#0f172a

    subgraph OFF["OFFLINE: INGESTION (runs when documents change)"]
        direction TB
        A1["<b>Load</b><br/>Files, web, databases,<br/>APIs"]:::off
        A2["<b>Parse</b><br/>Text, tables, structure"]:::off
        A3["<b>Clean and normalize</b>"]:::off
        A4["<b>Chunk</b><br/>Split into retrievable units"]:::off
        A5["<b>Enrich</b><br/>Metadata, titles,<br/>summaries"]:::off
        A6["<b>Embed and index</b><br/>Dense vectors +<br/>keyword index"]:::off
        A1 --> A2 --> A3 --> A4 --> A5 --> A6
    end

    IDX[("<b>SEARCH INDEX</b><br/>Vector index + BM25 index<br/>+ metadata store")]:::store

    subgraph ON["ONLINE: QUERY (runs on every question)"]
        direction TB
        B0["<b>User question</b>"]:::endpt
        B1["<b>Query transformation</b><br/>Rewrite, expand,<br/>decompose"]:::on
        B2["<b>Retrieve</b><br/>Dense + sparse, with<br/>metadata filters"]:::on
        B3["<b>Rerank</b><br/>Cross-encoder over<br/>top candidates"]:::on
        B4["<b>Build context</b><br/>Dedupe, order,<br/>compress, cite"]:::on
        B5["<b>LLM generates</b><br/>Grounded answer"]:::model
        B0 --> B1 --> B2 --> B3 --> B4 --> B5
    end

    A6 --> IDX
    IDX <--> B2
```

**What to notice:**

- Quality decisions are **baked in at ingestion**. If a table was parsed into garbage, no reranker can rescue it.
- The online path is a **funnel**: retrieve wide (high recall), then narrow (high precision).
- The index holds **more than vectors**: a keyword index and metadata are first-class citizens.

---

## Ingestion Pipelines

An ingestion pipeline turns messy real-world sources into clean, searchable chunks. Treat it like a **data engineering pipeline**, not a notebook cell.

### Properties of a production-grade pipeline

| Property | Why It Matters |
|---|---|
| **Idempotent** | Re-running it does not create duplicates. Use stable chunk IDs (for example, a hash of source + position + content). |
| **Incremental** | Only reprocess documents that changed. Track content hashes. |
| **Deletion-aware** | When a source document is removed or updated, its old chunks must go too. |
| **Observable** | Log counts, failures, and parse quality per document. Silent failures become silent bad answers. |
| **Versioned** | Record the parser, chunker, and embedding model versions used for each chunk, so you can re-index deliberately. |
| **Replayable** | Keep raw parsed output so you can re-chunk without re-parsing. |

### A minimal incremental ingestion skeleton

```python
import hashlib
from dataclasses import dataclass, field

@dataclass
class Chunk:
    id: str
    text: str
    metadata: dict = field(default_factory=dict)

def content_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

def ingest_document(doc, state_store, parser, chunker, embedder, index):
    """
    state_store: remembers the last-seen hash per document id
    """
    parsed = parser(doc)                      # structured text, not just a string
    new_hash = content_hash(parsed.text)

    if state_store.get(doc.id) == new_hash:
        return "skipped (unchanged)"

    index.delete(filter={"doc_id": doc.id})   # remove stale chunks first

    chunks = chunker(parsed)
    vectors = embedder([c.text for c in chunks])

    index.upsert([
        {"id": c.id, "vector": v, "text": c.text, "metadata": c.metadata}
        for c, v in zip(chunks, vectors)
    ])
    state_store.set(doc.id, new_hash)
    return f"indexed {len(chunks)} chunks"
```

> **Note:** `parser`, `chunker`, `embedder`, `state_store`, and `index` are placeholders for whichever libraries you choose. The structure (hash, delete stale, rebuild, record) is the lesson.

---

## Document Loaders and Parsing

**Loading** gets the bytes. **Parsing** extracts meaning from them. Parsing is where most silent quality loss happens.

### Common sources and their traps

| Source | Typical Trap | What To Do |
|---|---|---|
| **Digital PDFs** | Multi-column layouts read in the wrong order; headers and footers repeated on every page | Use a layout-aware parser; strip repeating headers and footers |
| **Scanned PDFs / images** | No text layer at all | OCR, then verify quality |
| **Tables** | Flattened into unreadable text, so rows lose their column headers | Extract as structured data; serialize rows with headers (for example, Markdown or "column: value" text) |
| **HTML / web pages** | Navigation, ads, cookie banners dominate the text | Extract the main content; keep headings |
| **Word / PowerPoint** | Slide text without speaker notes; tracked changes | Decide explicitly what to include |
| **Code / Markdown** | Splitting mid-function or mid-code-block | Split on syntax boundaries |
| **Databases / APIs** | Rows are not prose | Convert records to descriptive text with field names |
| **Chat / email threads** | Quoted replies repeat the same text many times | Remove quoted history; keep author and timestamp |

### The most important parsing rule

> **Preserve structure.** Headings, lists, tables, and page numbers carry meaning. A parser that returns one giant string has thrown away the information you need for good chunking and good citations.

Prefer a parser that outputs **structured elements** (title, heading, paragraph, table, list item) with their page numbers, rather than plain text.

### Tables deserve special attention

A table row such as `4.2 | 3.1 | 7.8` is meaningless without its headers. Make each retrievable unit self-describing:

```python
def table_row_to_text(headers: list[str], row: list[str], table_title: str) -> str:
    pairs = ", ".join(f"{h}: {v}" for h, v in zip(headers, row))
    return f"{table_title} | {pairs}"

# "Quarterly Revenue | Quarter: Q3 2025, Region: EMEA, Revenue: $4.2M, Growth: 3.1%"
```

### A quick parsing health check

Before indexing a new document type, **read a sample of parsed output with your own eyes.** Look for: scrambled reading order, repeated headers, missing tables, strange characters, and text split mid-sentence. Ten minutes here saves days of tuning later.

---

## Cleaning and Normalization

Cleaning removes noise. Normalization makes equivalent text look equivalent. Both improve embedding and keyword matching.

### What to clean

- **Boilerplate:** headers, footers, page numbers, legal disclaimers repeated on every page.
- **Navigation and UI text** from scraped pages.
- **Duplicated content:** exact duplicates and near-duplicates (the same paragraph copied across ten documents will crowd your top-k).
- **Hyphenation artifacts** from PDF line breaks (`informa-\ntion`).
- **Excess whitespace and broken line breaks** inside sentences.

### What to normalize

- **Unicode normalization** (for example, NFKC) so look-alike characters compare equal.
- **Consistent encoding** and removal of control and zero-width characters.
- **Dates, units, and names** in a consistent format where it helps (for example, `2025-03-04`).
- **Casing:** be careful. Lowercasing helps keyword search but can hurt entity recognition. Often keep the original text for display and a normalized form for the keyword index.

### Do not over-clean

Aggressive cleaning can **destroy signal**: stripping numbers from a financial report, removing punctuation from code, or deleting "boilerplate" that is actually a legal clause. Keep the raw version and log what you removed.

```python
import re
import unicodedata

ZERO_WIDTH = re.compile(r"[\u200b\u200c\u200d\u2060\ufeff]")

def clean_text(text: str) -> str:
    text = unicodedata.normalize("NFKC", text)
    text = ZERO_WIDTH.sub("", text)
    text = re.sub(r"-\n(\w)", r"\1", text)          # fix hyphenated line breaks
    text = re.sub(r"(?<!\n)\n(?!\n)", " ", text)     # join soft line breaks
    text = re.sub(r"[ \t]+", " ", text)              # collapse spaces
    text = re.sub(r"\n{3,}", "\n\n", text)           # collapse blank lines
    return text.strip()
```

> **Security tie-in:** sanitizing hidden text and scanning for injected instructions belongs in this stage too. See **Module 03: RAG & Vector Database Security**.

---

## Chunking Strategies

**Why chunk at all?** Because you cannot embed a 300-page manual as one vector (the meaning gets averaged into mush), and you cannot paste it all into the prompt.

**The core tension:**

- **Small chunks** are precise (one idea per vector) but lose context ("it" and "the policy" have no referent).
- **Large chunks** carry context but blur many topics into one vector and waste prompt tokens.

> **The retrievable unit and the readable unit do not have to be the same size.** Several advanced strategies below exploit exactly that.

### Strategy Comparison

| Strategy | How It Works | Strengths | Weaknesses | Use When |
|---|---|---|---|---|
| **Fixed-size** | Split every N characters or tokens | Trivial, predictable | Cuts mid-sentence and mid-idea | Quick baseline only |
| **Recursive** | Try paragraph breaks, then line breaks, then sentences, then words until chunks fit | Respects natural boundaries; good default | Still structure-blind | General prose, a strong first choice |
| **Sentence-based** | Group whole sentences up to a size limit | Never cuts a sentence | Sentences vary wildly in size | Clean prose, FAQs |
| **Structure-aware** | Split on headings, sections, list items, table boundaries | Preserves document logic; enables section titles as context | Needs good parsing | Manuals, policies, docs, legal, wikis |
| **Semantic** | Start a new chunk where embedding similarity between adjacent sentences drops | Topic-coherent chunks | Extra compute; can produce uneven sizes; needs tuning | Long, loosely structured text |
| **Sliding window** | Fixed windows with overlap | Reduces boundary losses | Index bloat, duplicate results | Transcripts, logs |
| **Parent-child (small-to-big)** | Embed small child chunks, return the larger parent for context | Precise matching **and** rich context | More storage and bookkeeping | Long documents, a very good general upgrade |
| **Hierarchical / summary** | Index section summaries and detailed chunks at multiple levels | Handles broad and narrow questions | Complex; summaries can lose detail | Large knowledge bases |
| **Code-aware** | Split on functions, classes, and modules | Keeps code units intact | Language-specific | Code search |
| **Proposition / atomic** | Rewrite text into standalone factual statements | Very precise retrieval | Expensive (LLM per chunk); risk of rewriting errors | High-precision fact lookup |

### A recursive chunker from scratch (so you understand what libraries do)

```python
def recursive_split(text: str, max_chars: int = 1200,
                    separators=("\n\n", "\n", ". ", " ")) -> list[str]:
    if len(text) <= max_chars:
        return [text]

    for sep in separators:
        if sep in text:
            parts = text.split(sep)
            chunks, current = [], ""
            for part in parts:
                candidate = current + (sep if current else "") + part
                if len(candidate) <= max_chars:
                    current = candidate
                else:
                    if current:
                        chunks.append(current)
                    # a single part may itself be too long: recurse with finer separators
                    if len(part) > max_chars:
                        chunks.extend(recursive_split(part, max_chars, separators[separators.index(sep) + 1:]))
                        current = ""
                    else:
                        current = part
            if current:
                chunks.append(current)
            return chunks

    # no separator found: hard split
    return [text[i:i + max_chars] for i in range(0, len(text), max_chars)]
```

In real projects, use a maintained splitter (for example, a recursive character or markdown-header splitter from a library) rather than maintaining your own. Understand the idea first.

### Parent-child retrieval in a nutshell

```python
# Ingestion: store small children for matching, keep a pointer to the parent
for parent in split_by_section(doc):                 # e.g. ~1500-3000 tokens
    parent_id = store_parent(parent)
    for child in recursive_split(parent.text, 400):  # e.g. ~200-400 tokens
        index.upsert(vector=embed(child), payload={"parent_id": parent_id, "text": child})

# Query: match on children, answer from parents
child_hits = index.search(embed(query), top_k=20)
parent_ids = dedupe_preserving_order(h.payload["parent_id"] for h in child_hits)[:4]
context_docs = [load_parent(pid) for pid in parent_ids]
```

### Add context to every chunk (contextual chunking)

A chunk that says *"The limit is 30 days."* is useless on its own. Prepend a short **context header** before embedding:

```text
Document: Employee Handbook > Leave Policy > Parental Leave
Text: The limit is 30 days. ...
```

Section titles, document names, and a one-line LLM-written situating summary can all improve retrieval noticeably, at the cost of slightly longer chunks and extra ingestion compute.

---

## Chunk Size and Overlap

There is **no universally correct chunk size.** Anyone quoting one number without asking about your data is guessing.

### Starting points (to be tested, not trusted)

| Content Type | Reasonable Starting Range | Reasoning |
|---|---|---|
| FAQs, short answers | Natural unit (one Q&A) | The structure already defines the unit |
| General prose, docs | ~200-500 tokens | Enough for one idea plus context |
| Technical manuals, legal | ~400-800 tokens, structure-aware | Clauses and sections need context |
| Transcripts, chat | Windows by speaker turn or time, with overlap | Meaning spans turns |
| Code | One function or class | Syntax unit |

### Overlap

Overlap repeats a slice of the previous chunk at the start of the next one, so an idea that straddles a boundary survives in at least one chunk.

- A common starting point is roughly **10-20% overlap**.
- **Too little:** ideas get severed at boundaries.
- **Too much:** index bloat, duplicate retrieved chunks, higher cost, and top-k filled with near-copies.
- Structure-aware chunking **often needs little or no overlap**, because boundaries already fall at natural breaks.

### Trade-off table

| If you increase chunk size... | Effect |
|---|---|
| Retrieval precision | Tends to go **down** (more topics per vector) |
| Context per hit | Goes **up** |
| Prompt tokens per query | Goes **up** (cost and latency) |
| Index size | Goes **down** (fewer vectors) |
| Risk of "lost in the middle" | Goes **up** |

### How to choose: run an experiment

1. Build a **golden evaluation set** (see [Search Quality](#search-quality-measuring-retrieval)).
2. Index the same corpus with 3-4 chunk configurations.
3. Compare **Recall@k and MRR**, plus end-to-end answer quality.
4. Pick the best on **your** data, then re-check when the corpus changes.

> **Rule:** if you cannot measure it, do not tune it.

Also respect the **embedding model's input limit.** Text beyond the maximum input length is typically truncated silently, so the tail of an oversized chunk is simply not represented in its vector.

---

## Metadata Design

Metadata turns a vector pile into a **queryable knowledge base**. Design it deliberately, before you ingest a million chunks.

### What metadata is for

| Purpose | Example Fields |
|---|---|
| **Filtering** (narrow the search space) | `doc_type`, `product`, `department`, `language`, `date`, `version` |
| **Access control** (see Module 03) | `tenant_id`, `allowed_groups` |
| **Citation and traceability** | `source_url`, `title`, `page`, `section_path`, `chunk_index` |
| **Ranking signals** | `published_at`, `last_updated`, `authority_score`, `trust_level` |
| **Operations** | `doc_id`, `content_hash`, `embedding_model`, `chunker_version`, `ingested_at` |
| **Parent-child links** | `parent_id`, `prev_chunk_id`, `next_chunk_id` |

### A sample chunk record

```json
{
  "id": "handbook_v3:sec_4_2:chunk_007",
  "text": "Employees accrue 1.5 days of leave per month...",
  "metadata": {
    "doc_id": "handbook_v3",
    "title": "Employee Handbook",
    "section_path": "Leave Policy > Annual Leave",
    "page": 14,
    "doc_type": "policy",
    "language": "en",
    "version": "3.0",
    "effective_date": "2025-01-01",
    "supersedes": "handbook_v2",
    "tenant_id": "acme",
    "allowed_groups": ["all-employees"],
    "parent_id": "handbook_v3:sec_4_2",
    "embedding_model": "my-embedder-v2",
    "chunker_version": "recursive-1.3",
    "content_hash": "9f2c..."
  }
}
```

### Metadata design principles

- **Design for the filters users actually need.** Interview users: "Do they ask about a specific product? A date range? A region?"
- **Keep values consistent.** `"HR"`, `"hr"`, and `"Human Resources"` are three different filter values. Use controlled vocabularies.
- **Store dates as real dates** so range filters work.
- **Handle versions explicitly.** Outdated policies are a classic source of confidently wrong answers. Mark current versus superseded, and filter or down-rank old ones.
- **Do not over-index.** Every filterable field costs storage and can slow filtered search in some databases. Add fields for a reason.
- **Record the pipeline version** on each chunk so you can find and re-index what is stale.

### Pre-filter versus post-filter

| Approach | How It Works | Caveat |
|---|---|---|
| **Pre-filter** | Restrict candidates by metadata, then search | Most accurate; support and performance vary by database |
| **Post-filter** | Search first, then discard non-matching results | Can return **fewer than k** results (or none) if most hits get filtered out |

If you see queries returning too few results under filters, check whether your database is post-filtering.

---

## Embedding Models and Embedding Spaces

### What an embedding is

An embedding model maps text to a point in a high-dimensional space (commonly hundreds to a few thousand dimensions) such that **texts with similar meaning land near each other**.

**The analogy:** A giant library where books are shelved by *meaning* instead of by title. "How do I reset my password?" sits next to "I forgot my login," even though they share almost no words.

### Properties of an embedding space worth understanding

- **It is learned, not universal.** "Near" means whatever the model was trained to treat as near. A model trained mostly on web text may not know your internal jargon.
- **Different models produce incompatible spaces.** Vectors from model A and model B cannot be compared. Changing the embedding model means **re-embedding everything**.
- **Queries and documents are different kinds of text.** Questions are short and interrogative; documents are long and declarative. Many models are **asymmetric** and expect different prefixes or instructions for queries versus documents. Follow the model's documentation exactly, because getting this wrong silently degrades results.
- **Dimension is a trade-off.** Higher dimensions can capture more nuance but cost more storage, memory, and search time. Some models support truncating vectors to fewer dimensions with modest quality loss.
- **Embeddings struggle with some things:** exact identifiers (part numbers, error codes), rare names, negation ("covered" versus "not covered"), and precise numbers. This is why sparse search and hybrid retrieval exist.

### How to choose an embedding model

| Factor | Question To Ask |
|---|---|
| **Quality on your domain** | How does it score on *your* golden set, not just on public leaderboards? |
| **Language coverage** | Does it handle every language in your corpus (and cross-lingual queries)? |
| **Max input length** | Does it cover your chunk size without truncation? |
| **Dimension and cost** | What are the storage, latency, and per-token costs at your scale? |
| **Hosting** | API (convenient, data leaves your network) or self-hosted (control, ops burden)? |
| **Stability** | Will the provider deprecate it? Re-embedding millions of chunks is real work. |
| **Domain fit** | Is there a domain-specific model (code, legal, biomedical), or can you fine-tune? |

> **Rule:** public benchmarks shortlist candidates. **Your own evaluation set** decides.

### Practical rules

- **Pin the model name and version** in your metadata and config.
- **Use the same model** (and same preprocessing) for documents and queries.
- **Normalize vectors** if your similarity metric assumes it (next section).
- **Batch** embedding calls for ingestion throughput.
- **Plan for migration:** store enough to re-embed (raw chunk text), and consider building the new index alongside the old, then switching.

---

## Similarity Metrics

How do we measure "near"? Three common choices.

| Metric | Measures | Range / Direction | Notes |
|---|---|---|---|
| **Cosine similarity** | The **angle** between vectors (ignores length) | -1 to 1, higher is more similar | Most common default for text embeddings |
| **Dot product** | Angle **and** length | Unbounded, higher is more similar | Fast; equals cosine if vectors are normalized |
| **Euclidean (L2) distance** | Straight-line distance | 0 and up, **lower** is more similar | Equivalent in ranking to cosine for normalized vectors |

**Key fact:** for **unit-length (normalized)** vectors, cosine similarity, dot product, and L2 distance all produce the **same ranking**. Normalizing once at ingestion lets you use the fastest metric (dot product).

```python
import numpy as np

def cosine(a, b):
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))

def l2_normalize(v):
    return v / np.linalg.norm(v)

a, b = np.random.randn(768), np.random.randn(768)
a_n, b_n = l2_normalize(a), l2_normalize(b)

print(cosine(a, b))             # cosine on raw vectors
print(float(np.dot(a_n, b_n)))  # same value: dot product of normalized vectors
```

### Pitfalls

- **Use the metric the model was trained for.** The model documentation says which. A mismatch degrades quality.
- **Scores are not probabilities.** A cosine of 0.78 does not mean "78% relevant," and score scales differ between models. Compare scores **within a model and a query**, not across models.
- **Fixed score thresholds are fragile.** If you cut off at "similarity > 0.8," recheck whenever you change models or chunking. For "no good answer" detection, calibrate on your own data.
- **Raw similarity scores can leak information** to untrusted users (Module 03). Do not expose them unnecessarily.

---

## Vector Databases and Indexes

### Why not just compare against every vector?

**Exact (brute-force) search** compares the query to every vector. It is perfectly accurate and fine up to roughly hundreds of thousands of vectors, depending on dimension and hardware. Beyond that, latency grows linearly, so we use **Approximate Nearest Neighbor (ANN)** indexes: a little accuracy traded for a big speedup.

### Common index types

| Index | Idea | Strengths | Trade-offs |
|---|---|---|---|
| **Flat (exact)** | Compare against everything | 100% recall, no tuning | Slow at scale |
| **HNSW** | Layered proximity graph; hop toward the query | Excellent speed and recall; popular default | High memory use; slower builds; tuning parameters |
| **IVF** | Cluster vectors, search only the nearest clusters | Lower memory; scales well | Recall depends on how many clusters you probe |
| **PQ / quantization** | Compress vectors into compact codes | Huge memory savings | Some accuracy loss; often combined with IVF |
| **Disk-based ANN** | Keep most of the index on SSD | Billions of vectors, lower cost | Higher latency; more complex |

### The three-way ANN trade-off

```text
          Recall (accuracy)
              /\
             /  \
            /    \
   Latency /______\ Memory / Cost
```

You can usually have two of the three. Index parameters (for example, HNSW's graph connectivity and search breadth) are the dials. Always measure **recall versus an exact search** on a sample, so you know how much accuracy the ANN index is costing you.

### Choosing a vector database

You are choosing a **datastore**, so evaluate it like one.

| Question | Why It Matters |
|---|---|
| **How many vectors, now and in two years?** | Determines index type and hardware |
| **Do you need hybrid (dense + keyword) search natively?** | Saves building and syncing a separate keyword engine |
| **How good is metadata filtering?** | Pre-filter support and speed under filters |
| **Do you already run Postgres?** | A vector extension (such as pgvector) may be the simplest path, with transactions, SQL joins, and row-level security |
| **Managed or self-hosted?** | Ops burden versus control and data residency |
| **Multi-tenancy model?** | Namespaces, collections, or separate clusters (Module 03) |
| **Update and delete behavior?** | Some indexes handle frequent updates better than others |
| **Cost model** | Per-vector, per-query, or per-node pricing changes the math |

Common options include **pgvector** (Postgres), **Qdrant**, **Weaviate**, **Milvus**, **Pinecone** (managed), **Elasticsearch/OpenSearch** (strong at hybrid), and **FAISS** (a library for in-process search). **Chroma** and similar tools are popular for prototyping.

> **Honest advice:** for many teams, "the database we already operate" beats "the fanciest vector database." Retrieval quality is mostly decided by chunking, embeddings, hybrid search, and reranking, not the index brand.

---

## Retrieval Algorithms: Dense, Sparse, BM25, Hybrid

### Dense retrieval

Embed the query, find the nearest document vectors.

- **Strength:** matches **meaning**, handles paraphrase and vocabulary mismatch ("car" versus "automobile").
- **Weakness:** can miss **exact terms** (IDs, error codes, acronyms, rare names), and it is a black box when it fails.

### Sparse retrieval

Represent text as **word-level features** and match on shared terms. The classic form is an **inverted index**: for each word, a list of documents containing it.

- **Strength:** excellent at exact matches, rare terms, identifiers, and explainability ("it matched these words").
- **Weakness:** no understanding of synonyms or paraphrase.

### BM25

**BM25** is the standard sparse ranking function. It scores a document for a query by combining three ideas:

1. **Term frequency:** more occurrences of a query word is better, with **diminishing returns** (the 10th mention adds less than the 2nd).
2. **Inverse document frequency (IDF):** rare words matter more than common ones ("kubernetes" says more than "the").
3. **Length normalization:** a short document with a match is more meaningful than a long one that mentions it in passing.

A simplified view of the formula:

```text
score(D, Q) = sum over each query term t of:

    IDF(t) * ( tf(t,D) * (k1 + 1) ) / ( tf(t,D) + k1 * (1 - b + b * |D| / avgdl) )

  tf(t,D) = how often term t appears in document D
  |D|     = length of D;  avgdl = average document length
  k1      = term-frequency saturation (often ~1.2 to 2.0)
  b       = length normalization strength (often ~0.75)
```

You rarely need to tune `k1` and `b` first, but knowing they exist helps when a keyword index behaves oddly on very short or very long chunks.

```python
from rank_bm25 import BM25Okapi   # pip install rank-bm25

corpus = [
    "Error E-4012 occurs when the payment gateway times out",
    "How to reset your password from the login page",
    "Refund policy for annual subscriptions",
]
tokenized = [doc.lower().split() for doc in corpus]
bm25 = BM25Okapi(tokenized)

query = "what does error E-4012 mean".lower().split()
scores = bm25.get_scores(query)
print(scores)   # the first document wins on the exact token "e-4012"
```

> **Tokenization matters for BM25.** Decide how to treat hyphens, case, punctuation, and stemming, and use the **same analyzer** at index time and query time.

### Dense versus sparse at a glance

| | Dense | Sparse (BM25) |
|---|---|---|
| **Matches** | Meaning | Exact words |
| **Great at** | Paraphrase, natural-language questions | IDs, codes, names, jargon |
| **Fails at** | Rare identifiers, exact phrases, negation | Synonyms, vocabulary mismatch |
| **Needs training data** | Pre-trained model | No |
| **Explainable** | Poorly | Yes |
| **Index cost** | Vector index (memory-hungry) | Inverted index (cheap) |

### Hybrid search

Run **both**, then merge. The two methods fail in **different** places, so combining them improves **recall** substantially on most real corpora.

### Mermaid Diagram 2: Hybrid Retrieval Funnel

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Arial, Helvetica, sans-serif',
    'fontSize': '16px',
    'primaryColor': '#e2e8f0',
    'primaryTextColor': '#0f172a',
    'primaryBorderColor': '#334155',
    'lineColor': '#94a3b8',
    'textColor': '#0f172a',
    'edgeLabelBackground': '#ffffff'
  },
  'flowchart': { 'nodeSpacing': 60, 'rankSpacing': 70, 'padding': 30, 'htmlLabels': true }
}}%%
flowchart TB
    classDef q    fill:#e2e8f0,stroke:#0f172a,stroke-width:3px,color:#0f172a
    classDef dense fill:#bfdbfe,stroke:#1e3a8a,stroke-width:2px,color:#0f172a
    classDef sparse fill:#fde68a,stroke:#78350f,stroke-width:2px,color:#0f172a
    classDef merge fill:#bbf7d0,stroke:#14532d,stroke-width:2px,color:#0f172a
    classDef rank  fill:#ddd6fe,stroke:#4c1d95,stroke-width:3px,color:#0f172a

    Q["<b>QUERY</b><br/>(after rewriting)"]:::q
    D["<b>Dense search</b><br/>Embed query, nearest vectors<br/>Top 50 candidates"]:::dense
    S["<b>Sparse search (BM25)</b><br/>Keyword matching<br/>Top 50 candidates"]:::sparse
    F["<b>Fuse rankings</b><br/>Reciprocal Rank Fusion<br/>Deduplicate<br/>About 20 to 100 candidates"]:::merge
    R["<b>Rerank</b><br/>Cross-encoder scores<br/>each query + chunk pair<br/>Keep top 5 to 10"]:::rank
    C["<b>Build context</b><br/>Order, compress, cite"]:::merge

    Q --> D
    Q --> S
    D --> F
    S --> F
    F --> R
    R --> C
```

**The funnel idea:** early stages are **cheap and wide** (optimize recall: do not lose the right chunk). Later stages are **expensive and narrow** (optimize precision: put the best chunks first).

### Merging results: Reciprocal Rank Fusion (RRF)

Dense scores and BM25 scores live on **different scales**, so adding them directly is unreliable. **RRF** ignores raw scores and uses only **rank positions**:

```text
RRF_score(doc) = sum over each ranked list of  1 / (k + rank_in_that_list)      (k is often ~60)
```

```python
from collections import defaultdict

def reciprocal_rank_fusion(ranked_lists: list[list[str]], k: int = 60, top_n: int = 50):
    scores = defaultdict(float)
    for ranking in ranked_lists:
        for rank, doc_id in enumerate(ranking, start=1):
            scores[doc_id] += 1.0 / (k + rank)
    fused = sorted(scores.items(), key=lambda kv: kv[1], reverse=True)
    return [doc_id for doc_id, _ in fused[:top_n]]

dense_ids  = ["d7", "d2", "d9", "d1"]
sparse_ids = ["d2", "d5", "d7", "d8"]
print(reciprocal_rank_fusion([dense_ids, sparse_ids]))
# d2 and d7 float to the top because both methods like them
```

**Why RRF is popular:** no score calibration, robust, tiny to implement. An alternative is **weighted score fusion** (normalize each score, then combine with weights), which can edge out RRF when tuned but is more fragile.

### Other retrieval ideas worth knowing

| Technique | Idea |
|---|---|
| **Learned sparse (for example, SPLADE-style)** | A neural model produces weighted keyword expansions, keeping an inverted index but adding some semantic matching |
| **Multi-vector / late interaction (ColBERT-style)** | One vector per token, fine-grained matching; strong quality, higher storage |
| **MMR (Maximal Marginal Relevance)** | Re-select results to balance relevance with diversity, reducing near-duplicates |
| **Metadata-routed retrieval** | Classify the query first, then search only the relevant collection or filter |
| **Graph-based retrieval** | Use entity and relationship links to answer multi-hop questions |

---

## Query Transformation

Users do not write good search queries. They write fragments, pronouns, and follow-ups ("what about the second one?"). **Transform the query before searching.**

### Techniques

| Technique | What It Does | Helps With | Cost |
|---|---|---|---|
| **Query rewriting** | LLM turns the raw input into a standalone, search-friendly query, resolving pronouns using chat history | Conversational follow-ups, vague phrasing | One LLM call |
| **Multi-query retrieval** | Generate several paraphrases or angles, search each, fuse the results | Vocabulary mismatch; improves recall | One LLM call plus N searches |
| **Query decomposition** | Split a complex question into sub-questions, retrieve for each | Multi-part or multi-hop questions | One LLM call plus N searches, more complex flow |
| **HyDE (hypothetical document)** | LLM writes a *hypothetical answer*, and you embed **that** | Short queries where the question and answer look very different | One LLM call; can hallucinate off-target |
| **Step-back prompting** | Ask a broader, more general question first | Questions needing background principles | One LLM call |
| **Query routing** | Decide which index, collection, or tool should handle the query | Multi-source systems | Classifier or LLM call |
| **Entity and filter extraction** | Pull dates, products, and names out of the question into metadata filters | Filtered corpora | LLM or rules |

### Query rewriting with chat history

```python
REWRITE_PROMPT = """Rewrite the user's latest question as a single, standalone
search query. Resolve pronouns and references using the conversation.
Keep key terms, names, and identifiers exactly as written.
Return only the rewritten query.

Conversation:
{history}

Latest question: {question}

Standalone query:"""

def rewrite_query(llm, history: str, question: str) -> str:
    return llm(REWRITE_PROMPT.format(history=history, question=question)).strip()

# history: "User asked about the Pro plan price."
# question: "And does it include support?"
# rewritten: "Does the Pro plan include support?"
```

### Multi-query retrieval

```python
MULTI_QUERY_PROMPT = """Generate {n} different search queries that would help
answer the question below. Vary vocabulary and angle. One per line, no numbering.

Question: {question}"""

def multi_query_search(llm, retriever, question: str, n: int = 4, top_k: int = 20):
    variants = llm(MULTI_QUERY_PROMPT.format(n=n, question=question)).splitlines()
    queries = [question] + [v.strip() for v in variants if v.strip()]

    rankings = [[hit.id for hit in retriever(q, top_k=top_k)] for q in queries]
    return reciprocal_rank_fusion(rankings, top_n=top_k)
```

### Cautions

- **Always keep the original query** in the mix. Rewrites can drift.
- **Every LLM call adds latency and cost.** Use transformation where evaluation shows it helps, not by default everywhere.
- **Rewrites can introduce hallucinated terms** (especially HyDE). Evaluate.
- **Preserve exact identifiers** (error codes, SKUs). Instruct the rewriter to copy them verbatim.
- **Security tie-in:** the rewriter is another LLM that reads user input. It needs the same guardrails (Module 02).

---

## Reranking

First-stage retrieval compresses each chunk into a **single vector** *before* it ever sees the query. That is fast but lossy. **Reranking** looks at the query and each candidate **together**, which is far more accurate.

### Bi-encoder versus cross-encoder

| | Bi-encoder (embedding model) | Cross-encoder (reranker) |
|---|---|---|
| **How it works** | Encodes query and chunk **separately**, compares vectors | Reads **query + chunk together** and outputs a relevance score |
| **Speed** | Very fast (chunk vectors precomputed) | Slow (one model pass per candidate, at query time) |
| **Accuracy** | Good | Usually noticeably better |
| **Role** | **Recall:** find candidates among millions | **Precision:** order a short list |

That is why the pipeline is **two-stage**: retrieve wide with the bi-encoder (and BM25), then rerank the top 20-100 with a cross-encoder, and keep the best 5-10.

```python
from sentence_transformers import CrossEncoder   # pip install sentence-transformers

reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")

def rerank(query: str, candidates: list[dict], top_n: int = 8) -> list[dict]:
    pairs = [(query, c["text"]) for c in candidates]
    scores = reranker.predict(pairs)
    ranked = sorted(zip(candidates, scores), key=lambda x: x[1], reverse=True)
    return [c for c, _ in ranked[:top_n]]
```

> **Note:** pick a reranker that suits your languages and domain, and verify the model name against its current documentation. Hosted reranking APIs are also an option.

### Reranking trade-offs

- **Latency:** scales with the number of candidates and their length. Tune the candidate count (for example, 30 versus 100) against your latency budget.
- **Cost and hardware:** self-hosted rerankers may want a GPU at high traffic.
- **Diminishing returns:** if first-stage recall is poor, the reranker cannot reorder what is not in the list. **Fix recall first.**
- **LLM-as-reranker** (ask a language model to score or sort candidates) is flexible and can be accurate, but is the slowest and most expensive option.

---

## Context Construction and Compression

Retrieval finds the pieces. **Context construction** decides what the model actually sees. This stage is underrated and often improves answers without touching retrieval at all.

### Constructing the context

1. **Deduplicate.** Remove exact and near-duplicate chunks.
2. **Expand when useful.** Pull in neighboring chunks (`prev_chunk_id` / `next_chunk_id`) or the parent section so a hit is not an orphaned sentence.
3. **Respect a token budget.** Decide how many tokens of context you can afford. Quality often drops when you stuff in more than you need.
4. **Order deliberately.** Models can underuse information in the **middle** of long contexts (the "lost in the middle" effect). Put the strongest evidence at the **start and end**, not buried in the middle.
5. **Label sources.** Give every chunk an ID, title, and date so the model can **cite** and so you can verify.
6. **Separate data from instructions.** Mark retrieved text as untrusted reference material (Module 03).
7. **Handle conflict.** If sources disagree (old policy versus new), include dates and versions, and tell the model how to prefer recent or authoritative ones.
8. **Allow "I don't know."** Instruct the model to say so when the context does not contain the answer, and test that it does.

### Diversity with MMR

When the top results are near-copies, you waste context on one idea. **MMR** picks results that are relevant **and** different from those already chosen.

```python
import numpy as np

def mmr(query_vec, doc_vecs, top_n=6, lambda_mult=0.7):
    """
    lambda_mult: 1.0 = pure relevance, 0.0 = pure diversity.
    Vectors are assumed L2-normalized, so dot product = cosine similarity.
    """
    relevance = doc_vecs @ query_vec
    selected, candidates = [], list(range(len(doc_vecs)))

    while candidates and len(selected) < top_n:
        if not selected:
            best = int(np.argmax(relevance[candidates]))
            selected.append(candidates.pop(best))
            continue

        sel_vecs = doc_vecs[selected]
        scores = []
        for idx in candidates:
            redundancy = float(np.max(sel_vecs @ doc_vecs[idx]))
            scores.append(lambda_mult * relevance[idx] - (1 - lambda_mult) * redundancy)
        selected.append(candidates.pop(int(np.argmax(scores))))
    return selected
```

### Context compression

Sometimes the right chunk is **long**, and only two sentences matter. Compression shrinks context while keeping the answer-relevant parts.

| Technique | How It Works | Trade-off |
|---|---|---|
| **Extractive filtering** | Keep only the sentences most similar to the query | Cheap, but can cut needed context or break references |
| **LLM extraction** | Ask a small model to pull out only the relevant passages | Better judgment, extra latency and cost; can paraphrase and distort |
| **Summarization** | Summarize each chunk or group | Compact, but **lossy** (details and exact figures may vanish) |
| **Token-level pruning** | Drop low-information tokens with a trained compressor | Efficient, requires a specialized model |
| **Smaller top-k after reranking** | Simply send fewer, better chunks | Free; often the best first step |

**Rules of thumb:**

- **Try "better reranking and a smaller k" before adding a compressor.**
- **Be careful compressing numbers, legal text, and code.** Lossy compression there causes wrong answers.
- **Keep citations attached** through compression so claims stay traceable.
- **Measure answer quality, not just token savings.**

### A context builder sketch

```python
def build_context(chunks: list[dict], max_tokens: int, count_tokens) -> str:
    seen, blocks, used = set(), [], 0

    for c in chunks:                                   # already reranked, best first
        key = c["metadata"].get("content_hash") or c["text"][:200]
        if key in seen:
            continue
        seen.add(key)

        block = (
            f'<source id="{len(blocks) + 1}" title="{c["metadata"]["title"]}" '
            f'date="{c["metadata"].get("effective_date", "n/a")}">\n{c["text"]}\n</source>'
        )
        cost = count_tokens(block)
        if used + cost > max_tokens:
            break
        blocks.append(block)
        used += cost

    # Place the best evidence at the start and the second best at the end
    if len(blocks) > 2:
        blocks = [blocks[0]] + blocks[2:] + [blocks[1]]
    return "\n\n".join(blocks)
```

---

## Search Quality: Measuring Retrieval

> **You cannot improve what you do not measure.** Most RAG tuning without evaluation is superstition.

### Step 1: Build a golden set

A **golden set** is a collection of realistic questions, each paired with the chunk(s) or document(s) that contain the answer.

- **Start small:** 50-100 questions beats none, and beats 10,000 low-quality ones.
- **Use real user questions** (from logs, support tickets, interviews) whenever possible.
- **Cover the hard cases:** exact identifiers, multi-hop questions, ambiguous phrasing, questions with **no answer** in the corpus, and questions about old versus new versions.
- **LLM-generated questions** can bootstrap a set, but **have a human review them**. Synthetic questions tend to be easier and more lexically similar to the source than real ones.
- **Keep it versioned** and treat it like a test suite.

### Step 2: Evaluate retrieval **separately** from generation

| Metric | Question It Answers | Notes |
|---|---|---|
| **Recall@k** | Of the relevant chunks, what fraction appear in the top k? | The most important first-stage metric: if it is not retrieved, it cannot be used |
| **Hit rate / Success@k** | Did **at least one** relevant chunk appear in the top k? | Simple and intuitive |
| **Precision@k** | Of the top k, how many are relevant? | Matters when context space is limited |
| **MRR (Mean Reciprocal Rank)** | How high is the **first** relevant result, on average? | Good when one answer suffices |
| **nDCG@k** | Are relevant results ranked **near the top**, with graded relevance? | Good for ranking quality |

```python
def recall_at_k(retrieved_ids: list[str], relevant_ids: set[str], k: int) -> float:
    if not relevant_ids:
        return 0.0
    return len(set(retrieved_ids[:k]) & relevant_ids) / len(relevant_ids)

def reciprocal_rank(retrieved_ids: list[str], relevant_ids: set[str]) -> float:
    for rank, doc_id in enumerate(retrieved_ids, start=1):
        if doc_id in relevant_ids:
            return 1.0 / rank
    return 0.0

def evaluate(golden_set, retrieve, k=10):
    recalls, rrs = [], []
    for item in golden_set:
        ids = [hit.id for hit in retrieve(item["question"], top_k=k)]
        relevant = set(item["relevant_ids"])
        recalls.append(recall_at_k(ids, relevant, k))
        rrs.append(reciprocal_rank(ids, relevant))
    return {
        f"recall@{k}": sum(recalls) / len(recalls),
        "mrr": sum(rrs) / len(rrs),
    }
```

### Step 3: Evaluate generation

| Metric | Question It Answers |
|---|---|
| **Faithfulness / groundedness** | Is every claim in the answer supported by the retrieved context? |
| **Answer relevance** | Does the answer actually address the question? |
| **Context precision** | Was the retrieved context mostly useful, or noisy? |
| **Context recall** | Did the context contain everything needed to answer? |
| **Abstention quality** | Does it say "I don't know" when it should (and not when it should not)? |

LLM-as-judge evaluation is common and useful, but **calibrate it against human labels** on a sample, and watch for judge bias.

### Step 4: Evaluate end to end, and keep evaluating

- Re-run the suite on **every change** (chunking, embedding model, prompts, rerankers).
- Track **latency and cost** next to quality.
- Monitor production: thumbs up/down, "no result" rate, repeated rephrasing (a sign of failure), and citation clicks.
- **Log retrieval traces** (query, rewritten query, candidates, scores, final context) so any bad answer can be debugged.

### Debugging playbook

When an answer is wrong, walk the pipeline **in order**:

### Mermaid Diagram 3: Where Did It Go Wrong?

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Arial, Helvetica, sans-serif',
    'fontSize': '16px',
    'primaryColor': '#e2e8f0',
    'primaryTextColor': '#0f172a',
    'primaryBorderColor': '#334155',
    'lineColor': '#94a3b8',
    'textColor': '#0f172a',
    'edgeLabelBackground': '#ffffff'
  },
  'flowchart': { 'nodeSpacing': 60, 'rankSpacing': 70, 'padding': 30, 'htmlLabels': true }
}}%%
flowchart TB
    classDef q   fill:#fde68a,stroke:#78350f,stroke-width:2px,color:#0f172a
    classDef fix fill:#bfdbfe,stroke:#1e3a8a,stroke-width:2px,color:#0f172a
    classDef end1 fill:#bbf7d0,stroke:#14532d,stroke-width:2px,color:#0f172a

    S["<b>Bad answer</b>"]:::q
    Q1{"Is the right text<br/>in the index?"}:::q
    F1["<b>Fix ingestion</b><br/>Parsing, cleaning,<br/>chunking, missing docs"]:::fix
    Q2{"Is it in the<br/>candidate set<br/>(top 50 to 100)?"}:::q
    F2["<b>Fix recall</b><br/>Hybrid search, better embeddings,<br/>query rewriting, filters,<br/>chunk size"]:::fix
    Q3{"Is it near the top<br/>after reranking?"}:::q
    F3["<b>Fix ranking</b><br/>Add or tune reranker,<br/>metadata boosts"]:::fix
    Q4{"Did it reach the<br/>final prompt<br/>in a usable form?"}:::q
    F4["<b>Fix context building</b><br/>Token budget, ordering,<br/>dedupe, compression"]:::fix
    F5["<b>Fix generation</b><br/>Prompt, model choice,<br/>citation and abstention rules"]:::end1

    S --> Q1
    Q1 -- "No" --> F1
    Q1 -- "Yes" --> Q2
    Q2 -- "No" --> F2
    Q2 -- "Yes" --> Q3
    Q3 -- "No" --> F3
    Q3 -- "Yes" --> Q4
    Q4 -- "No" --> F4
    Q4 -- "Yes" --> F5
```

---

## Retrieval Optimization and Trade-offs

Every improvement costs something. RAG engineering is choosing **where to spend**.

### Symptom to likely cause to fix

| Symptom | Likely Cause | Things To Try |
|---|---|---|
| Misses exact IDs, codes, names | Dense-only retrieval | Add BM25 and hybrid fusion |
| Misses paraphrased questions | Keyword-only retrieval, or a weak embedding model | Add dense retrieval; try a better or domain-suited model |
| Right document, wrong passage | Chunks too large or too small | Re-tune chunk size; parent-child; contextual headers |
| Answers lack needed context | Chunks too small, or orphaned fragments | Neighbor expansion; parent retrieval |
| Top results are near-duplicates | Overlap too high; duplicate sources | Dedupe at ingestion; MMR; lower overlap |
| Follow-up questions fail | Raw chat turn used as the query | Query rewriting with history |
| Multi-part questions half-answered | One search cannot cover several topics | Query decomposition |
| Relevant chunk found but ranked 15th | Weak first-stage ordering | Add a cross-encoder reranker |
| Old policy cited as current | No version handling | Version metadata; filter or boost recent; supersede flags |
| Fewer results than expected with filters | Post-filtering | Use pre-filtering; widen candidate count |
| Quality drops with more context | Noise and lost-in-the-middle | Smaller k; better ordering; compression |
| Tables and numbers answered wrongly | Poor table parsing | Structured table extraction; row-level chunks with headers |
| Good in testing, bad in production | Test set not representative | Rebuild the golden set from real queries |
| Slow responses | Too many LLM and rerank calls; large candidate sets | Cache; fewer candidates; smaller reranker; async parallel retrieval |

### The big trade-off dimensions

| Decision | Quality Gain | Cost You Pay |
|---|---|---|
| Hybrid search | Higher recall, especially on identifiers | A second index to build and sync |
| Reranker | Better ordering and precision | Latency and compute per query |
| Query rewriting / multi-query | Higher recall on vague queries | Extra LLM calls and latency |
| Smaller chunks | Precision | More vectors; more fragmented context |
| Larger chunks | Context | Blurrier vectors; more prompt tokens |
| Parent-child retrieval | Precision and context | Storage and complexity |
| Bigger embedding model | Often better semantics | Cost, latency, storage; full re-embedding |
| Higher ANN recall settings | Fewer missed neighbors | Latency and memory |
| LLM compression | Smaller, denser context | Extra calls; risk of dropped details |
| Contextual chunk headers or summaries | Better retrieval | Ingestion compute |

### Practical optimization order

Work **left to right**. Each step is cheaper and higher-leverage than the next:

```text
1. Parsing and cleaning   -->  garbage in, garbage out
2. Chunking and metadata  -->  decides what is retrievable
3. Hybrid search          -->  cheap recall boost
4. Reranking              -->  precision boost
5. Query transformation   -->  fixes vague and conversational queries
6. Context construction   -->  fixes what the model sees
7. Embedding model change -->  expensive; do it with evidence
8. Fine-tuning            -->  last resort, needs data and ops
```

### Latency and cost levers

- **Run dense and sparse retrieval in parallel.**
- **Cache** embeddings of frequent queries and, carefully, full answers (watch for permission differences between users).
- **Limit rerank candidates** to what your latency budget allows.
- **Skip stages adaptively:** simple queries may not need rewriting or reranking.
- **Stream** the final answer so users see progress.
- **Batch** ingestion embedding calls.
- **Tune ANN parameters** against an exact-search baseline instead of guessing.

### Production reliability concerns

- **Freshness:** how quickly do source updates reach the index? Define and monitor it.
- **Consistency:** deleting and re-inserting chunks should not leave a window of missing data.
- **Re-index strategy:** build a **new index alongside the old**, evaluate, then switch traffic.
- **Observability:** trace every stage; alert on empty results, latency spikes, and drops in evaluation scores.
- **Security:** identity-aware retrieval, poisoning defenses, and database hardening (Module 03).

---

## Reference Pipeline

Everything from this module in one readable sketch.

```python
def answer(question: str, history: str, user) -> dict:
    # 1. Query transformation
    query = rewrite_query(llm, history, question)
    queries = [question, query]                      # keep the original

    # 2. Hybrid retrieval, with identity-aware filters built server-side (Module 03)
    acl_filter = build_acl_filter(user)
    dense_rankings, sparse_rankings = [], []
    for q in queries:
        dense_rankings.append([h.id for h in dense_search(q, top_k=50, filter=acl_filter)])
        sparse_rankings.append([h.id for h in bm25_search(q, top_k=50, filter=acl_filter)])

    fused_ids = reciprocal_rank_fusion(dense_rankings + sparse_rankings, top_n=60)
    candidates = fetch_chunks(fused_ids)

    # 3. Rerank
    top_chunks = rerank(query, candidates, top_n=8)

    # 4. Expand to parents / neighbors, dedupe, order, label, budget
    top_chunks = expand_with_parents(top_chunks)
    context = build_context(top_chunks, max_tokens=3500, count_tokens=count_tokens)

    # 5. Generate with grounding rules
    prompt = GROUNDED_PROMPT.format(context=context, question=question)
    response = llm(prompt)

    # 6. Output checks and trace logging
    log_trace(question, query, fused_ids, top_chunks, response)
    return validate_and_cite(response, top_chunks)
```

> **Note:** helper functions (`dense_search`, `bm25_search`, `fetch_chunks`, `expand_with_parents`, `validate_and_cite`, and so on) stand for your own implementations. The lesson is the **shape**: transform, retrieve wide, fuse, rerank, build context carefully, generate with rules, and log everything.

---

## Self-Check

You are ready for the lab if you can answer these without scrolling back:

- [ ] What are the three ways a RAG answer can go wrong, and which one is actually a model problem?
- [ ] Why can't a reranker fix a retrieval that never found the right chunk?
- [ ] When would BM25 beat dense retrieval, and when would dense beat BM25?
- [ ] Why does RRF use ranks instead of raw scores?
- [ ] For normalized vectors, how do cosine, dot product, and L2 distance relate?
- [ ] Why might chunk size and "what the model sees" be deliberately different sizes (hint: parent-child)?
- [ ] Why should retrieval be evaluated separately from generation?
- [ ] Why must you re-embed the entire corpus when you change embedding models?

<details>
<summary>Answer key</summary>

- The right chunk was never indexed (ingestion), it was indexed but not retrieved (retrieval), or it was retrieved but misused (context and generation). Only the last is mainly a model problem.
- A reranker only reorders the candidates it is given. If the right chunk is not in the candidate set, there is nothing to promote. Fix recall first.
- BM25 wins on exact terms: IDs, error codes, rare names, acronyms. Dense wins on paraphrase and meaning, where the query and document use different words.
- Dense and sparse scores are on different, uncalibrated scales. Ranks are comparable, so RRF needs no score normalization and is robust.
- They produce the same ranking, so normalizing once at ingestion lets you use the cheapest operation, the dot product.
- Small chunks give precise matching, while large chunks give the model enough context to answer. Parent-child retrieval embeds small units but returns larger ones.
- If answers are bad, you need to know whether retrieval or generation is at fault. Separate metrics (Recall@k, MRR versus faithfulness) tell you which stage to fix.
- Different models produce different, incompatible vector spaces. Vectors from the new model cannot be compared with vectors from the old one.

</details>

---

## Summary & Next Steps

**What you learned**

- **RAG is a search system.** Quality is decided mostly at ingestion and retrieval, long before the LLM.
- **Parsing and cleaning** determine your ceiling. Preserve structure, handle tables deliberately, and look at your parsed output.
- **Chunking** is a trade-off between precision and context. Recursive and structure-aware splitting are strong defaults, and parent-child retrieval gets both benefits.
- **Chunk size and overlap** have no magic numbers. Test on your own data.
- **Metadata** makes retrieval filterable, traceable, secure, and maintainable. Design it up front.
- **Embeddings** encode "near" in a learned space. Pin models, match query and document handling, and respect the similarity metric the model expects.
- **Vector indexes** trade recall, latency, and memory. Measure ANN recall against exact search.
- **Dense and sparse retrieval fail differently.** **Hybrid search with RRF** is one of the cheapest big wins.
- **Query rewriting, multi-query, and decomposition** fix the gap between how users ask and how documents are written.
- **Reranking** with a cross-encoder converts wide recall into sharp precision.
- **Context construction** (dedupe, ordering, budgets, citations, compression) decides what the model actually reads.
- **Evaluation** with a golden set, retrieval metrics, and traces is what separates engineering from guessing.

**The mindset to keep**

> Retrieve wide, rank sharp, build context carefully, and measure every stage. Do not upgrade the model before you have proven retrieval is not the problem.

### How This Connects to the Rest of the Course

| Module | Connection |
|---|---|
| **Module 03: RAG & Vector Database Security** | The same pipeline, viewed as an attack surface: poisoning at ingestion, identity-aware retrieval, vector DB hardening |
| **Module 02: Guardrails & Prompt Injection** | Input, output, and execution rails wrap this pipeline |
| **Module 01: Threat Modeling** | Use OWASP, ATLAS, and NIST to map this architecture's risks |

### Up Next: The Lab

In the lab, you will:

1. **Build** a baseline RAG pipeline (fixed-size chunks, dense-only retrieval).
2. **Create a golden set** and measure Recall@k, MRR, and faithfulness.
3. **Improve step by step:** better parsing, structure-aware chunking, hybrid search with RRF, a reranker, query rewriting, and smarter context construction.
4. **Measure every change** and record what helped, what did not, and what it cost in latency.
5. **Debug** a deliberately broken pipeline using the decision tree above.

Come ready to let the numbers, not the hype, pick your architecture.

---

### Further Reading

- Documentation for your chosen vector database (index types, filtering, hybrid search)
- Documentation for your embedding model (query and document prefixes, max length, similarity metric)
- The BM25 and "Okapi" literature, and the Reciprocal Rank Fusion paper (Cormack et al.)
- Research on "lost in the middle" long-context behavior
- Research on late-interaction retrieval (ColBERT), learned sparse retrieval (SPLADE), and HyDE
- RAG evaluation frameworks and the BEIR and MTEB benchmarks (for shortlisting models, not for final decisions)

**Previous:** [Module 03: Guardrails & Injection](../../01_ai_security_foundation//03_guardrails_and_injections/README.md)
**Next:** [Module 05: RAG & Vector Database Security](../05_rag_and_vector_database_security/README.md)