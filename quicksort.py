def quick_sort(dane):
    if len(dane) <= 1:
        return dane
    else:
        piwot = dane[len(dane) // 2]
        lewo = [x for x in dane if x<piwot]
        srodek = [x for x in dane if x==piwot]
        prawo = [x for x in dane if x>piwot]
        return quick_sort(lewo) + srodek + quick_sort(prawo)

dane_do_sort=[23,45,3,14,98,46,7,30,24]
print("Dane przed sortowaniem:\n",dane_do_sort)
dane_posortowane=quick_sort(dane_do_sort)
print("Dane posortowane (Quick sort):\n",dane_posortowane)