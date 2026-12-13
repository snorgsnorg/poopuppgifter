def dela_nota(totalt, antal_personer):
    return totalt / antal_personer

try:
    totalt = float(input("Vad blev notan på totalt (kr)? "))
    antal_personer = int(input("Hur många personer ska dela på notan? "))
    
    per_person = dela_nota(totalt, antal_personer)
    print(f"Varje person ska betala: {per_person:.2f} kr")
except ValueError:
    print("Du måste mata in siffror (använd punkt för decimaler).")
except ZeroDivisionError:
    print("Ni kan inte vara 0 personer som delar på notan.")