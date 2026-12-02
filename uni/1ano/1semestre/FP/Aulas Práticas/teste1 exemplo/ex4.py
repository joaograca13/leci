#fazer funcao factorial
#com for ou while

n = int(input("numero: "))

def factorial(n):
    assert isinstance(n, int)
    assert n >= 0              

    i = 1
    while n > 1:
        i *= n
        n -= 1

        if n == 0 or n == 1:
            return 1
        
    return i

print("factorial de", n, "é", factorial(n))