import random
import uuid
from entities.veri_paketi import VeriPaketi
from entities.karanlik_madde import KaranlikMadde
from entities.anti_madde import AntiMadde
from interfaces.IKritik import IKritik
from exceptions.kuantum_cokusu_exception import KuantumCokusuException

envanter = []

while True:
    try:
        print("\nKUANTUM AMBARI KONTROL PANELİ")
        print("1. Yeni Nesne Ekle")
        print("2. Envanteri Listele")
        print("3. Nesneyi Analiz Et")
        print("4. Acil Durum Soğutması")
        print("5. Çıkış")
        secim = input("Seçiminiz: ")

        if secim == "1":
            id = str(uuid.uuid4())[:8]
            r = random.randint(0,2)
            if r == 0:
                nesne = VeriPaketi(id)
            elif r == 1:
                nesne = KaranlikMadde(id)
            else:
                nesne = AntiMadde(id)
            envanter.append(nesne)
            print(f"{id} eklendi.")

        elif secim == "2":
            if not envanter:
                print("Envanter boş.")
            for n in envanter:
                print(n.durum_bilgisi())

        elif secim == "3":
            aID = input("Analiz ID: ")
            nesne = next((n for n in envanter if n.id == aID), None)
            if nesne:
                nesne.analiz_et()
            else:
                print("ID bulunamadı.")

        elif secim == "4":
            sID = input("Soğut ID: ")
            nesne = next((n for n in envanter if n.id == sID), None)
            if nesne:
                if isinstance(nesne, IKritik):
                    nesne.acil_durum_sogutmasi()
                else:
                    print("Bu nesne soğutulamaz!")
            else:
                print("ID bulunamadı.")

        elif secim == "5":
            break
        else:
            print("Geçersiz seçim.")

    except KuantumCokusuException as e:
        print("\nSİSTEM ÇÖKTÜ! TAHLİYE BAŞLATILIYOR...")
        print(e)
        break
