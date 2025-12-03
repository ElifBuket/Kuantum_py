from abc import ABC, abstractmethod
from exceptions.kuantum_cokusu_exception import KuantumCokusuException

class KuantumNesnesi(ABC):
    def __init__(self, id:str, stabilite:float, tehlike:int):
        self.id = id
        self.stabilite = max(0, min(100, stabilite))
        self.tehlike_seviyesi = tehlike

    @abstractmethod
    def analiz_et(self):
        pass

    def durum_bilgisi(self):
        return f"{self.id} - Stabilite: {self.stabilite}% - Tehlike: {self.tehlike_seviyesi}"

    def check_collapse(self):
        if self.stabilite <= 0:
            raise KuantumCokusuException(self.id)
