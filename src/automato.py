"""AFD para o tema 14 de LFA: endereços IPv4, sem zeros à esquerda."""

import argparse
import sys


# Cada estado registra o número do octeto e a situação de seu prefixo.
SIGNIFICADOS = {
    "inicio": "Nenhum dígito foi lido neste octeto.",
    "zero": "Foi lido apenas 0; outro dígito causaria zero à esquerda.",
    "um": "Foi lido apenas 1.",
    "dois": "Foi lido apenas 2.",
    "3a9": "Foi lido um único dígito de 3 a 9.",
    "10a24": "Foram lidos dois dígitos, formando um prefixo de 10 a 24.",
    "25": "Foi lido 25; um terceiro dígito só pode ser de 0 a 5.",
    "fim": "Octeto de 26 a 99 ou de 100 a 255; não cabe outro dígito.",
}

# Definição formal: M = (Q, SIGMA, DELTA, Q0, F).
POCO = "erro"
SIGMA = frozenset("0123456789.")
Q0 = "q1_inicio"
Q = frozenset(
    f"q{bloco}_{tipo}"
    for bloco in range(1, 5)
    for tipo in SIGNIFICADOS
) | {POCO}
F = frozenset(f"q4_{tipo}" for tipo in SIGNIFICADOS if tipo != "inicio")

# Tabela de dígitos de um octeto, repetida nos quatro blocos do AFD.
# As transições ausentes desta tabela vão para o poço na tabela DELTA.
TRANSICOES_OCTETO = {
    "inicio": {
        "0": "zero",
        "1": "um",
        "2": "dois",
        **{digito: "3a9" for digito in "3456789"},
    },
    "zero": {},
    "um": {digito: "10a24" for digito in "0123456789"},
    "dois": {
        **{digito: "10a24" for digito in "01234"},
        "5": "25",
        **{digito: "fim" for digito in "6789"},
    },
    "3a9": {digito: "fim" for digito in "0123456789"},
    "10a24": {digito: "fim" for digito in "0123456789"},
    "25": {digito: "fim" for digito in "012345"},
    "fim": {},
}


def _montar_transicoes() -> dict[str, dict[str, str]]:
    """Expande a tabela desenhada para os quatro octetos, incluindo o poço."""
    transicoes = {estado: {simbolo: POCO for simbolo in SIGMA} for estado in Q}

    for bloco in range(1, 5):
        for tipo, destinos in TRANSICOES_OCTETO.items():
            estado = f"q{bloco}_{tipo}"
            for simbolo, destino in destinos.items():
                transicoes[estado][simbolo] = f"q{bloco}_{destino}"

            # Ponto só encerra um octeto não vazio, antes do quarto bloco.
            if tipo != "inicio" and bloco < 4:
                transicoes[estado]["."] = f"q{bloco + 1}_inicio"

    return transicoes


# Tabela completa: 33 estados x 11 símbolos = 363 transições.
DELTA = _montar_transicoes()


def reconhecer(palavra: str) -> tuple[bool, list[str]]:
    """Retorna a aceitação e o caminho, incluindo o estado inicial.

    Cada caractere provoca exatamente uma transição. Símbolos fora de SIGMA
    entram no poço, e a leitura continua nele até o fim da palavra.
    """
    estado = Q0
    caminho = [estado]

    for simbolo in palavra:
        estado = DELTA[estado].get(simbolo, POCO)
        caminho.append(estado)

    return estado in F, caminho


def imprimir_resultado(palavra: str) -> None:
    aceita, caminho = reconhecer(palavra)
    print(f"Entrada: {palavra!r}")
    print("Resultado:", "aceita" if aceita else "rejeita")
    print("Caminho:", " -> ".join(caminho))
    print()


def imprimir_tabela() -> None:
    """Exibe todas as transições, inclusive as que levam ao estado de erro."""
    simbolos = "0123456789."
    ordem = [
        f"q{bloco}_{tipo}"
        for bloco in range(1, 5)
        for tipo in SIGNIFICADOS
    ] + [POCO]
    largura = max(len(estado) for estado in Q) + 1
    print("Marcadores: -> inicial; * final.")
    print("    " + "".join(f"{coluna:<{largura}}" for coluna in ["Estado", *simbolos]))
    for estado in ordem:
        marcador = "->" if estado == Q0 else "*" if estado in F else ""
        colunas = [estado, *(DELTA[estado][simbolo] for simbolo in simbolos)]
        print(f"{marcador:<4}" + "".join(f"{coluna:<{largura}}" for coluna in colunas))


def main(argumentos: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Reconhece IPv4 por AFD. Sem argumentos, lê um endereço por linha."
    )
    parser.add_argument("enderecos", nargs="*", help="Endereços a reconhecer.")
    parser.add_argument("--tabela", action="store_true", help="Exibe a tabela completa do AFD.")
    opcoes = parser.parse_args(argumentos)

    if opcoes.tabela:
        imprimir_tabela()

    if opcoes.enderecos:
        for palavra in opcoes.enderecos:
            imprimir_resultado(palavra)
    elif not opcoes.tabela:
        for linha in sys.stdin:
            # Retira somente o terminador da linha; espaços continuam inválidos.
            imprimir_resultado(linha.removesuffix("\n"))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
