sayilar =[]

while True:       #Sonsuz döngü ile kullanıcıdan sayı alma:
    sayi = int(input("Sayi gir (-1 bitir):"))      #Kullanıcı -1 girerse döngü break ile sonlanıyor.
    if sayi == -1:
        break
    sayilar.append(sayi)

    if sayilar:
        print("Count:", len(sayilar))       #adet
        print("Sum:", sum(sayilar))        #toplam
        print("Min:", min(sayilar))       #min
        print("Max:", max(sayilar))       #max
        print("ortalama:",sum(sayilar)/len(sayilar))      # ortalama=toplam / adet
    else:
        print("Sayi girilmedi")

#sayilar boşsa → else kısmı çalışıyor → “Sayi girilmedi” yazıyor
#sayilar dolmuşsa → if sayilar kısmı çalışıyor → len, sum, min, max 

