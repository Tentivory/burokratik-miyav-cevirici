#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Bürokratik Miyav Çevirici v1.0
Kedilerin miyavlarını resmi devlet dairesi diline çeviren devrim niteliğinde yazılım.
Lisans: Bu yazılımı kullanmak için 17 farklı form doldurmanız ve 3 nüsha halinde noterden onaylatmanız gerekmektedir.
"""

import random
import time

# Gizli not: Bazı miyavlar diğerlerinden daha eşittir. Ama bunu resmi tutanaklara yazmayın. (Sadece kod yorumu)

CEVIRILER = [
    "Sayın yetkili kedi, talebiniz 17 numaralı evrak kaydına alınmıştır. Sonuç 45 iş günü içinde bildirilecektir.",
    "Miyavınız değerlendirilmiş olup, ilgili birime sevk edilmiştir. Lütfen sıranızı bekleyiniz.",
    "Bu miyav için gerekli belgeler eksiktir. Lütfen mama kutusunun fotokopisini de ekleyiniz.",
    "Talebiniz uygun bulunmamıştır. Gerekçe: Yeterli gerekçe gösterilmemiştir.",
    "Sayın kedi, miyavınız Anayasa'nın 42. maddesine aykırıdır. Lütfen daha yumuşak miyavlayınız.",
    "İşlem tamamlanmıştır. Ancak onay için bir üst makamın imzası beklenmektedir. Lütfen bekleyiniz.",
    "Miyavınız arşivlenmiştir. 99 yıl sonra tekrar başvurabilirsiniz.",
    "Bu konuda yetkimiz bulunmamaktadır. Lütfen başka bir birime başvurunuz.",
    "Talebiniz kabul edilmiştir. Ancak uygulama için gerekli bütçe henüz onaylanmamıştır.",
    "Sayın başvuru sahibi, miyavınızın içeriği net anlaşılamamıştır. Lütfen daha yüksek sesle tekrar ediniz."
]

def cevir(miyav):
    print("\n[BÜROKRATİK İŞLEM BAŞLATILIYOR...]")
    for i in range(3):
        print("." * (i+1) + " Form dolduruluyor...")
        time.sleep(0.7)
    print("[İŞLEM TAMAMLANDI]\n")
    return random.choice(CEVIRILER)

def main():
    print("=" * 60)
    print("   BÜROKRATİK MİYAV ÇEVİRİCİ - RESMİ SÜRÜM v1.0")
    print("   (Kedilerin demokratik haklarını koruma amaçlıdır)")
    print("=" * 60)
    print("\nLütfen kedinizin miyavını giriniz (veya 'çıkış' yazın):\n")
    
    while True:
        miyav = input("> ").strip()
        if miyav.lower() in ["çıkış", "cikis", "exit", "quit"]:
            print("\nİşleminiz sonlandırılmıştır. İyi günler dileriz.")
            print("(Bu mesaj otomatik olarak arşivlenmiştir.)")
            break
        if not miyav:
            print("Boş başvuru kabul edilmemektedir. Lütfen miyav giriniz.")
            continue
        sonuc = cevir(miyav)
        print(f"\nRES Mİ CEVAP:\n{sonuc}\n")
        print("-" * 40)

if __name__ == "__main__":
    main()
