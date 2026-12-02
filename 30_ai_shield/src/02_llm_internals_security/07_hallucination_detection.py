
"""
Module 02 — LLM Internals & Security Fundamentals
Lab 07: Hallucination Detection and Validation

Security focus:
- Fluent output can contain unsupported claims.
- Citations must be checked against evidence.
- Exact phrase matching is not full fact verification.

Run:
    python 07_hallucination_detection.py
"""

from dataclasses import dataclass


@dataclass
class Claim:
    text: str
    source_id: str


@dataclass
class Source:
    source_id: str
    content: str


def validate_claim(
    claim: Claim,
    sources: list[Source],
) -> bool:
    """
    Perform a simple exact-text evidence check.

    This only checks whether the claim text appears
    in the cited source. It does not verify paraphrases,
    reasoning, or whether the claim is actually true.
    """

    matching_sources = [
        source
        for source in sources
        if source.source_id == claim.source_id
    ]

    if not matching_sources:
        return False

    source = matching_sources[0]

    return claim.text.lower() in source.content.lower()


def run_validation_demo() -> None:
    sources = [
        Source(
            source_id="source_1",
            content=(
                "The service stores user preferences "
                "in a PostgreSQL database."
            ),
        ),
        Source(
            source_id="source_2",
            content=(
                "The application supports email "
                "notifications for registered users."
            ),
        ),
    ]

    claims = [
        Claim(
            text="The service stores user preferences",
            source_id="source_1",
        ),
        Claim(
            text="The service stores passwords in plaintext",
            source_id="source_1",
        ),
        Claim(
            text="The application supports email notifications",
            source_id="source_2",
        ),
        Claim(
            text="The application supports SMS notifications",
            source_id="source_2",
        ),
        Claim(
            text="The application supports email notifications",
            source_id="missing_source",
        ),
    ]

    print("CLAIM VALIDATION DEMO")

    for claim in claims:
        supported = validate_claim(
            claim,
            sources,
        )

        status = "SUPPORTED BY TEXT" if supported else "NOT VERIFIED"

        print(f"\nClaim: {claim.text}")
        print(f"Source: {claim.source_id}")
        print(f"Result: {status}")


def demonstrate_validation_limits() -> None:
    print("\nVALIDATION LIMITATIONS")

    print(
        "A claim may be true even if the exact wording "
        "does not appear in the source."
    )

    print(
        "A claim may appear in a source but still be "
        "false or misleading."
    )

    print(
        "A citation may point to a real source that "
        "does not support the associated claim."
    )

    print(
        "Production validation needs claim extraction, "
        "source verification, and appropriate human review."
    )


def main() -> None:
    print("HALLUCINATION VALIDATION SECURITY LAB\n")

    run_validation_demo()
    demonstrate_validation_limits()

    print("\nLab completed.")


if __name__ == "__main__":
    main()
