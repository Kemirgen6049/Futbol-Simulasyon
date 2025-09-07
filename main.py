import time
import random


# Kodlar EmirDEV ve muhabbetkusudev tarafından yazılmıştır.
# Takım listesi developer kardesim. Eğer canın isterse ve favori takımın felan yoksa, değiştir burdakileri. 
# Ama unutma, takım sayısı çift olmalı. 
# Yani 8-16-32-64-128-256-512-1024 gibi.
takimlar_gucu = {
    "Galatasaray": 95,
    "Fenerbahçe": 92,
    "Beşiktaş": 90,
    "Trabzonspor": 88,
    "Başakşehir": 85,
    "Sivasspor": 80,
    "Adana Demirspor": 83,
    "Antalyaspor": 78,
    "Alanyaspor": 77,
    "Konyaspor": 79,
    "Göztepe": 76,
    "Kayserispor": 74,
    "Çaykur Rizespor": 72,
    "Gaziantep FK": 73,
    "Hatayspor": 75,
    "Kasımpaşa": 71,
    "Yeni Malatyaspor": 70,
    "Fatih Karagümrük": 69,
    "Akhisarspor": 65,
    "Denizlispor": 66,
    "Eskişehirspor": 64,
    "Gençlerbirliği": 68,
    "Ankaragücü": 67,
    "Bursaspor": 74,
    "Samsunspor": 70,
    "Altay": 69,
    "Boluspor": 60,
    "Manisaspor": 58,
    "Orduspor": 55,
    "Sakaryaspor": 63,
    "Elazığspor": 57,
    "Diyarbakırspor": 56,
    "Kardemir Karabükspor": 54,
}

def takim_eslestir(takimlar):
    random.shuffle(takimlar)
    eslesmeler = []
    for i in range(0, len(takimlar), 2):
        if i + 1 < len(takimlar):
            eslesmeler.append((takimlar[i], takimlar[i + 1]))
    return eslesmeler

def mac_skoru(guc1, guc2):
    gol1 = random.randint(0, int(guc1 / 10)) 
    gol2 = random.randint(0, int(guc2 / 10))
    return gol1, gol2

def mac_sonucu(takim1, takim2):
    guc1 = takimlar_gucu[takim1]
    guc2 = takimlar_gucu[takim2]
    skor1, skor2 = mac_skoru(guc1, guc2)
    
    if skor1 == skor2:
        
        skor1 += random.randint(0, 2)
        skor2 += random.randint(0, 2)
    
    if skor1 > skor2:
        return f"{takim1} {skor1} - {skor2} {takim2} | Kazanan: {takim1}"
    else:
        return f"{takim1} {skor1} - {skor2} {takim2} | Kazanan: {takim2}"

def turnuva(takimlar):
    round_num = 1
    while len(takimlar) > 1:
        print(f"\n--- {round_num}. Tur ---")
        eslesmeler = takim_eslestir(takimlar)
        takimlar = []
        for takim1, takim2 in eslesmeler:
            sonuc = mac_sonucu(takim1, takim2)
            print(sonuc)
            time.sleep(1.5)
            kazanan = sonuc.split("| Kazanan: ")[1]
            takimlar.append(kazanan)
        round_num += 1
    print(f"\n Turnuva Şampiyonu: {takimlar[0]} ")

if __name__ == "__main__":
    print(" Turnuva Başlıyor! ")
    turnuva(list(takimlar_gucu.keys()))
    print(" Turnuva Bitti! ")