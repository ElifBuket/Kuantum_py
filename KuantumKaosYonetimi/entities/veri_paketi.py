from base.kuantum_nesnesi import KuantumNesnesi

class VeriPaketi(KuantumNesnesi):
    def __init__(self, id):
        super().__init__(id, 100, 1)

    def analiz_et(self):
        self.stabilite -= 5
        print("Veri içeriği okundu.")
        self.check_collapse()
