# Liczby Pierwsze - Sito Eratostenesa

## Opis
Projekt jest implementacją rozwiązania problemu algorytmicznego [SPOJ PRIME_T](https://pl.spoj.com/problems/PRIME_T/).
Program wykorzystuje algorytm **Sita Eratostenesa** do szybkiego generowania liczb pierwszych w zadanym zakresie, zamiast mniej wydajnego sprawdzania dzielników dla każdej liczby osobno.

## Jak działa algorytm?
Sito Eratostenesa działa na zasadzie eliminacji:
1.  Tworzymy listę wszystkich liczb w zakresie od 2 do $n$.
2.  Zaczynamy od pierwszej liczby pierwszej (2) i wykreślamy wszystkie jej wielokrotności (4, 6, 8...).
3.  Przechodzimy do następnej niewykreślonej liczby (3) i wykreślamy jej wielokrotności.
4.  Powtarzamy proces do pierwiastka z $n$.
5.  Liczby, które nie zostały wykreślone, są liczbami pierwszymi.

Złożoność obliczeniowa tego rozwiązania to $O(n \log \log n)$.

## Uruchomienie
Wymagany jest Python 3.

```bash
python main.py
