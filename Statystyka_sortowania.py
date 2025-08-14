import os
import time
import random
from insertSort import sortowanie_przez_wstawianie
from bubblesort import sortowanie_babelkowe
from quicksort import quick_sort
from heapsort import heapsort,heapify
from mergesort import merge_sort,merge

#Pierwsza lista to maly zbior 20 elementow, druga lista to zbior sredni 200 elementow a trzecia lista to duzy zbior 50000 elementow
dane_do_sort=[[],[],[]]
for i in range(20):
    p=random.randint(0,1000)
    dane_do_sort[0].append(p)
for i in range(200):
    p = random.randint(0, 10000)
    dane_do_sort[1].append(p)
for i in range(50000):
    p = random.randint(0, 1000000)
    dane_do_sort[2].append(p)

def czas_algorytmu(algorytm,dane):
    start_time=time.perf_counter()
    algorytm(dane)
    end_time=time.perf_counter()
    czas = end_time - start_time
    return czas

algorytmy = {
    "Sortowanie przez wstawianie" : sortowanie_przez_wstawianie,
    "Sortowanie babelkowe" : sortowanie_babelkowe,
    "Quick sort" : quick_sort,
    "Heapsort" : heapsort,
    "Merge sort" : merge_sort,
}
czasy=[]      #lista czasow sortowan aktualizowana dla kazdego algorytmu
wyniki=[]     #lista slownikow ze statystyka dla poszczegolnego algorytmu

for nazwa_algorytmu, funkcja_algorytmu in algorytmy.items():
    for i in range(3):
        czas_pojedynczego_sortowania=czas_algorytmu(funkcja_algorytmu,dane_do_sort[i])
        czasy.append(czas_pojedynczego_sortowania)
        wyniki.append({
            "Algorytm": nazwa_algorytmu,
            "liczba posortowanych elementow": len(dane_do_sort[i]),
            "czas sortowania": czasy[i],
        })
    czasy.clear()

plik_do_zapisu="raport_sortowan.txt"
def zapis_do_pliku(nazwa_pliku,dane):
    try:
        with open(nazwa_pliku,"w") as plik:
            plik.write("RAPORT ALGORYTMOW SORTOWANIA \n")
            plik.write("\n")
            plik.write(f"LP. {'NAZWA':^30} ---   {'LICZBA SORTOWANYCH ELEMENTOW':^30} ---    {'CZAS(s)':^30}   \n")
            for i in range(len(dane)):
                slownik=dane[i]
                wartosci=list(slownik.values())
                plik.write(f"{i+1}. {wartosci[0]:^30}  ---  {wartosci[1]:^30}  ---  {wartosci[2]:^30}  \n")
            plik.close()
            return None
    except FileNotFoundError:
        print("Plik do zapisu nie znaleziony")

zapis_do_pliku(plik_do_zapisu,wyniki)