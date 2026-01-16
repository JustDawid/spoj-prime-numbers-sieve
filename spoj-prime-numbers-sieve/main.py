def main():
    n = 10
    primes = filtruj(n)
    for i in range(n + 1):
        if i in primes:
            print(f"{i} TAK")
        else:
            print(f"{i} NIE")
    
def filtruj(n):
    liczby = [True] * (n + 1)
    liczby[0] = liczby[1] = False 

    for i in range(2, int(n**0.5) + 1):
        if liczby[i]:
            for j in range(i * i, n + 1, i):
                liczby[j] = False

    return [i for i, prime in enumerate(liczby) if prime]

main()