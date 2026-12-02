
from jocs import janken, nana


def mostrar_menu():
    print("\n========== BENVINGUT/DA AL MINI ARCADE ==========")
    print("1. Jugar a Pedra, Paper, Tisora")
    print("2. Jugar a Endevinar el Número")
    print("S. Sortir")
    print("=================================================")


def main():
    while True:
        mostrar_menu()
        opcio = input("Escull una opció: ").strip().lower()

        if opcio == "1":
            janken()
        elif opcio == "2":
            nana()
        elif opcio == "s":
            print("Gràcies per jugar! Fins aviat.")
            break
        else:
            print("Opció no vàlida. Torna-ho a intentar.")


if __name__ == "__main__":
    main()
