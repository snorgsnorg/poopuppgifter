def registrera_anvandare(anvandarnamn, alder):
    if not anvandarnamn.strip():
        raise ValueError("Användarnamnet får icke vara tomt eller bara innehålla mellanslag.")
    if not isinstance(alder, int) or isinstance(alder, bool):
        raise TypeError("Åldern måste anges som ett heltal bum.")
    if alder < 13:
        raise ValueError("Du måste vara minst 13 år gammal för att registrera dig dumbahh.")
    
    print(f"Användaren '{anvandarnamn}' ({alder} år) har registrerats.")

testfall = [
    ("   ", 20),
    ("Jonte", "25"),
    ("Kalle", 10),
    ("Erik", 16)
]

for namn, alder in testfall:
    try:
        print(f"Testar ({repr(namn)}, {repr(alder)}):")
        registrera_anvandare(namn, alder)
    except (ValueError, TypeError) as fel:
        print(f"Fel ({type(fel).__name__}): {fel}")
    print()