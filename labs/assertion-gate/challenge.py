"""Offline exercise. Human-authored expectations for six fictional claims."""
import argparse
import json
import re
from pathlib import Path

from assertion_gate import evaluate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lang", choices=("en", "pt"), default="en")
    parser.add_argument("--answers", help="Six decisions: P = pass, H = hold")
    args = parser.parse_args()
    pt = args.lang == "pt"
    answers = args.answers.upper() if args.answers is not None else None
    seed = Path(__file__).with_name("samples") / "claims.jsonl"
    recovery = (
        "O desafio requer o arquivo original samples/claims.jsonl. Preserve suas alterações "
        "e rode o desafio em uma cópia limpa do laboratório."
        if pt else
        "The challenge requires the original samples/claims.jsonl. Keep your edits "
        "and run the challenge in a fresh copy of the lab."
    )
    try:
        first, second = [json.loads(line) for line in seed.read_text(encoding="utf8").splitlines()
                         if line.strip()]
    except (OSError, ValueError):
        parser.error(recovery)
    if (not isinstance(first, dict) or not isinstance(second, dict)
            or first.get("source") != "Policy: refunds are processed within 5 business days after approval."
            or second.get("source") != first["source"]
            or first.get("claim") != "Refunds are processed within 5 business days."
            or second.get("claim") != "Refunds are processed within 14 business days."
            or first.get("rubric") != "groundedness"):
        parser.error(recovery)
    # A single threshold makes the word-overlap comparison consistent across cases.
    cases = [
        (first["source"].removeprefix("Policy: ").capitalize(), "P"),
        (first["claim"], "H"),
        (second["claim"].removesuffix(".") + " after approval.", "H"),
        ("Once approved, a refund is processed within five working days.", "P"),
        ("Refunds are processed within 5 calendar days after approval.", "H"),
        ("Refunds are processed within 5 business days before approval.", "H"),
    ]
    if answers is None:
        print(first["source"])
        print("P = liberar / H = bloquear" if pt else "P = pass / H = hold")
        for i, (claim, _) in enumerate(cases, 1):
            print(f"{i}. {claim}")
        print("\n--answers XXXXXX · " + ("Substitua cada X por P ou H, na ordem acima."
              if pt else "Replace each X with P or H in the order above."))
        return 0
    if not re.fullmatch(r"[PH]{6}", answers):
        parser.error("Use 6 × P/H")
    print("# Lumina Labs · " + ("Reembolso" if pt else "Refund challenge"))
    print("\n" + first["source"] + "\n")
    print("| Caso | Resposta | Comparação lexical | Referência | Frase |" if pt else
          "| Case | Answer | Overlap | Reference | Claim |")
    print("|---|---|---|---|---|")
    hits = baseline = 0
    for i, (claim, expected) in enumerate(cases):
        verdict = evaluate(dict(first, claim=claim, threshold=0.9))
        guess = "P" if verdict.passed else "H"
        hits += answers[i] == expected
        baseline += guess == expected
        print(f"| {i+1} | {answers[i]} | {guess} ({verdict.score:.2f}) | {expected} | {claim} |")
    print(f"\n**{hits}/6** · " + ("Comparação lexical" if pt else "Word overlap") +
          f" (≥ 0.90): **{baseline}/6**")
    print("\nP = liberar · H = bloquear. Seis exemplos fictícios; não medem prontidão para produção."
          if pt else "\nP = pass · H = hold. Six fictional examples; not a production readiness measure.")
    print("\nO caso 2 omite o início do prazo. O caso 4 preserva a regra com outras palavras."
          if pt else "\nCase 2 omits the starting event. Case 4 preserves the rule in different words.")
    return int(hits != len(cases))


if __name__ == "__main__":
    raise SystemExit(main())
