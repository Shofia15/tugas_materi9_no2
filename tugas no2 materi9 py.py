kata_spam = {"promo", "diskon", "hadiah", "gratis", "cashback"}

email = input("Masukkan isi email: ").lower()

kata_email = set(email.split())

spam_terdeteksi = kata_spam.intersection(kata_email)

if spam_terdeteksi:
    print("Email kemungkinan SPAM!")
    print("Kata spam ditemukan:", spam_terdeteksi)
else:
    print("Email aman (bukan spam).")
