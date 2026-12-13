# Bilgilerim

* **İsim:** Ahmet Metehan IŞIK
* **Öğrenci Numarası:** 26360859307

# Projem

Proje: Bilgisayar Mimarisi ve Bit Düzeyinde İşlemler (Bitwise & Masking)

## Kurulum

Python sürümü: Python 3.15.2

Ek bir kütüphane kullanılmamıştır.

Kodu kullanmak oldukça basit. Karşınızda bir menü var ve bu menüde seçenekler var:

- 1-Cihazların Durumunu Göster
- 2-Bir Cihazı Aktive Et
- 3-Bir Cihazı Deaktive Et
- 4-Bir Cihazın Durumunu Terse çevir
- 5-Uygulamayı Kapat

Bu menüde istediğiniz işlemi yapmak için seçeneklerin başındaki butonları girmeniz yeterlidir.
1 seçeneğini seçmeniz halinde güncel durumu göreceksiniz.
Eğer 2,3 veya 4. seçeneği seçerseniz sizden 0-7 arasında bir sayı isteyecek ve seçtiğiniz sayıya göre işlem yapacaktır.
5 seçeneğini seçerseniz uygulama kapanır.

## Programın Mantığı

En başta bir `enabled` değişkeni var ve değeri 1. Bu ileride kullanacağım `while` döngüsüne başlangıç vermek için kullanılıyor.

Öncelikle bir `byte`'ı değişkene atadım. Daha sonra 5 adet fonksiyon belirledim.

### Fonksiyon 1

İlki güncel durumu görme fonksiyonu. Önce `byte`'ı string halinde bastırıyor. Sonra `hardware` listesi ile kapalı olup açık olma durumlarına göre ekrana basıyor.
Her `hardware` bir bite atanmış vaziyette duruyor.

### Fonksiyon 2

İkinci fonksiyonum ise bir cihazı açma fonksiyonu. Bir bit seçmenizi istiyor ve seçilen bite göre maske oluşturup `OR` işlemi ile maskeyi `byte`'a uyguluyor.

### Fonksiyon 3

Üçüncü fonksiyonum ise bir cihazı kapatma fonksiyonu. Bir bit seçmenizi istiyor ve seçilen bite göre maske oluşturuyor ve ardından bu maskenin tersini alarak ihtiyacımız olan maskeyi oluşturuyor, ardından `AND` işlemi ile maskeyi `byte`'a uyguluyor.

### Fonksiyon 4

Dördüncü fonksiyonum ise bir cihazın durumunu tersine çevirme fonksiyonu. Bir bit seçmenizi istiyor ve seçilen bite göre maske oluşturup `XOR` işlemi ile maskeyi `byte`'a uyguluyor.

### Fonksiyon 5

Beşinci ve son fonksiyon ise menü fonksiyonu. Baştaki menüyü basıyor ve `input` bekliyor.

### While Döngüsü

En sonda bir `while` döngüsü var. Bu `while` döngüsünde `optWhile` adındaki bir değişken kullanılıyor. Bu değişken menü fonksiyonundaki değişkenin yerini alıyor ve seçilen işleme göre programı yönlendiriyor. 5. seçeneğin seçildiği senaryoda en baştaki `enabled` değişkeninin değeri 0 olarak değiştiriliyor ve `while` döngüsü sonlanıyor. Bu şekilde program da kapanıyor.
