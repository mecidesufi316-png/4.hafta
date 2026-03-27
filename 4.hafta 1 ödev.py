import random      # biligisayar rastgele sayı seçmesini sağlar

secret = random.randint(1,100)    #1-100 arasında bir sayı tutar     
attempts = 0             # kaç tahmin yaptığını sayar

while True:                  # kullanıcı doğru tahmin edene kadar devam eder
    raw = input("Tahmin (1-100):")            #tahmin

    try:
        guess = int(raw)        #sayıya çevirme
        attempts += 1

        if guess < secret:             #küçükse
            print("Daha büyük")
        elif guess > secret:           #büyükse
            print("Daha küçük")
        else:                           #doğruysa
            print("Bildin! Deneme:", attempts)
            break

    except:                   #hatalı giriş kontrolu
         print("Lütfen sayı gir!")
