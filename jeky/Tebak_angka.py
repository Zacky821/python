import random

def main():
    print("=== GAME TEBAK ANGKA ===")
    print("Komputer telah memilih angka dari 1 sampai 100.")
    print("Coba tebak angkanya!\n")

    angka_rahasia = random.randint(1, 100)
    percobaan = 7  # Jumlah kesempatan

    for i in range(1, percobaan + 1):
        try:
            tebakan = int(input(f"Tebakan ke-{i}: "))
        except ValueError:
            print("Masukkan angka yang valid!\n")
            continue

        if tebakan < angka_rahasia:
            print("Terlalu kecil!\n")
        elif tebakan > angka_rahasia:
            print("Terlalu besar!\n")
        else:
            print(f"Benar! Angkanya adalah {angka_rahasia}. 🎉")
            print(f"Kamu menebak dalam {i} percobaan.\n")
            break
    else:
        print(f"\nKesempatan habis! Angka yang benar adalah {angka_rahasia}.")

    print("\n=== Permainan Selesai ===")

if __name__ == "__main__":

    main()
