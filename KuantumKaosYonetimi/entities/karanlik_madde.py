from base.kuantum_nesnesi import KuantumNesnesi
from interfaces.IKritik import IKritik

class KaranlikMadde(KuantumNesnesi, IKritik):
    def __init__(self, id):
        super().__init__(id, 80, 7)

    def analiz_et(self):
        self.stabilite -= 15
        print("Karanlık madde analiz edildi.")
        self.check_collapse()

    def acil_durum_sogutmasi(self):
        self.stabilite += 50
        if self.stabilite > 100:
            self.stabilite = 100
        print(f"{self.id} soğutuldu. Yeni stabilite: {self.stabilite}")
