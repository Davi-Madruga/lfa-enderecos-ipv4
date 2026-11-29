# Endereços IPv4

Projeto de Linguagens Formais e Autômatos (LFA), tema 14. Utiliza um AFD para validar endereços IPv4: quatro números de 0 a 255, separados por pontos e sem zeros à esquerda. Mostra se a entrada é aceita ou rejeitada e o caminho dos estados percorridos.

**Integrante:** Davi Farias Madruga.

## Como rodar

É necessário **Python 3.10 ou superior**. Não é preciso compilar nem instalar bibliotecas adicionais.

Abra o terminal na pasta do projeto e execute:

```console
python src/automato.py 192.168.0.1
```

Para digitar vários endereços, um por linha:

```console
python src/automato.py
```

Digite o endereço e pressione Enter. Para encerrar: Ctrl+Z e Enter no Windows, ou Ctrl+D no Linux/macOS.

Para executar os 30 testes automáticos:

```console
python testes/test_automato.py
```
