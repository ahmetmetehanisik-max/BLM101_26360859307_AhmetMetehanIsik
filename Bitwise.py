#-While Fonksiyonu Başlangıç Şartı-#

enabled = 1

#-8-Bitlik Veri-#

myByte = 0b00000000 #0b ifadesi bu 00000000 sayısının binary olduğunu ifade ediyor.

#-Cihaz Listesi-#

hardware = ("Güç(0)", "Wifi(1)", "Bluetooth(2)", "Kamera(3)", "Ekran(4)", "Ses(5)", "Flaş(6)", "Konum(7)")

#-Cihazların Çalışma Durumunu Gösteren Fonskiyon-#

def condition(hardware, byte):
    print(f"Bit Verisi: {byte:08b}\n") #08b işlemi ile byte'ı string olarak gösteriyorum.
    for i in range(len(hardware)):
        if byte & (1 << i): #"1 << i" bizim için i. biti 1 yapan bir maske üretiyor. Byte'ı bununla kontrol ediyorum.
            print(f"{hardware[i]:<12} | [AKTİF]")
        else:
            print(f"{hardware[i]:<12} | [KAPALI]")
    print("")

#-Seçilen Cihazı Aktifleştiren Fonksiyon-#

def switchOn(byte):
    option = int(input("Aktifleştirmek için bir cihaz seçin (0-7): "))
    if 0 <= option <= 7:
        mask = 1 << option #Burada aktifleştirmek istediğimiz bit 1, diğer bitleri 0 olan bir maske yapıyoruz.
        byte |= mask #Burada ise byte'ımızı bu maske ile or işlemine sokarak istediğimiz cihazı aktifleştiriyoruz.
        print("Cihaz Aktif")
    else:
        print("Tanımlanmış bir cihaz seçmek için 0-7 arasında bir sayı giriniz.")
    return byte

#-Seçilen Cihazı Deaktifleştiren Fonksiyon-#

def switchOff(byte):
    option = int(input("Kapatmak için bir cihaz seçin (0-7): "))
    if 0 <= option <= 7:
        mask = ~(1 << option) #Burada aktifleştirmek istediğimiz bit 1, diğer bitleri 0 olan bir maske yapıyor ve sonrasında bu maskeyi not işlemine sokarak tam tersi maskeyi üretiyoruz.
        #Bu tam tersi maske, istediğimiz biti 0 yapmamızı sağlayacak.
        byte &= mask #Burda da maskeyi byte'ımıza AND işlemi ile uyguluyoruz.
        print("Cihaz Kapalı")
    else:
        print("Tanımlanmış bir cihaz seçmek için 0-7 arasında bir sayı giriniz.")
    return byte

#-Seçilen Cihazın Çalışma Durumunu Tersine Çeviren Fonksiyon-#

def switchReverse(byte):
    option = int(input("Açık/Kapalı durumunu tersine çevirmek için bir cihaz seçin (0-7): "))
    if 0 <= option <= 7:
        mask = 1 << option #Burada değerini değiştirmek istediğimiz bit 1, diğerleri 0 olan bir maske yapıyoruz.
        byte ^= mask #Burada ise byte'ımızı bu maske ile XOR işlemine sokarak istediğimiz biti terse çeviriyoruz.
        print("Cihazın Çalışma Durumu Değiştirildi")
    else:
        print("Tanımlanmış bir cihaz seçmek için 0-7 arasında bir sayı giriniz.")
    return byte

#-Menü Çağırma Ve Değer Döndürme Fonksiyonu-#

def menu():
    return input("Kontrol Merkezine Hoşgeldiniz. Bir Opsiyon seçiniz.\n\n1-Cihazların Durumunu Göster\n2-Bir Cihazı Aktive Et\n3-Bir Cihazı Deakive Et\n4-Bir Cihazın Durumunu Terse çevir\n5-Uygulamayı Kapat\n").strip()

#-While Döngüsü-#

while enabled == 1:
    optWhile = menu()
    if optWhile == "1":
        condition(hardware, myByte)
    if optWhile == "2":
        myByte = switchOn(myByte)
        condition(hardware, myByte)
    elif optWhile == "3":
        myByte = switchOff(myByte)
        condition(hardware, myByte)
    elif optWhile == "4":
        myByte = switchReverse(myByte)
        condition(hardware, myByte)
    elif optWhile == "5":
        enabled = 0
        print("Uygulama kapatıldı.")
    else:
        print("*!!!!!Menüde bir seçenek seçmek için 1-5 arasında bir sayı giriniz.!!!!!*\n")

#-Son-#