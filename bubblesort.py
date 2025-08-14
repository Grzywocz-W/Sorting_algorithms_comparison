def sortowanie_babelkowe(dane):
    n=len(dane)
    for i in range(n-1):
        for j in range(0,n-i-1):
            if dane[j] > dane[j+1]:
                t=dane[j+1]
                dane[j+1]=dane[j]
                dane[j]=t
    return dane

dane_do_sort=[23,45,3,14,98,46,7,30,24]
print("Dane przed sortowaniem:\n",dane_do_sort)
dane_posortowane=sortowanie_babelkowe(dane_do_sort)
print("Dane posortowane (Bubble Sort):\n",dane_posortowane)