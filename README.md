
# StudyFlow 📚

**StudyFlow**, öğrencilerin derslerini, görevlerini ve çalışma süreçlerini tek bir masaüstü uygulaması üzerinden yönetmelerini sağlayan bir görev ve çalışma takip sistemidir.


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
- 🔍 **Görev Arama:** Görev adı, ders ve tarihe göre arama.
- 📅 **Teslim Tarihi Takibi:** Geciken, bugün teslim edilecek ve zamanında olan görevleri görüntüleme.
- 📈 **İstatistikler:** Görev tamamlama oranı ve derslere göre görev dağılımı.
- 📊 **Haftalık İlerleme:** Son 7 gündeki tamamlanan görevleri grafikle görüntüleme.
- 💾 **Veritabanı:** SQLite ile yerel veri saklama.

## 🛠️ Kullanılan Teknolojiler

- Python
- CustomTkinter
- SQLite

## 🚀 Kurulum

Projeyi bilgisayarına klonla:

```bash
git clone https://github.com/KULLANICI_ADIN/StudyFlow.git
```

Proje klasörüne gir:

```bash
cd StudyFlow
```

Sanal ortam oluştur:

```bash
python -m venv .venv
```

Sanal ortamı etkinleştir (Windows):

```powershell
.\.venv\Scripts\Activate.ps1
```

Gerekli kütüphaneleri yükle:

```bash
pip install -r requirements.txt
```

Uygulamayı başlat:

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
└── .gitignore
```

## 🎯 Projenin Amacı

StudyFlow, öğrencilerin akademik görevlerini daha düzenli takip edebilmeleri, teslim tarihlerini kaçırmamaları ve çalışma performanslarını analiz edebilmeleri amacıyla geliştirilmiştir.

## 👨‍💻 Geliştirici

**Yaşar Ünal**

Computer Engineering Student
