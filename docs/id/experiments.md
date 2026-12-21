# Percobaan

```bash
python3 scripts/check.py --museum ../islam-museum     # structure, circles, verses; writes layers.md and the figures
python3 scripts/check_text.py --museum ../islam-museum --hadith <folder of hadith data>   # every citation in the chapters
python3 scripts/analyse.py                            # what every reading needs; how much rests on single arrows
./.venv/bin/python scripts/logic.py                   # do key steps follow from their premises? (Z3 solver)
```

## Struktur (81 langkah, 443 argumen, enam pembacaan)

- **Tidak ada lingkaran** dalam pembacaan mana pun, dan setiap langkah dapat dicapai dalam setiap pembacaan.
- **Dibutuhkan untuk engsel dalam setiap pembacaan:** pengindraan, dunia tertata yang bisa saja berbeda, Pencipta dengan
  pengetahuan dan kuasa untuk membuatnya, yang berkehendak dan dapat berbicara kepada manusia, bahwa ia membacakan teks itu dan mengajukan klaim,
  bahwa teks itu dapat dipahami, dan bahwa tidak ada pelaku gaib lain yang menghasilkannya.
- **Kedua batang itu saling bebas.** Menolak Sang Pencipta tidak menyentuh fakta bahwa ia membacakan teks itu dan mengajukan klaim,
  dan sebaliknya. Menolak yang pertama meruntuhkan 51 dari 80 langkah lainnya, yang kedua 37; 32 membutuhkan keduanya.
- **Kepekaan.** Setiap langkah yang dibutuhkan dicabut dari setiap jalur secara bergiliran (181 sampai 198 percobaan dalam tiap pembacaan). Sang Pencipta
  tetap menopang sedikitnya 43 langkah dalam empat dari enam pembacaan. Dalam pembacaan Asy'ariyah dan untuk pembaca masa kini, satu pencabutan dapat menurunkan
  bobotnya menjadi 10 atau 13, karena dalil-dalil lain lalu menggantikannya. Angka untuk teks dan engsel lebih rapuh: satu
  anak panah yang dicabut di tempat yang sempit, dari *ia diutus* ke *apa yang disampaikannya benar*, membuatnya hampir tak bernilai. Itulah arti sebuah engsel.

## Logika

Tujuh penarikan kesimpulan kunci ditulis sebagai proposisi dan diuji. Semuanya sahih, dan dalam masing-masing setiap premis dibutuhkan. Itu
tidak mengatakan apa-apa tentang apakah premis-premisnya benar. Itu menunjukkan premis mana yang harus disangkal oleh seorang penentang.

| Penarikan kesimpulan | Premis yang paling tertekan |
|---|---|
| Seorang Pencipta (52:35) | tidak ada yang muncul dari ketiadaan |
| Satu Pencipta (21:22) | dua tuhan akan berselisih |
| Perhitungan, dari keadilan (45:21) | Pencipta yang adil yang membiarkan perkara tak terselesaikan pasti menyelesaikannya kelak |
| Perhitungan, dari tujuan (23:115) | tanpa kembali, penciptaan tidak bertujuan |
| Engsel, melalui tanda (2:23, 17:88) | itu bukan milik pelaku gaib lain mana pun |
| Dari diutus ke benar (4:87) | ia menyampaikan pesan itu sebagaimana menerimanya |
| Tidak menipu | menipu adalah kekurangan, dan Dia yang tidak kekurangan apa pun tidak memilikinya |
