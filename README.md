# Günlük Uygulaması:

Kullanıcı günlük yazabilir ve eski kayıtlarını görebilir.

# özellikler:

* Yeni günlük yazma
* Yazılan günlükleri tarihe göre kaydetme
* Eski kayıtları listeleme

## gereklli kütüphaneler ve paketler:

* Python 3

Ekstra bir kütüphane gerekmez!!!

# kullanım:

Programı çalıştırmak için:

python main.py

Program açıldığında bir menü gelir:

1. Write new entry → Yeni günlük yaz
2. View all entries → Tüm kayıtları göster
3. Exit → Programdan çık

# nasıl çalışır:

Yeni kayıt yazarken girilen metin otomatik olarak bugünün tarihi ile birlikte kaydedilir, tüm kayıtlar `diary.json` dosyasında saklanır, "View all entries" seçeneği ile tüm kayıtlar listelenir


# proje Yapısı

* `main.py` → Kullanıcı ile etkileşimi ve menüyü yönetir
* `diary.py` → Günlük ekleme ve listeleme işlemlerini yapar
* `storage.py` → Verileri JSON dosyasına kaydeder ve okur


# önemli notlar!!!

* Eğer `diary.json` dosyası yoksa program otomatik oluşturur
* Dosya bozulursa program hata verebilir
* Kayıtlar silinmez, sadece eklenir
