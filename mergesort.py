def merge_sort(lista):
    if len(lista) <= 1:
        return lista

    srodek = len(lista) // 2
    lewa_polowa = lista[:srodek]
    prawa_polowa = lista[srodek:]

    # Wywolanie rekurencyjne mergesort na obu polowach
    posortowana_lewa = merge_sort(lewa_polowa)
    posortowana_prawa = merge_sort(prawa_polowa)

    # Scalenie posortowanych w jedna liste
    return merge(posortowana_lewa, posortowana_prawa)

def merge(lewo, prawo):
    posortowana_lista = []
    i = j = 0
    # porowanie elementow i scalenie ich w odpowiedniej kolejności
    while i < len(lewo) and j < len(prawo):
        if lewo[i] < prawo[j]:
            posortowana_lista.append(lewo[i])
            i += 1
        else:
            posortowana_lista.append(prawo[j])
            j += 1

    # Dodanie pozostałych elementow z lewej i prawej listy (jeśli są)
    while i < len(lewo):
        posortowana_lista.append(lewo[i])
        i += 1
    while j < len(prawo):
        posortowana_lista.append(prawo[j])
        j += 1
    return posortowana_lista

dane_do_sort=[23,45,3,14,98,46,7,30,24]
print("Dane przed sortowaniem:\n",dane_do_sort)
dane_posortowane=merge_sort(dane_do_sort)
print("Dane posortowane (Merge Sort):\n",dane_posortowane)
