palavra = "255.67.23.0"
partes = palavra.split(".")

if len(partes) != 4:
    raise ValueError("O endereço deve ter exatamente quatro partes.")

for parte in partes:
    # Rejeita partes vazias, como em "192..0.1".
    if parte == "":
        raise ValueError("Não pode haver uma parte vazia.")

    # Confere os caracteres antes de tentar converter para inteiro.
    for caractere in parte:
        if caractere not in "0123456789":
            raise ValueError("Cada parte deve conter apenas dígitos de 0 a 9.")

    # "0" é permitido; "00" e "01" não são.
    if len(parte) > 1 and parte[0] == "0":
        raise ValueError("Não são permitidos zeros à esquerda.")

    numero = int(parte)

    if not (0 <= numero <= 255):
        raise ValueError("Cada número deve estar entre 0 e 255.")

print(partes)
print("IP válido:", palavra)