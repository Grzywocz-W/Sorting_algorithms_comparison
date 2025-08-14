def heapify(lista, n, i):
    najwiekszy = i  # korzeń
    lewy = 2 * i + 1  # Lewy potomak
    prawy = 2 * i + 2  # Prawy potomak

    if lewy < n and lista[lewy] > lista[najwiekszy]:
        najwiekszy = lewy

    if prawy < n and lista[prawy] > lista[najwiekszy]:
        najwiekszy = prawy

    # jesli największy element nie jest korzeniem, zamieniamy je miejscami
    if najwiekszy != i:
        lista[i], lista[najwiekszy] = lista[najwiekszy], lista[i]
        heapify(lista, n, najwiekszy)

def heapsort(lista):
    n = len(lista)
    # rozpoczynamy od ostatniego wezla, który ma liscie
    for i in range((n // 2) - 1, -1, -1):
        heapify(lista, n, i)

    # redukujemy kopiec ustawiajac najwiekszy element na koncu listy
    for i in range(n - 1, 0, -1):
        # Najwiekszy element idzie na koniec
        lista[i], lista[0] = lista[0], lista[i]
        # wywolanie heapify na zredukowanej czesci kopca
        heapify(lista, i, 0)
    return lista

dane_do_sort=[23,45,3,14,98,46,7,30,24]
print("Dane przed sortowaniem:\n",dane_do_sort)
dane_posortowane=heapsort(dane_do_sort)
print("Dane posortowane (Heap Sort):\n",dane_posortowane)