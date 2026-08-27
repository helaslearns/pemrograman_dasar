import datetime


def main():
    nama = str(input("Masukkan nama Anda: "))
    umur = int(input("Masukkan umur Anda: "))

    if umur < 18:
        print(f"Halo {nama}, Anda masih di bawah umur.")
        print(f'Anda lahir pada tahun {datetime.datetime.now().year - umur}')
    else:
        print(f"Halo {nama}, Anda sudah dewasa.")
        print(f'Anda lahir pada tahun {datetime.datetime.now().year - umur}')

if __name__ == "__main__":
    main()