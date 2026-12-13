ryggsäck = ["ficklampa", "vattenflaska", "karta", "kompass"]

try:
    val = int(input("Vilket föremål vill du ta fram (0-3)? "))
    print(f"Du tog fram: {ryggsäck[val]}")
except ValueError:
    print("IDIOT! Du måste skriva in en siffra, inte text.")
except IndexError:
    print("Det numret finns inte i ryggsäcken, välj en siffra mellan 0 och 3.")