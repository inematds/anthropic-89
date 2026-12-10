#!/usr/bin/env python3
"""Inventário local de instruções, com pistas para revisão manual."""
import argparse
import hashlib
import json
import re
from pathlib import Path

PATTERNS = {
    "verificacao": r"double.check|verify twice|reverifique|verif(?:ique|icação).{0,40}(?:cada|sempre)|ritual",
    "revisor": r"review.{0,25}(?:every|each)|revisor independente|quem escreveu não revisa",
    "raciocinio": r"<brainstorm>|think aloud|think tool|pense em voz alta|escreva seu raciocínio",
    "processo": r"passos obrigatórios|mandatory steps|ordem de leitura|siga.*(?:sempre|todos os passos)",
    "ferramenta": r"narrow tool|uma ferramenta por (?:ação|etapa)|ferramenta.*(?:sobreposta|redundante)",
    "delegacao": r"must delegate|obrigat[oó]r[ia]+.{0,25}subagente|dois subagentes|use um subagente",
    "orcamento": r"\d[\d.,_ ]*\s*tokens|(?:max|budget)_tokens",
    "tempo": r"timeout|prazo|time limit|tempo restante",
    "enfase": r"\b(?:IMPORTANT|MUST|CRITICAL|SEMPRE|NUNCA|PROIBIDO)\b",
}


def inspect(path):
    data = path.read_bytes()
    lines = data.decode("utf-8", errors="replace").splitlines()
    return {
        "arquivo": str(path),
        "bytes": len(data),
        "linhas": len(lines),
        "sha256": hashlib.sha256(data).hexdigest(),
        "pistas": {
            name: [number for number, line in enumerate(lines, 1)
                   if re.search(pattern, line, 0 if name == "enfase" else re.I)]
            for name, pattern in PATTERNS.items()
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("arquivos", nargs="+", type=Path, help="Arquivos de instruções em texto")
    args = parser.parse_args()
    results = []
    for path in args.arquivos:
        try:
            results.append(inspect(path))
        except OSError as error:
            parser.exit(2, f"{error}\n")
    print(json.dumps(results, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
