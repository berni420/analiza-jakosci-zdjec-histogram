
## zakres zadania

1. wczytanie zdalnego zdjecia 
2. wyswietlenie histogramu jasnosci calego obrazu
3. wyswietlenie histogramow kanalow rgb
4. automatyczna ocena jakosci zdjecia na podstawie cech histogramu
5. bonus: poprawa jakosci zdjecia poprzez wyrownanie histogramu

## opis algorytmu

Algorytm analizuje histogram jasnosci obrazu i oblicza:
- udzial bardzo ciemnych i bardzo jasnych pikseli (clipping)
- kontrast na podstawie percentyli
- srednie odchylenie jasnosci
- entropie histogramu jako miara ilosci szczegolow

Na podstawie tych wartosci obraz jest klasyfikowany jako:
jakosc niska, srednia lub dobra.

## bonus

Dla obrazow ocenionych jako wadliwe zastosowano wyrownanie histogramu,
ktore poprawia kontrast i rozklad jasnosci.

## uruchomienie

Miłosz Bernacki