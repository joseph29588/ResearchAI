"""Compara los numeros de dos manuscritos (p. ej. es vs en) para detectar diferencias.

Uso: python -I compare_numbers.py manuscrito-es.qmd manuscrito-en.qmd

Ignora el encabezado YAML, los bloques de codigo y las claves de cita [@clave].
Normaliza coma decimal a punto y separadores de miles (espacio, coma entre grupos de 3).
Sale con codigo 1 si hay diferencias.
"""
import re
import sys
from collections import Counter

NUM = re.compile(r"\d+(?:[.,]\d+)*")


def body_numbers(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)  # YAML
    text = re.sub(r"```.*?```", "", text, flags=re.S)  # bloques de codigo
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)  # comentarios
    text = re.sub(r"\[@[^\]]*\]", "", text)  # claves de cita
    text = re.sub(r"\{#?[^}]*\}", "", text)  # atributos {#refs}
    text = re.sub(r"(?<=\d) (?=\d{3}\b)", "", text)  # 240 000 -> 240000
    out = Counter()
    for tok in NUM.findall(text):
        if re.fullmatch(r"\d{1,3}(?:,\d{3})+", tok):  # 1,234 (miles)
            tok = tok.replace(",", "")
        else:
            tok = tok.replace(",", ".")
        out[tok] += 1
    return out


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    a, b = body_numbers(sys.argv[1]), body_numbers(sys.argv[2])
    only_a, only_b = a - b, b - a
    if not only_a and not only_b:
        print(f"OK: los {sum(a.values())} numeros coinciden.")
        return 0
    if only_a:
        print(f"Solo en {sys.argv[1]}:", dict(only_a))
    if only_b:
        print(f"Solo en {sys.argv[2]}:", dict(only_b))
    return 1


if __name__ == "__main__":
    sys.exit(main())
