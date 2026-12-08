# Module 10: Model Supply Chain Security

> **You do not build everything yourself. You download it.**
> Every model, dataset, and library you pull in is code or data you are choosing to trust.

**Prerequisites:** Module 09 (AI Data Privacy & Secrets), basic Python
**Time to complete:** about 5 minutes
**Outcome:** You can name the main supply chain risks for AI systems and verify a model file's integrity before loading it.

---

## What Is the AI Model Supply Chain?

The **AI model supply chain** is everything that goes into your deployed model, from origin to production.

| Stage | Examples |
|---|---|
| **Model source** | A public hub, a vendor, or a teammate's upload |
| **Pretrained weights** | `.safetensors`, `.pt`, `.gguf` files you fine-tune or serve |
| **Datasets** | Training, fine-tuning, and evaluation data |
| **Libraries and dependencies** | PyTorch, Transformers, tokenizers, and their sub-dependencies |
| **Containers** | Base images and serving images |
| **Deployment artifacts** | Built images, converted models, configs, and CI/CD outputs |

A weakness at any stage can reach production, even if your own code is clean.

## Common Security Risks

| Risk | What happens | Mitigation |
|---|---|---|
| **Malicious or tampered model files** | A swapped or modified file changes behavior or runs code | Checksums and signatures |
| **Untrusted model repositories** | Look-alike or unvetted uploads are downloaded by mistake | Trusted sources; verify publisher |
| **Poisoned datasets** | Bad data plants backdoors or biases | Dataset provenance; sampling and review |
| **Vulnerable dependencies** | Known flaws in libraries you install | Pinned versions; dependency scanning |
| **Unsafe serialization** | Pickle-based files can execute code when loaded | Prefer safe formats like safetensors |
| **Compromised build pipelines** | Attacker alters artifacts during build or release | Locked-down CI/CD; secure artifact storage |

**Practical mitigations:** use trusted sources, pin exact versions, verify checksums and signatures, scan dependencies, record dataset provenance, test new models in an isolated environment, and store approved artifacts in access-controlled storage.

## Mermaid Supply Chain Diagram

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Arial','primaryTextColor':'#0f172a','lineColor':'#94a3b8'}}}%%
flowchart LR
    classDef bad   fill:#fecaca,stroke:#7f1d1d,color:#0f172a
    classDef good  fill:#bbf7d0,stroke:#14532d,color:#0f172a
    classDef store fill:#fde68a,stroke:#78350f,color:#0f172a

    SRC["Model, dataset,<br/>libraries<br/>(external sources)"]:::bad
    C1["Trusted source<br/>+ pinned version"]:::good
    C2["Verify hash<br/>and signature"]:::good
    C3["Scan dependencies<br/>check data provenance"]:::good
    C4["Isolated test<br/>(sandbox)"]:::good
    REG[("Approved artifact<br/>storage<br/>access controlled")]:::store
    DEP["Deploy<br/>(from approved<br/>artifacts only)"]:::good

    SRC --> C1 --> C2 --> C3 --> C4 --> REG --> DEP
```

## Python Integrity Check

Save as `verify_artifact.py`. It uses only the standard library (Python 3.10+). It creates a small **mock** file, so nothing is downloaded.

```python
import hashlib
import hmac
from pathlib import Path


def sha256_of_file(path: Path, chunk_size: int = 1024 * 1024) -> str:
    """Hash the file in chunks so large model files do not fill memory."""
    digest = hashlib.sha256()
    with path.open("rb") as f:
        while chunk := f.read(chunk_size):
            digest.update(chunk)
    return digest.hexdigest()


def verify_artifact(path: Path, expected_sha256: str) -> bool:
    """True only if the file's hash matches the expected hash exactly."""
    actual = sha256_of_file(path)
    return hmac.compare_digest(actual, expected_sha256.strip().lower())


def load_model_if_verified(path: Path, expected_sha256: str) -> None:
    if not verify_artifact(path, expected_sha256):
        raise RuntimeError(f"Integrity check failed for {path.name}. Do not load it.")
    print(f"{path.name}: hash verified, safe to hand to your loader.")
    # Next step in real code: load with a safe format (for example, safetensors).


if __name__ == "__main__":
    model_file = Path("mock_model.bin")
    model_file.write_bytes(b"mock model weights")          # stand-in for a real model

    # In real use, this value comes from a TRUSTED source: the publisher's signed
    # release notes, your internal registry, or a hash you recorded at approval time.
    # It must NOT come from the same place, or the same message, as the file.
    trusted_hash = hashlib.sha256(b"mock model weights").hexdigest()

    load_model_if_verified(model_file, trusted_hash)       # passes

    model_file.write_bytes(b"mock model weights + tampering")   # simulate tampering
    try:
        load_model_if_verified(model_file, trusted_hash)
    except RuntimeError as error:
        print("Blocked:", error)

    model_file.unlink()
```

Run `python verify_artifact.py`. The first check should pass and the tampered file should be blocked.

**Demonstrates:** chunked SHA-256 hashing, comparison against a trusted expected hash, and refusing to load on mismatch.

**Does not guarantee:**
- A checksum proves **integrity only** (the file is the one that hash describes), and only if the expected hash comes from a trusted source. If an attacker can change both the file and the hash, the check proves nothing.
- It does **not** prove a model is safe. A correctly hashed model can still contain a backdoor or biased behavior.
- It does not replace signatures, dependency scanning, dataset review, or sandbox testing.

## Security Checklist

- [ ] Models and datasets come from vetted sources and publishers
- [ ] Exact versions pinned for models, libraries, and base images
- [ ] Hashes verified against values from a trusted channel
- [ ] Signatures verified where publishers provide them
- [ ] Prefer safe formats (safetensors) over pickle-based files
- [ ] Dependencies scanned for known vulnerabilities
- [ ] Dataset provenance recorded
- [ ] New models tested in an isolated environment first
- [ ] Approved artifacts kept in access-controlled storage, built by a locked-down pipeline

## Key Takeaways

- **A model is a dependency.** Treat it like code you did not write.
- **Verify before you load.** Unsafe formats can run code on load.
- **A checksum is only as trustworthy as its source,** and it proves integrity, not safety.
- **Pin, scan, and record provenance** for libraries and datasets.
- **Test in isolation, deploy from approved storage.** Layer the controls.

---

**Previous:** [Module 09: AI Data Privacy & Secrets](../09_ai_data_privacy_and_secrets/README.md)
**Next:** [Module 11: AI Security Monitoring & Incident Response](../11_ai_security_monitoring_and_incident_response/README.md)