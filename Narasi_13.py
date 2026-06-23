import matplotlib.pyplot as plt

def tambah_anime():
    judul = input("Judul anime : ")
    genre = input("Genre : ")
    episode = input("Jumlah episode : ")
    status = input("Status (Selesai/Belum selesai) : ")

    file = open("anime.txt", "a")
    file.write(f"{judul},{genre},{episode},{status}\n")
    file.close()

    print("ANIME BERHASIL DITAMBAHKAN!!!.")

def lihat_anime():
    try:
        file = open("anime.txt", "r")

        print("\nDaftar Anime")
        for data in file:
            judul, genre, episode, status = data.strip().split(",")
            print(f"Judul : {judul}")
            print(f"Genre : {genre}")
            print(f"Episode : {episode}")
            print(f"Status : {status}")
            print("-"*20)

        file.close()

    except FileNotFoundError:
        print("Belum ada data anime.")

def grafik_status():
    selesai = 0
    belum = 0

    try:
        file = open("anime.txt", "r")

        for data in file:
            judul, genre, episode, status = data.strip().split(",")

            if status.lower() == "selesai":
                selesai += 1
            else:
                belum += 1

        file.close()

        status_anime = ["Selesai", "Belum Selesai"]
        jumlah = [selesai, belum]

        plt.bar(status_anime, jumlah)
        plt.xlabel("Status")
        plt.ylabel("Jumlah Anime")
        plt.title("Grafik Status Anime")
        plt.show()

    except FileNotFoundError:
        print("Data anime belum tersedia.")

while True:
    print("\n=== MENU MANAJEMEN ANIME ===")
    print("1. Tambah Anime")
    print("2. Lihat Daftar Anime")
    print("3. Tampilkan Grafik")
    print("4. Keluar")

    try:
        pilihan = int(input("Pilih menu : "))

        if pilihan == 1:
            tambah_anime()

        elif pilihan == 2:
            lihat_anime()

        elif pilihan == 3:
            grafik_status()

        elif pilihan == 4:
            print("Program selesai.")
            break

        else:
            print("Pilihan tidak tersedia.")

    except ValueError:
        print("Masukkan angka 1-4 saja!")