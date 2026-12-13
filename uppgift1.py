from datetime import datetime

nuvarande_år = datetime.now().year

while True:
    try:
        ålder = int(input("Hur gammal är du? "))
        födelseår = nuvarande_år - ålder
        print(f"Du föddes år {födelseår} (eller {födelseår - 1} om du inte fyllt år ännu i år).")
        break
    except ValueError:
        print("Nämen apa! Du måste skriva in din ålder med siffror, inte bokstäver tröga jävel. Försök igen!\n")