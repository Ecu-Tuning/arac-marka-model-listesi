# Katkıda Bulunma Rehberi / Contributing Guide

Bu repoya yeni marka/model eklemek için:

1. `data/` klasöründeki ilgili JSON dosyasını düzenleyin
2. Şu alanları doldurun:
   - `marka` — Araç markası
   - `model` — Model adı
   - `motor` — Motor kodu/ismi
   - `ecu`   — ECU markası ve modeli
   - `yil`   — Üretim yılı aralığı (örn: 2019-2023)
   - `max_stage` — Desteklenen maksimum stage (1, 2 veya 3)
3. README.md tablosunu da güncelleyin
4. Pull request açın

## Kurallar
- Doğrulanmamış veri eklemeyin
- Her model için ECU bilgisi zorunludur
- Stage bilgisi kesin değilse 1 olarak girin

## İletişim
tunning.dev.tc@gmail.com
