# Palavras proibidas

Projeto da disciplina Linguagens Formais e Autômatos (LFA).

## Tema e sorteio

- Número sorteado: **15**.
- Tema: **Palavras proibidas**.
- Tipo: AFN → AFD.
- Fonte: `Trabalho-LFA-Automatos-na-Pratica.pdf`, lista de temas na página 3 e especificação na página 13.
- Sorteio realizado em 25/11/2026 com `secrets.randbelow(19) + 1`, usando o gerador aleatório do sistema operacional, com probabilidade uniforme de 1/19 para cada número. Foi realizado um único sorteio.

## Estado atual

Somente a estrutura inicial foi criada. Os arquivos Python contêm apenas comentários: o autômato, a execução no terminal e os testes ainda não foram implementados.

## Objetivo a implementar

Detectar textos que contenham `bug`, `erro` ou `falha` como trecho, usando o alfabeto de letras minúsculas de `a` a `z` e espaço. O programa deverá montar um AFN para cada palavra, unir os AFNs por ε e determinizar por construção de subconjuntos. A classificação será feita pelo AFD gerado, cuja tabela deverá ser exibida.

## Estrutura inicial

```text
Palavras proibidas/
├── README.md
├── src/
│   └── automato.py
├── testes/
│   └── test_automato.py
└── docs/
```

## Pendências

- Informar os integrantes do grupo.
- Modelar e implementar o autômato conforme o PDF.
- Implementar os testes obrigatórios e pelo menos 10 casos válidos e 10 inválidos próprios.
- Documentar os comandos de execução após a implementação.
- Produzir `docs/relatorio.pdf` e `docs/diagrama.png` posteriormente. Esses arquivos ainda não existem; `docs/` está vazia.
