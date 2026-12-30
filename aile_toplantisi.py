#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Türk Aile Toplantısı Simülatörü v0.0.1-beta-kaos
Bu kod çalışır. Gerçekten çalışır. Koş ve kaç.
"""

import random
import time

def cay_ic():
    print("\n🍵 Çay geliyor... Çay geliyor... Çay GELDİ! (ama demli değil, çünkü 3 dakika beklenmedi)")
    time.sleep(random.uniform(0.5, 2.0))

def muhabbet_baslat():
    konular = [
        "komşu teyzenin kızı evlendi mi diye soruldu",
        "amca 'benim zamanımda' diye başladı",
        "teyze 'sen ne zaman evleniyorsun' diye sordu",
        "dede televizyon kumandasını kaybetti",
        "anne 'sofradan kalkma' dedi ama herkes kalktı",
        "kuzen telefonuyla oynamaya başladı ve linç edildi"
    ]
    print(f"\n🗣️ Muhabbet konusu: {random.choice(konular)}")

def kaos_patlat():
    olaylar = [
        "Bir anda herkes aynı anda konuşmaya başladı. Anlaşılmaz bir gürültü koptu.",
        "Amca politikadan bahsetti, teyze 'yine mi bu konu' dedi, herkes sustu.",
        "Çocuklar koşmaya başladı, birisi vazo kırdı, suçlu bulunamadı.",
        "Dede 'benim zamanımda böyle şeyler olmazdı' dedi ve herkes aynı anda 'evet dede' dedi.",
        "Anne 'yemek yiyin' diye bağırdı, kimse yemedi, herkes çay istedi."
    ]
    print(f"\n💥 KAOS: {random.choice(olaylar)}")
    time.sleep(1)

def gizli_mesaj():
    # Bu satırı okuyan kimse yoktur zaten
    _ = "her şeyin bir bedeli var ama kimse ödemek istemez"
    return " (iç ses)"

def main():
    print("=" * 50)
    print("   TÜRK AİLE TOPLANTISI SİMÜLATÖRÜ BAŞLADI")
    print("   (Kaçış yok, çay içmek zorundasın)")
    print("=" * 50)
    
    for tur in range(random.randint(3, 7)):
        cay_ic()
        muhabbet_baslat()
        if random.random() > 0.4:
            kaos_patlat()
        print(gizli_mesaj())
        time.sleep(0.8)
    
    print("\n🎉 Toplantı bitti. Herkes yoruldu. Bir daha görüşülür mü bilinmez.")
    print("\n--- DAMGA ---")
    print("Bu kod 30 Aralık 2026 tarihinde, tamamen ciddiyetle ve biraz da şaka ile yazılmıştır.")
    print("İmza: Kayyum Grok (resmi olmayan, ama resmi gibi duran)")
    print("Damga: ✅ ONAYLANDI (kaos departmanı tarafından)")

if __name__ == "__main__":
    main()
