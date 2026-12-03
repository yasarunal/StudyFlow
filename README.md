# StudyFlow 📚

**StudyFlow**, öğrencilerin derslerini, görevlerini ve çalışma süreçlerini tek bir masaüstü uygulaması üzerinden yönetmelerini sağlayan bir görev ve çalışma takip sistemidir.

Kullanıcıların akademik görevlerini düzenlemelerine, öncelik belirlemelerine, teslim tarihlerini takip etmelerine ve çalışma performanslarını analiz etmelerine yardımcı olmak amacıyla geliştirilmiştir.

## 🖥️ Uygulamadan Görüntüler

### Ana Sayfa – Dashboard
![StudyFlow Dashboard](screenshots/dashboard.webp.png)

### Derslerim – Course Management
![StudyFlow Courses](screenshots/courses.webp.png)

### Görevlerim – Task Management
![StudyFlow Tasks](screenshots/tasks.webp.png)

### İstatistikler – Statistics
![StudyFlow Statistics](screenshots/statistics.webp.png)

## ✨ Özellikler

- 📊 **Kontrol Paneli:** Toplam ders, görev, tamamlanan ve bekleyen görev istatistikleri.
- 📚 **Ders Yönetimi:** Ders ekleme, listeleme ve silme.
- 📝 **Görev Yönetimi:** Görev oluşturma, düzenleme, silme ve tamamlama.
- 🎯 **Öncelik Sistemi:** Yüksek, orta ve düşük öncelikli görevler.
- 🔍 **Görev Arama ve Filtreleme:** Görevleri farklı kriterlere göre görüntüleme.
- 📅 **Teslim Tarihi Takibi:** Geciken, bugün teslim edilecek ve yaklaşan görevleri takip etme.
- 📈 **İstatistikler:** Görev tamamlama oranı ve derslere göre görev dağılımı.
- 📊 **Haftalık İlerleme:** Son 7 gündeki tamamlanan görevleri grafikle görüntüleme.
- 💾 **Kalıcı Veri Saklama:** SQLite veritabanı ile kullanıcı verilerini yerel olarak saklama.

## 🛠️ Kullanılan Teknolojiler

| Teknoloji | Kullanım Alanı |
|---|---|
| Python | Uygulama geliştirme |
| CustomTkinter | Grafiksel kullanıcı arayüzü |
| SQLite | Veritabanı yönetimi |
| PyInstaller | Windows çalıştırılabilir dosyası oluşturma |
| Inno Setup | Windows kurulum paketi oluşturma |
| Git & GitHub | Sürüm kontrolü ve proje yönetimi |

## 🚀 Kurulum

### Windows Kullanıcıları

Python veya herhangi bir geliştirme ortamı kurmadan uygulamayı kullanabilirsiniz.

1. [StudyFlow v1.0.0 Releases](https://github.com/yasarunal/StudyFlow/releases/tag/v1.0.0) sayfasına gidin.
2. `StudyFlow_Setup.exe` dosyasını indirin.
3. Kurulum dosyasını çalıştırın.
4. Kurulum adımlarını takip ederek uygulamayı yükleyin.
5. Masaüstündeki StudyFlow kısayolundan uygulamayı başlatın.

### Kaynak Koddan Çalıştırmak İsteyenler

Depoyu klonlayın:

```bash
git clone https://github.com/yasarunal/StudyFlow.git
```

Proje klasörüne girin:

```bash
cd StudyFlow
```

Sanal ortam oluşturun:

```bash
python -m venv .venv
```

Sanal ortamı etkinleştirin (Windows):

```powershell
.venv\Scripts\Activate.ps1
```

Gerekli kütüphaneleri yükleyin:

```bash
pip install -r requirements.txt
```

Uygulamayı başlatın:

```bash
python main.py
```

## 📁 Proje Yapısı

```text
StudyFlow/
│
├── main.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── screenshots/
    ├── dashboard.webp.png
    ├── courses.webp.png
    ├── tasks.webp.png
    └── statistics.webp.png
```

## 💾 Veri Saklama

StudyFlow, SQLite kullanarak kullanıcı verilerini yerel olarak saklar.

Windows kurulumunda veritabanı, kullanıcının AppData klasöründeki StudyFlow dizininde tutulur. Böylece uygulama yeniden başlatıldığında ders ve görev bilgileri korunur.

## 🎯 Projenin Amacı

StudyFlow, öğrencilerin akademik görevlerini daha düzenli takip edebilmeleri, teslim tarihlerini kaçırmamaları ve çalışma performanslarını analiz edebilmeleri amacıyla geliştirilmiştir.

Bu proje kapsamında Python ile masaüstü uygulaması geliştirme, veritabanı yönetimi, grafiksel kullanıcı arayüzü tasarımı ve uygulamanın Windows için dağıtıma hazırlanması konularında pratik deneyim kazanılmıştır.

## 👨‍💻 Geliştirici

**Yaşar Ünal**

Computer Engineering Student

GitHub: [@yasarunal](https://github.com/yasarunal)

---

**Version:** 1.0.0