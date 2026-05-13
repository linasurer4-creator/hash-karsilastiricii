import re

def is_valid_hash(hash_value):
    if re.fullmatch(r"[a-fA-F0-9]{32}", hash_value):
        return "MD5"
    elif re.fullmatch(r"[a-fA-F0-9]{40}", hash_value):
        return "SHA1"
    elif re.fullmatch(r"[a-fA-F0-9]{64}", hash_value):
        return "SHA256"
    else:
        return None

print("Hash Karşılaştırıcı Programına Hoş Geldiniz")

sayac = 0

while True:
    sayac += 1
    print(f"\n{sayac}. deneme")

    hash1 = input("1. hash değerini girin: ").strip().lower()
    hash2 = input("2. hash değerini girin: ").strip().lower()

    type1 = is_valid_hash(hash1)
    type2 = is_valid_hash(hash2)

    if not type1 or not type2:
        print("Hata: Geçersiz hash formatı girdiniz.")
    elif type1 != type2:
        print("Hata: Hash türleri farklı olduğu için karşılaştırılamaz.")
    elif hash1 == hash2:
        print(f"Sonuç: Girilen iki {type1} hash değeri aynıdır.")
    else:
        print(f"Sonuç: Girilen iki {type1} hash değeri farklıdır.")

    tekrar = input("Tekrar denemek ister misiniz? (e/h): ").lower()
    if tekrar != "e":
        print("Programdan çıkılıyor.")
        break