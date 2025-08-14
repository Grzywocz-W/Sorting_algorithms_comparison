def sortowanie_przez_wstawianie(dane):
    for i in range(1,len(dane)):
        pocz=dane[i]
        j=i-1
        while j>=0 and pocz < dane[j]:
            dane[j+1]=dane[j]
            j=j-1
        dane[j+1]=pocz
    return dane


dane_do_sort=[23,45,3,14,98,46,7,30,24]
print("Dane przed sortowaniem:\n",dane_do_sort)
dane_posortowane=sortowanie_przez_wstawianie(dane_do_sort)
print("Dane posortowane (Insert Sort):\n",dane_posortowane)