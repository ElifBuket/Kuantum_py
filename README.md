🚀 Kuantum Kaos Yönetimi – Python Versiyonu

Bu proje, "Omega Sektörü"ndeki Kuantum Veri Ambarı'nın simülasyonu için hazırlanmıştır.  
Amaç, depoya gelen maddeleri güvenli bir şekilde analiz etmek ve Kuantum Çöküşünü önlemektir.

🧩 Özellikler

- **OOP Tasarımı:** Abstract base class, encapsulation ve polymorphism kullanılmıştır.
- **Nesne Türleri:**
  1. **VeriPaketi:** Güvenli veri, analiz edildiğinde stabilite -5.
  2. **KaranlıkMadde:** Tehlikeli, analiz -15, acil soğutma +50.
  3. **AntiMadde:** Çok tehlikeli, analiz -25, uyarı mesajı verir, acil soğutma +50.
- **Custom Exception:** `KuantumCokusuException` ile stabilite 0 altına düşerse sistem çöker.
- **Oynanış Döngüsü:**
  - Yeni nesne ekleme
  - Tüm envanteri listeleme
  - Nesneyi analiz etme
  - Acil durum soğutması
  - Çıkış

---

💻 Kullanım

1. Projeyi bilgisayarınıza klonlayın veya indirin.  
2. Python 3 yüklü olduğundan emin olun.  
3. Terminal veya IDE üzerinden `main.py` dosyasını çalıştırın:  
4. Açılan menü üzerinden nesneleri ekleyip analiz edebilir, stabiliteyi takip edebilirsiniz.

📂 Proje Yapısı
KuantumKaos_Python/
├─ main.py
├─ kuantum_nesnesi.py
├─ veri_paketi.py
├─ karanlik_madde.py
├─ anti_madde.py
├─ i_kritik.py
├─ kuantum_cokusu_exception.py
└─ README.md

⚡ Oynanış Mantığı

Nesnelerin stabilitesi her analiz işleminde azalır.

Stabilite 0 altına düşerse: "SİSTEM ÇÖKTÜ! TAHLİYE BAŞLATILIYOR..." mesajı gösterilir.

Kritik nesneler için acil soğutma yapılabilir (+50 stabilite).
