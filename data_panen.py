data_panen = {
    'lokasi1': {
        'nama_lokasi': 'Kebun A',
        'hasil_panen': {
            'padi': 1200,
            'jagung': 800,
            'kedelai': 500
        }
    },
    'lokasi2': {
        'nama_lokasi': 'Kebun B',
        'hasil_panen': {
            'padi': 1500,
            'jagung': 900,
            'kedelai': 450
        }
    },
    'lokasi3': {
        'nama_lokasi': 'Kebun C',
        'hasil_panen': {
            'padi': 1100,
            'jagung': 750,
            'kedelai': 600
        }
    },
    'lokasi4': {
        'nama_lokasi': 'Kebun D',
        'hasil_panen': {
            'padi': 1300,
            'jagung': 850,
            'kedelai': 550
        }
    },
    'lokasi5': {
        'nama_lokasi': 'Kebun E',
        'hasil_panen': {
            'padi': 1400,
            'jagung': 950,
            'kedelai': 480
        }
    }
}


for lokasi, info in data_panen.items():
    print(f"Lokasi: {lokasi}")
    print(f"Nama Lokasi: {info['nama_lokasi']}")
    print("Hasil Panen:")
    for jenis, jumlah in info['hasil_panen'].items():
        print(f"  {jenis}: {jumlah}")
    print("-" * 30)

jagung_lokasi2 = data_panen['lokasi2']['hasil_panen']['jagung']
print("Jumlah hasil panen jagung dari lokasi2:", jagung_lokasi2)

nama_lokasi3 = data_panen['lokasi3']['nama_lokasi']
print("Nama lokasi dari lokasi3:", nama_lokasi3)

hasil_padi = {}
hasil_kedelai = {}

for lokasi, info in data_panen.items():
    hasil_padi[lokasi] = info['hasil_panen']['padi']
    hasil_kedelai[lokasi] = info['hasil_panen']['kedelai']

print("Hasil Padi:", hasil_padi)
print("Hasil Kedelai:", hasil_kedelai)

for lokasi, info in data_panen.items():
    padi = info['hasil_panen']['padi']
    jagung = info['hasil_panen']['jagung']
    nama = info['nama_lokasi']

    if padi > 1300 or jagung > 800:
        print(f"{nama} memerlukan perhatian khusus")
    else:
        print(f"{nama} dalam kondisi baik")

print('BARU!!!')
print('UPDATE LAGI GUYS!')
