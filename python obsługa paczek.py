
ilosc_paczek_do_spakowania = int(input("Ile paczek chcesz spakować? "))

liczba_paczek = 0
wyslane_kg = 0
aktualna_waga_paczki = 0

max_puste_kg = 0
nr_paczki_max = 0

for i in range(ilosc_paczek_do_spakowania):
    print(f"\nElement {i + 1} z {ilosc_paczek_do_spakowania}")

    try:
        waga = int(input("Podaj wagę elementu (1-10 kg): "))
    except ValueError:
        print("Błąd: Wprowadź liczbę.")
        break
    if waga < 1 or waga > 10:
        print("Nieprawidłowa waga elementu")
        break
    if aktualna_waga_paczki + waga > 20:

        liczba_paczek += 1
        wyslane_kg += aktualna_waga_paczki
        puste = 20 - aktualna_waga_paczki

        # Śledzenie najgorszej paczki
        if puste > max_puste_kg:
            max_puste_kg = puste
            nr_paczki_max = liczba_paczek


        aktualna_waga_paczki = waga

    else:
        # Element mieści się w obecnej paczce
        aktualna_waga_paczki += waga



if aktualna_waga_paczki > 0:
    liczba_paczek += 1
    wyslane_kg += aktualna_waga_paczki

    puste = 20 - aktualna_waga_paczki
    if puste > max_puste_kg:
        max_puste_kg = puste
        nr_paczki_max = liczba_paczek

suma_pustych = (liczba_paczek * 20) - wyslane_kg

print("\n--- PODSUMOWANIE ŁADOWANIA ---")
print(f"Wysłano paczek: {liczba_paczek}")
print(f"Wysłano kg: {wyslane_kg}")
print(f"Suma pustych kilogramów: {suma_pustych}kg")
if liczba_paczek > 0:
    print(f"Najwięcej pustych kilogramów ma paczka {nr_paczki_max} ({max_puste_kg}kg)")
else:
    print("Nie wysłano żadnych paczek.")
