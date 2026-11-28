# Modelagem do AFD de endereços IPv4

## Linguagem reconhecida

Uma palavra válida contém quatro octetos separados por três pontos. Cada octeto representa um valor de 0 a 255 e não pode ter zeros à esquerda, exceto o próprio `0`. Somente os dígitos ASCII de `0` a `9` e o ponto pertencem ao alfabeto. Espaços, sinais, letras, dígitos Unicode e partes vazias são rejeitados.

Esta especificação corresponde ao tema 14, página 12 do enunciado. As exigências gerais de implementação, testes e relatório estão nas páginas 1 e 2.

## Definição formal

O autômato é M = (Q, Σ, δ, q₀, F).

- **Σ** = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, .}.
- **S** = {inicio, zero, um, dois, 3a9, 10a24, 25, fim}.
- **Q** = {qᵢ_s | i pertence a {1, 2, 3, 4} e s pertence a S} ∪ {erro}.
- **q₀** = q1_inicio.
- **F** = {q4_zero, q4_um, q4_dois, q4_3a9, q4_10a24, q4_25, q4_fim}.
- **δ** é a função total de Q × Σ em Q descrita na tabela completa abaixo.

São 33 estados, 7 finais e 363 transições. No código, esses elementos aparecem como `Q`, `SIGMA`, `DELTA`, `Q0` e `F`.

O número `i` identifica qual octeto está sendo lido; os anteriores já foram concluídos e separados por ponto. Por exemplo, `q3_25` significa que os dois primeiros octetos estão completos e o prefixo do terceiro é `25`. Ser final significa aceitar **se a entrada terminar naquele estado**, não interromper a leitura antecipadamente.

## Significado dos estados de cada octeto

| Sufixo | Informação lembrada | Continuação por dígitos |
| --- | --- | --- |
| `inicio` | Nenhum dígito lido no octeto atual | `0` leva a `zero`; `1` a `um`; `2` a `dois`; `3` a `9` a `3a9` |
| `zero` | O octeto contém somente `0` | Nenhuma; evita zeros à esquerda |
| `um` | Foi lido somente `1` | Qualquer dígito leva a `10a24` |
| `dois` | Foi lido somente `2` | `0` a `4` levam a `10a24`; `5` a `25`; `6` a `9` a `fim` |
| `3a9` | Foi lido um único dígito de `3` a `9` | Qualquer dígito leva a `fim`, formando 30 a 99 |
| `10a24` | Foram lidos dois dígitos, de 10 a 24 | Qualquer dígito leva a `fim`, formando 100 a 249 |
| `25` | Foram lidos os dígitos `25` | Somente `0` a `5`, formando 250 a 255, levam a `fim` |
| `fim` | Há dois dígitos de 26 a 99, ou três de 100 a 255 | Nenhuma; um novo dígito ultrapassaria o limite |

Todos os estados exceto `inicio` representam um octeto completo e válido. Nos blocos 1, 2 e 3, um ponto leva ao `inicio` do bloco seguinte. No bloco 4, qualquer ponto leva a `erro`. Um ponto no estado `inicio` também leva a `erro`.

`fim` não significa o fim do endereço: significa apenas que o octeto não pode receber outro dígito. `zero` foi mantido separado para deixar a proibição de zeros à esquerda evidente. O AFD prioriza a clareza da modelagem; não se afirma que ele seja mínimo.

## Estado de erro e caminho

O estado `erro` é não final e absorvente. Toda transição inválida leva a ele e todos os símbolos seguintes permanecem nele. Caracteres fora de Σ são tratados pela implementação como entrada no mesmo poço.

O caminho contém q₀ antes de qualquer leitura e um estado depois de cada caractere. A palavra vazia é rejeitada em q₀. Uma nova chamada de `reconhecer` sempre começa em q₀, independentemente do resultado anterior.

Para `0.0.0.0`, o caminho é:

```text
q1_inicio -> q1_zero -> q2_inicio -> q2_zero -> q3_inicio -> q3_zero -> q4_inicio -> q4_zero
```

Para `256.1.1.1`, o terceiro dígito já leva ao poço:

```text
q1_inicio -> q1_dois -> q1_25 -> erro -> erro -> erro -> erro -> erro -> erro -> erro
```

## Expressão regular equivalente

Na notação abaixo, `+` indica união, a justaposição indica concatenação e cada dígito é um símbolo literal. Os nomes são abreviações de expressões, e P representa exclusivamente o símbolo ponto.

```text
D = (0+1+2+3+4+5+6+7+8+9)
N = (1+2+3+4+5+6+7+8+9)
A = (0+1+2+3+4)
B = (0+1+2+3+4+5)
P = símbolo literal .

O = (0 + N + ND + 1DD + 2AD + 25B)
L = OPOPOPO
```

Em O, as alternativas cobrem respectivamente 0, 1 a 9, 10 a 99, 100 a 199, 200 a 249 e 250 a 255. L concatena quatro octetos e três pontos. Essas são as mesmas possibilidades permitidas pelos caminhos do AFD. A expressão é documentação matemática e não é utilizada pelo reconhecedor.

## Testes e decisões

O script `testes/test_automato.py` mantém os 9 casos obrigatórios e 20 casos próprios (10 válidos e 10 inválidos). Também verifica limites numéricos em todas as posições, zeros à esquerda, caracteres inválidos, entrada longa, estrutura da tabela, caminho, poço, reinicialização e interface de terminal. O comando documentado no README mostra esperado, obtido e aprovação para cada caso explícito.

O programa valida apenas o formato definido no enunciado. Não verifica se o endereço está em uso, se é público ou privado, nem a configuração da rede. Por isso, `0.0.0.0` e `255.255.255.255` são aceitos conforme os testes obrigatórios. CIDR, IPv6 e formatos abreviados não fazem parte da linguagem.

Na entrada por linhas, apenas o terminador é removido; espaços são preservados e rejeitados. A rejeição não encerra o processamento dos próximos endereços. Código, tabela e expressão regular devem servir de base para o futuro relatório e diagrama; este documento não substitui `relatorio.pdf` e `diagrama.png`.

## Tabela completa de transições

A tabela foi extraída de `DELTA`, a mesma tabela usada no reconhecimento. A coluna final informa o papel do estado. Todos os caracteres fora das colunas abaixo levam a `erro`.

| Estado | `0` | `1` | `2` | `3` | `4` | `5` | `6` | `7` | `8` | `9` | `.` | Papel |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `q1_inicio` | `q1_zero` | `q1_um` | `q1_dois` | `q1_3a9` | `q1_3a9` | `q1_3a9` | `q1_3a9` | `q1_3a9` | `q1_3a9` | `q1_3a9` | `erro` | Inicial |
| `q1_zero` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `q2_inicio` | - |
| `q1_um` | `q1_10a24` | `q1_10a24` | `q1_10a24` | `q1_10a24` | `q1_10a24` | `q1_10a24` | `q1_10a24` | `q1_10a24` | `q1_10a24` | `q1_10a24` | `q2_inicio` | - |
| `q1_dois` | `q1_10a24` | `q1_10a24` | `q1_10a24` | `q1_10a24` | `q1_10a24` | `q1_25` | `q1_fim` | `q1_fim` | `q1_fim` | `q1_fim` | `q2_inicio` | - |
| `q1_3a9` | `q1_fim` | `q1_fim` | `q1_fim` | `q1_fim` | `q1_fim` | `q1_fim` | `q1_fim` | `q1_fim` | `q1_fim` | `q1_fim` | `q2_inicio` | - |
| `q1_10a24` | `q1_fim` | `q1_fim` | `q1_fim` | `q1_fim` | `q1_fim` | `q1_fim` | `q1_fim` | `q1_fim` | `q1_fim` | `q1_fim` | `q2_inicio` | - |
| `q1_25` | `q1_fim` | `q1_fim` | `q1_fim` | `q1_fim` | `q1_fim` | `q1_fim` | `erro` | `erro` | `erro` | `erro` | `q2_inicio` | - |
| `q1_fim` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `q2_inicio` | - |
| `q2_inicio` | `q2_zero` | `q2_um` | `q2_dois` | `q2_3a9` | `q2_3a9` | `q2_3a9` | `q2_3a9` | `q2_3a9` | `q2_3a9` | `q2_3a9` | `erro` | - |
| `q2_zero` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `q3_inicio` | - |
| `q2_um` | `q2_10a24` | `q2_10a24` | `q2_10a24` | `q2_10a24` | `q2_10a24` | `q2_10a24` | `q2_10a24` | `q2_10a24` | `q2_10a24` | `q2_10a24` | `q3_inicio` | - |
| `q2_dois` | `q2_10a24` | `q2_10a24` | `q2_10a24` | `q2_10a24` | `q2_10a24` | `q2_25` | `q2_fim` | `q2_fim` | `q2_fim` | `q2_fim` | `q3_inicio` | - |
| `q2_3a9` | `q2_fim` | `q2_fim` | `q2_fim` | `q2_fim` | `q2_fim` | `q2_fim` | `q2_fim` | `q2_fim` | `q2_fim` | `q2_fim` | `q3_inicio` | - |
| `q2_10a24` | `q2_fim` | `q2_fim` | `q2_fim` | `q2_fim` | `q2_fim` | `q2_fim` | `q2_fim` | `q2_fim` | `q2_fim` | `q2_fim` | `q3_inicio` | - |
| `q2_25` | `q2_fim` | `q2_fim` | `q2_fim` | `q2_fim` | `q2_fim` | `q2_fim` | `erro` | `erro` | `erro` | `erro` | `q3_inicio` | - |
| `q2_fim` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `q3_inicio` | - |
| `q3_inicio` | `q3_zero` | `q3_um` | `q3_dois` | `q3_3a9` | `q3_3a9` | `q3_3a9` | `q3_3a9` | `q3_3a9` | `q3_3a9` | `q3_3a9` | `erro` | - |
| `q3_zero` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `q4_inicio` | - |
| `q3_um` | `q3_10a24` | `q3_10a24` | `q3_10a24` | `q3_10a24` | `q3_10a24` | `q3_10a24` | `q3_10a24` | `q3_10a24` | `q3_10a24` | `q3_10a24` | `q4_inicio` | - |
| `q3_dois` | `q3_10a24` | `q3_10a24` | `q3_10a24` | `q3_10a24` | `q3_10a24` | `q3_25` | `q3_fim` | `q3_fim` | `q3_fim` | `q3_fim` | `q4_inicio` | - |
| `q3_3a9` | `q3_fim` | `q3_fim` | `q3_fim` | `q3_fim` | `q3_fim` | `q3_fim` | `q3_fim` | `q3_fim` | `q3_fim` | `q3_fim` | `q4_inicio` | - |
| `q3_10a24` | `q3_fim` | `q3_fim` | `q3_fim` | `q3_fim` | `q3_fim` | `q3_fim` | `q3_fim` | `q3_fim` | `q3_fim` | `q3_fim` | `q4_inicio` | - |
| `q3_25` | `q3_fim` | `q3_fim` | `q3_fim` | `q3_fim` | `q3_fim` | `q3_fim` | `erro` | `erro` | `erro` | `erro` | `q4_inicio` | - |
| `q3_fim` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `q4_inicio` | - |
| `q4_inicio` | `q4_zero` | `q4_um` | `q4_dois` | `q4_3a9` | `q4_3a9` | `q4_3a9` | `q4_3a9` | `q4_3a9` | `q4_3a9` | `q4_3a9` | `erro` | - |
| `q4_zero` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | Final |
| `q4_um` | `q4_10a24` | `q4_10a24` | `q4_10a24` | `q4_10a24` | `q4_10a24` | `q4_10a24` | `q4_10a24` | `q4_10a24` | `q4_10a24` | `q4_10a24` | `erro` | Final |
| `q4_dois` | `q4_10a24` | `q4_10a24` | `q4_10a24` | `q4_10a24` | `q4_10a24` | `q4_25` | `q4_fim` | `q4_fim` | `q4_fim` | `q4_fim` | `erro` | Final |
| `q4_3a9` | `q4_fim` | `q4_fim` | `q4_fim` | `q4_fim` | `q4_fim` | `q4_fim` | `q4_fim` | `q4_fim` | `q4_fim` | `q4_fim` | `erro` | Final |
| `q4_10a24` | `q4_fim` | `q4_fim` | `q4_fim` | `q4_fim` | `q4_fim` | `q4_fim` | `q4_fim` | `q4_fim` | `q4_fim` | `q4_fim` | `erro` | Final |
| `q4_25` | `q4_fim` | `q4_fim` | `q4_fim` | `q4_fim` | `q4_fim` | `q4_fim` | `erro` | `erro` | `erro` | `erro` | `erro` | Final |
| `q4_fim` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | Final |
| `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | `erro` | Poço |
