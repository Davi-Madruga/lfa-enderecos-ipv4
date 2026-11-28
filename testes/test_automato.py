"""Casos do enunciado, casos próprios e verificações do AFD de IPv4.

Execute com ``python testes/test_automato.py`` para ver cada caso, ou com
``python -m unittest discover -s testes -v`` para usar a descoberta padrão.
"""

import os
from pathlib import Path
import subprocess
import sys
import unittest


PROJETO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJETO / "src"))

from automato import DELTA, F, POCO, Q, Q0, SIGMA, reconhecer


# Os nove exemplos obrigatórios da página 12 do enunciado.
OBRIGATORIOS = (
    ("192.168.0.1", True),
    ("255.255.255.255", True),
    ("10.0.0.255", True),
    ("0.0.0.0", True),
    ("256.1.1.1", False),
    ("01.2.3.4", False),
    ("1.2.3", False),
    ("1.2.3.4.5", False),
    ("1..2.3", False),
)

VALIDOS_PROPRIOS = (
    "1.2.3.4",
    "127.0.0.1",
    "254.254.254.254",
    "1.0.0.0",
    "9.99.199.249",
    "100.101.102.103",
    "200.201.202.203",
    "250.251.252.253",
    "192.168.1.10",
    "255.67.23.0",
)

INVALIDOS_PROPRIOS = (
    "",
    "192.168.0.01",
    "1.2.3.",
    "1.2.3.4.",
    "-1.2.3.4",
    "+1.2.3.4",
    "1.2.a.4",
    "1.2.3.4 ",
    " 1.2.3.4",
    "١.2.3.4",
)


class TestReconhecimento(unittest.TestCase):
    def verificar_casos(self, casos):
        for palavra, esperado in casos:
            with self.subTest(palavra=palavra):
                obtido, caminho = reconhecer(palavra)
                if __name__ == "__main__":
                    esperado_texto = "aceita" if esperado else "rejeita"
                    obtido_texto = "aceita" if obtido else "rejeita"
                    resultado = "PASSOU" if obtido == esperado else "FALHOU"
                    print(
                        f"{palavra!r}: esperado={esperado_texto}; "
                        f"obtido={obtido_texto}; {resultado}",
                        flush=True,
                    )
                self.assertIs(obtido, esperado)
                self.assertEqual(len(caminho), len(palavra) + 1)
                self.assertEqual(caminho[0], Q0)
                self.assertEqual(caminho[-1] in F, esperado)

    def test_obrigatorios(self):
        self.verificar_casos(OBRIGATORIOS)

    def test_validos_proprios(self):
        self.verificar_casos((palavra, True) for palavra in VALIDOS_PROPRIOS)

    def test_invalidos_proprios(self):
        self.verificar_casos((palavra, False) for palavra in INVALIDOS_PROPRIOS)

    def test_valores_de_0_a_999_em_cada_posicao(self):
        # O resultado esperado vem do limite numérico do enunciado,
        # independentemente dos nomes dos estados e das transições.
        for posicao in range(4):
            for valor in range(1000):
                octetos = ["1", "2", "3", "4"]
                octetos[posicao] = str(valor)
                palavra = ".".join(octetos)
                with self.subTest(palavra=palavra):
                    self.assertIs(reconhecer(palavra)[0], valor <= 255)

    def test_zeros_a_esquerda_em_cada_posicao(self):
        for posicao in range(4):
            for octeto in ("00", "01", "09", "010", "025", "0255"):
                octetos = ["0", "0", "0", "0"]
                octetos[posicao] = octeto
                palavra = ".".join(octetos)
                with self.subTest(palavra=palavra):
                    self.assertFalse(reconhecer(palavra)[0])

    def test_simbolos_fora_do_alfabeto(self):
        for simbolo in (" ", "\t", "\n", "\r", "/", "a", "١", "１", "\u00a0"):
            palavra = f"1.2.3.{simbolo}"
            with self.subTest(simbolo=repr(simbolo)):
                aceito, caminho = reconhecer(palavra)
                self.assertFalse(aceito)
                self.assertEqual(caminho[-1], POCO)

    def test_caminho_vazio_e_poco_absorvente(self):
        self.assertEqual(reconhecer(""), (False, [Q0]))
        for palavra, indice_erro in (("x1.2.3.4", 0), ("1.2.a.4", 4), ("1.2.3.4 ", 7)):
            with self.subTest(palavra=palavra):
                aceito, caminho = reconhecer(palavra)
                self.assertFalse(aceito)
                self.assertEqual(len(caminho), len(palavra) + 1)
                self.assertTrue(all(estado == POCO for estado in caminho[indice_erro + 1 :]))

    def test_endereco_longo_e_reinicializacao(self):
        # Não depende de conversão para int, mesmo em entradas muito longas.
        palavra = "9" * 5000 + ".1.1.1"
        aceito, caminho = reconhecer(palavra)
        self.assertFalse(aceito)
        self.assertEqual(len(caminho), len(palavra) + 1)
        self.assertEqual(caminho[-1], POCO)
        self.assertTrue(reconhecer("1.2.3.4")[0])
        self.assertFalse(reconhecer("1.2.3")[0])
        self.assertTrue(reconhecer("0.0.0.0")[0])


class TestDefinicaoFormal(unittest.TestCase):
    def test_tabela_completa_e_estados_validos(self):
        self.assertEqual(SIGMA, frozenset("0123456789."))
        self.assertIn(Q0, Q)
        self.assertIn(POCO, Q)
        self.assertTrue(F)
        self.assertTrue(F <= Q)
        self.assertNotIn(Q0, F)
        self.assertNotIn(POCO, F)
        self.assertEqual(set(DELTA), Q)
        for estado in Q:
            with self.subTest(estado=estado):
                self.assertEqual(set(DELTA[estado]), SIGMA)
                self.assertTrue(set(DELTA[estado].values()) <= Q)
        for simbolo in SIGMA:
            self.assertEqual(DELTA[POCO][simbolo], POCO)


class TestTerminal(unittest.TestCase):
    def executar(self, argumentos=(), entrada=None):
        ambiente = os.environ.copy()
        ambiente["PYTHONIOENCODING"] = "utf-8"
        return subprocess.run(
            [sys.executable, "-B", str(PROJETO / "src" / "automato.py"), *argumentos],
            input=entrada,
            capture_output=True,
            text=True,
            encoding="utf-8",
            env=ambiente,
            cwd=PROJETO,
            timeout=10,
            check=False,
        )

    def verificar_saida(self, resultado, esperados):
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        self.assertEqual(resultado.stderr, "")
        classificacoes = [
            linha for linha in resultado.stdout.splitlines()
            if linha.startswith("Resultado: ")
        ]
        self.assertEqual(classificacoes, [f"Resultado: {valor}" for valor in esperados])
        caminhos = [
            linha for linha in resultado.stdout.splitlines()
            if linha.startswith("Caminho: ")
        ]
        self.assertEqual(len(caminhos), len(esperados))
        self.assertTrue(all(linha.startswith(f"Caminho: {Q0}") for linha in caminhos))

    def test_argumentos_inclusive_vazio_e_sinal(self):
        resultado = self.executar(("--", "255.67.23.0", "256.1.1.1", "", "-1.2.3.4"))
        self.verificar_saida(resultado, ["aceita", "rejeita", "rejeita", "rejeita"])

    def test_stdin_preserva_linhas_vazias_e_espacos(self):
        entrada = "1.2.3.4\n\n1.2.3.4 \n 1.2.3.4\n1.2.3.4\t\n0.0.0.0"
        resultado = self.executar(entrada=entrada)
        self.verificar_saida(resultado, ["aceita", "rejeita", "rejeita", "rejeita", "rejeita", "aceita"])

    def test_stdin_sem_enderecos(self):
        resultado = self.executar(entrada="")
        self.verificar_saida(resultado, [])


if __name__ == "__main__":
    print("Casos explícitos: 9 obrigatórios + 10 válidos próprios + 10 inválidos próprios.", flush=True)
    print("Verificações adicionais: limites dos octetos, caminhos, tabela e terminal.\n", flush=True)
    unittest.main(verbosity=2)
