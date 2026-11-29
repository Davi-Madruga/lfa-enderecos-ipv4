"""Executa 30 palavras e mostra resultado, caminho e comparação com o esperado."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from automato import reconhecer

# Cada par contém a palavra e o resultado esperado (True = aceita).
CASOS = [
    # 9 casos obrigatórios do PDF.
    ('192.168.0.1', True),
    ('255.255.255.255', True),
    ('10.0.0.255', True),
    ('0.0.0.0', True),
    ('256.1.1.1', False),
    ('01.2.3.4', False),
    ('1.2.3', False),
    ('1.2.3.4.5', False),
    ('1..2.3', False),
    # 10 palavras válidas próprias.
    ('1.2.3.4', True),
    ('127.0.0.1', True),
    ('254.254.254.254', True),
    ('1.0.0.0', True),
    ('9.99.199.249', True),
    ('100.101.102.103', True),
    ('200.201.202.203', True),
    ('250.251.252.253', True),
    ('192.168.1.10', True),
    ('255.67.23.0', True),
    # 11 palavras inválidas próprias.
    ('', False),
    ('192.168.0.01', False),
    ('1.2.3.', False),
    ('1.2.3.4.', False),
    ('-1.2.3.4', False),
    ('+1.2.3.4', False),
    ('1.2.a.4', False),
    ('1.2.3.4 ', False),
    (' 1.2.3.4', False),
    ('١.2.3.4', False),
    ('192.168.00.1', False),
]


def main():
    falhas = 0
    for palavra, esperado in CASOS:
        obtido, caminho = reconhecer(palavra)
        passou = obtido == esperado
        if not passou:
            falhas += 1

        print(f"Entrada: {palavra!r}")
        print("Resultado:", "aceita" if obtido else "rejeita")
        print("Caminho:", " -> ".join(caminho))
        print("Esperado:", "aceita" if esperado else "rejeita")
        print("Teste:", "PASSOU" if passou else "FALHOU")
        print()

    print(f"Resumo: {len(CASOS) - falhas}/{len(CASOS)} testes passaram.")
    return 1 if falhas else 0


if __name__ == "__main__":
    raise SystemExit(main())
