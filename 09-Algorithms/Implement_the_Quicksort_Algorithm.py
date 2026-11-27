def quicksort(lista):
    # caso base: lista vuota o con un solo elemento
    if len(lista) <= 1:
        return lista

    # scelta del pivot
    pivot = lista[len(lista) // 2]

    # partizione
    minori = [x for x in lista if x < pivot]
    uguali = [x for x in lista if x == pivot]
    maggiori = [x for x in lista if x > pivot]

    return quicksort(minori) + uguali + quicksort(maggiori)


quicksort([1, 5, 4, 6])
