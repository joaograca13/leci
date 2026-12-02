# nem sei descrever o que e que isto pede
# remover todos os numeros > n e < -n

lista=[-5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5]


n = int(input("numero qualquer: "))

def removeElementsInRange(arr, n):

    lst=[]
    i = 0
    while i < len(arr):
        if arr[i] > n or arr[i] < -n: 
            lst.append(0)
        else:
            lst.append(arr[i])

        i += 1

    lst_ordenado = sorted(lst, key = lambda x: (x == 0, x))
    return lst_ordenado


print(removeElementsInRange(lista, n))
