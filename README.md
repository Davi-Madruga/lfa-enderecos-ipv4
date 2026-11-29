# Endereços IPv4

Trabalho de Linguagens Formais e Autômatos (LFA), tema **14 - Endereços IPv4**.

- Integrante: **Davi Farias Madruga**.
- Tipo: **Autômato Finito Determinístico (AFD)**.
- Enunciado: `Trabalho-LFA-Automatos-na-Pratica.pdf`, temas na página 3 e especificação do tema 14 na página 12.
- Repositório: <https://github.com/Davi-Madruga/lfa-enderecos-ipv4>.

## Regras reconhecidas

O endereço deve conter quatro octetos separados por três pontos. Cada octeto é um número de 0 a 255, sem zeros à esquerda: `0` é permitido, mas `00` e `01` não são. Não há partes vazias, espaços, sinais, letras ou outros caracteres. O alfabeto é formado pelos dígitos ASCII `0123456789` e pelo ponto `.`.

Exemplos aceitos: `192.168.0.1`, `255.255.255.255`, `0.0.0.0`.

Exemplos rejeitados: `256.1.1.1`, `01.2.3.4`, `1..2.3`, `1.2.3`, `1.2.3.4.5`.

## Requisitos e execução

É necessário **Python 3.10 ou superior**. Não há dependências externas.

Abra o terminal na pasta do projeto e execute:

```console
python src/automato.py 192.168.0.1 256.1.1.1
```

Para cada entrada, o programa informa `aceita` ou `rejeita` e o caminho de estados. Uma rejeição é um resultado normal e não interrompe o processamento dos próximos endereços.

Para digitar endereços, um por linha:

```console
python src/automato.py
```

Finalize a entrada com **Ctrl+Z e Enter no Windows**, ou **Ctrl+D no Linux/macOS**. Também é possível redirecionar um arquivo de texto para a entrada padrão. Linhas vazias são processadas e rejeitadas; espaços não são removidos. Apenas o terminador de cada linha é retirado.

Para testar entradas vazias, espaços ou um endereço iniciado por sinal pela linha de comando, preserve as aspas e use `--` para encerrar as opções:

```console
python src/automato.py -- "" "192.168.0.1 " "-1.2.3.4"
```

Para consultar a tabela completa do AFD:

```console
python src/automato.py --tabela
```

## Como o autômato funciona

O reconhecimento em `reconhecer(palavra)` lê um caractere por vez e consulta `DELTA[estado]`. Não usa regex, `split`, conversão do octeto em inteiro ou bibliotecas de validação de IP.

O código explicita os componentes da definição formal: `Q`, `SIGMA`, `DELTA`, `Q0` e `F`. São **33 estados**, **7 estados finais** e **363 transições** para os 11 símbolos do alfabeto. As quatro cópias da tabela de um octeto são conectadas por pontos; somente estados do quarto octeto podem aceitar a palavra completa.

O estado `erro` é um poço: após uma entrada inválida, a leitura continua nele até o fim. O caminho sempre contém o estado inicial e mais um estado por caractere. Cada novo endereço começa novamente em `Q0`.

Consulte [a modelagem e a tabela completa](docs/modelagem.md) para o significado dos estados, a definição formal e a expressão regular equivalente.

## Testes automáticos

Execute o relatório de testes:

```console
python testes/test_automato.py
```

São **30 palavras**: os **9 casos obrigatórios** do enunciado, **10 válidos próprios** e **11 inválidos próprios**. O PDF exige pelo menos 10 válidos e 10 inválidos próprios; o caso adicional completa as 30 palavras.

Cada palavra é processada pelo mesmo reconhecedor da aplicação e mostra `Entrada`, `Resultado` (aceita/rejeita) e `Caminho` de estados, como na execução normal. Em seguida, aparecem `Esperado` e `Teste` (`PASSOU` ou `FALHOU`), conforme a comparação exigida no enunciado.

O script executa todas as palavras e apresenta um resumo ao final. Se algum resultado não corresponder ao esperado, termina com código de saída 1. Não há geração de milhares de casos nem verificações adicionais de estrutura ou terminal.

## Estrutura

```text
lfa-enderecos-ipv4/
├── README.md
├── .gitignore
├── src/
│   └── automato.py
├── testes/
│   └── test_automato.py
└── docs/
    ├── .gitkeep
    └── modelagem.md
```

## Estado da entrega

O AFD, a execução pelo terminal, os testes automáticos e a documentação da modelagem estão implementados.

Ainda serão produzidos os entregáveis `docs/relatorio.pdf` (4 a 8 páginas) e `docs/diagrama.png`. O relatório deverá incluir o problema, significado dos estados, definição formal, tabela, diagrama, testes, decisões, limitações e expressão regular equivalente. Também falta preparar a apresentação de até 10 minutos.

## Histórico do sorteio

Em 25/11/2026, o primeiro sorteio, `secrets.randbelow(19) + 1`, selecionou o tema 15. A pedido do integrante, foi realizado um novo sorteio uniforme entre os outros 18 temas, excluindo o 15, com `secrets.choice`. O resultado foi **14 - Endereços IPv4**, com probabilidade de **1/18** entre as opções restantes.
