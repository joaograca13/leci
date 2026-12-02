# contar quantos digitos tem uma string
# isdigit() verifica se a string so tem digitos


str = input("diz uma frase zigga: ")

def CountDigits(str):

    contador = 0
    i = 0
    while i < len(str):
        if str[i].isdigit():
            contador += 1
        i += 1
    return contador


print(CountDigits(str))