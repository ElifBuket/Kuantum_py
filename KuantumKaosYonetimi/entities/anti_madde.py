from base.kuantum_nesnesi import KuantumNesnesi
from interfaces.IKritik import IKritik

class AntiMadde(KuantumNesnesi, IKritik):
    def __init__(self, id):
        super().__init__(id, 60, 10)

    def analiz_et(self):
        self.stabilite -= 25
        print("Evrenin dokusu titriyor...")
        self.check_collapse()

    def acil_durum_sogutmasi(self):
        self.stabilite += 50
        if self.stabilite > 100:
            self.stabilite = 100
        print(f"{self.id} soğutuldu. Yeni stabilite: {self.stabilite}")
