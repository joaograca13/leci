# organizar a lista, negativos para a frente o os positivos para tras

lista=[-5, 4, -3, 2, -1, 0, 1, -2, 3, -4, 5]


def movePositiveBackandNegativeFront(arr):

    positivos=[]
    negativos=[]
    i = 0

    while i < len(arr):
        if arr[i] < 0:
            negativos.append(arr[i])
        else:
            positivos.append(arr[i])
        i += 1

    return negativos + positivos

print(movePositiveBackandNegativeFront(lista))