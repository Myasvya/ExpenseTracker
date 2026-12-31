import json

def baca_data():
    try:
        with open("data.json", "r") as file:
            data = json.load(file)
            return data["saldo"], data["riwayat"]

    except FileNotFoundError:
        return 0, []

saldo, riwayat = baca_data()

def simpan_data(saldo, riwayat):
    data = {
        "saldo": saldo,
        "riwayat": riwayat
    }

    with open("data.json", "w") as file:
        json.dump(data, file)


def tambah_pemasukan(saldo, riwayat, nominal):
    saldo += nominal
    riwayat.append(["Pemasukan", nominal])
    print("Pemasukan berhasil ditambahkan!")
    return saldo


def tambah_pengeluaran(saldo, riwayat, nominal):
    if nominal <= saldo:
        saldo -= nominal
        riwayat.append(["Pengeluaran", nominal])
        print("Pengeluaran berhasil dicatat!")
    else:
        print("Saldo tidak mencukupi!")

    return saldo

def input_nominal(pesan):
    while True:
        try:
            nominal = int(input(pesan))

            if nominal > 0:
                return nominal
            else:
                print("Nominal harus lebih dari 0!")

        except ValueError:
            print("Masukkan angka saja!")

def input_pilihan():
    while True:
        try:
            pilihan = int(input("Pilihan (1-5): "))

            if 1 <= pilihan <= 5:
                return pilihan
            else:
                print("Pilih angka dari 1 sampai 5!")

        except ValueError:
            print("Masukkan angka saja!")

def main():
    saldo, riwayat = baca_data()

    while True:
        print("\n================================")
        print("        EXPENSE TRACKER")
        print("================================")
        print("1. Tambah pemasukan")
        print("2. Tambah pengeluaran")
        print("3. Lihat saldo")
        print("4. Lihat riwayat")
        print("5. Keluar")
        print("================================")

        pilihan = input_pilihan()

        if pilihan == 1:
            nominal = input_nominal("Masukkan pemasukan: Rp ")
            saldo = tambah_pemasukan(saldo, riwayat, nominal)

        elif pilihan == 2:
            nominal = input_nominal("Masukkan pengeluaran: Rp ")
            saldo = tambah_pengeluaran(saldo, riwayat, nominal)

        elif pilihan == 3:
            print("Saldo Kamu Rp",saldo)

        elif pilihan == 4:
            print("\n===Riwayat Transaksi===")

            if len(riwayat) == 0:
                print("Belum ada Transaksi")

            else:
                for transaksi in riwayat:
                    print(transaksi[0],"- Rp",transaksi[1])

        elif pilihan == 5:
            print("Terimaksih Telah Menggunakan Layanan Expenae Trecer")
            break

        else:
            print("Pilihan Tidak tersedia")

        simpan_data(saldo, riwayat)

if __name__ == "__main__":
        main()