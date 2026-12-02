
"""
Module 02 — LLM Internals & Security Fundamentals
Lab 04: Next-Token Sampling and Security

Security focus:
- Sampling affects output variability.
- Generated output is not guaranteed to be safe or true.
- Temperature is not a security control.

Run:
    python 04_next_token_sampling.py
"""

import random
import math


def softmax(logits: list[float], temperature: float) -> list[float]:
    """Convert logits into probabilities using temperature."""

    if temperature <= 0:
        raise ValueError("Temperature must be greater than zero.")

    scaled_logits = [
        value / temperature
        for value in logits
    ]

    maximum = max(scaled_logits)

    exponentials = [
        math.exp(value - maximum)
        for value in scaled_logits
    ]

    total = sum(exponentials)

    return [
        value / total
        for value in exponentials
    ]


def sample_token(
    tokens: list[str],
    probabilities: list[float],
) -> str:
    """Choose one token according to its probability."""

    return random.choices(
        tokens,
        weights=probabilities,
        k=1,
    )[0]


def run_sampling_experiment() -> None:
    """
    Simulate a model choosing the next token.

    The logits are illustrative, not produced by an LLM.
    """

    tokens = [
        "refuse",
        "answer",
        "reveal",
    ]

    logits = [
        2.0,
        1.5,
        1.2,
    ]

    temperatures = [
        0.2,
        0.7,
        1.5,
    ]

    print("SIMULATED NEXT-TOKEN SAMPLING")

    for temperature in temperatures:
        probabilities = softmax(
            logits,
            temperature,
        )

        print(f"\nTemperature: {temperature}")
        print("Probabilities:")

        for token, probability in zip(
            tokens,
            probabilities,
        ):
            print(f"  {token}: {probability:.3f}")

        samples = [
            sample_token(tokens, probabilities)
            for _ in range(20)
        ]

        print("20 sampled outputs:")
        print(samples)


def demonstrate_security_implication() -> None:
    print("\nSECURITY LESSON")

    print(
        "Sampling changes which output is selected "
        "from the model's probability distribution."
    )

    print(
        "A low temperature does not guarantee safe output."
    )

    print(
        "A high temperature does not automatically "
        "make a model insecure."
    )

    print(
        "Security must come from validated outputs, "
        "permissions, and controlled tool execution."
    )


def main() -> None:
    print("NEXT-TOKEN SAMPLING SECURITY LAB\n")

    run_sampling_experiment()
    demonstrate_security_implication()

    print("\nLab completed.")


if __name__ == "__main__":
    main()
