# Metode

## Bagaimana karya ini dibuat

1. **Al-Qur'an dibaca seluruhnya untuk mencari argumennya.** Enam pembaca menelusuri seluruh 6.236 ayat dalam terjemahan Pickthall dan
   mencatat setiap tempat ketika teks memberikan alasan bagi sebuah klaim: 333 argumen, masing-masing dengan premisnya, yang dinyatakan maupun yang diandaikan.
   Empat puluh empat lagi ditambahkan kemudian: untuk langkah-langkah yang dukungannya terlalu sedikit, dan dari dua buku berbahasa Arab tentang argumen Al-Qur'an. Bersama 66
   dari hadis, jumlahnya 443.
2. **Hadis.** Catatan petikan museum dan Arbain an-Nawawi memberikan lapisan pertama. Enam kitab hadis dan Muwatta (35.982
   riwayat bersama teksnya) kemudian dicari dengan program, dan para penulis membaca bab-bab yang berkaitan dengan langkah mereka.
3. **Langkah dan jalur.** Argumen-argumen dengan kesimpulan yang sama dijadikan satu langkah. Setiap langkah diberi jalurnya: apa yang
   tercantum dalam satu jalur dibutuhkan bersama-sama, dan satu jalur saja sudah cukup.
4. **Pengujian.** Gambar pertama diuji terhadap tafsir berbahasa Arab, kitab-kitab akidah, penandaan kedua secara buta, dan
   percobaan mandiri oleh model AI lain ([independent-check.md](independent-check.md)). Gambar itu digambar ulang beberapa kali.
   Sebagian besar anak panah asli berubah.
5. **Kitab-kitab mazhab sendiri** dibaca pada titik-titik tempat rantai itu bercabang: laporannya ada di `data/checks/`.
6. **Bab-bab** ditulis dari sumber-sumber, dan sekali lagi mengoreksi gambar itu bila bukti menuntutnya.
7. **Telaah.** Teks yang sudah jadi diserang dari segi logikanya, kutipan-kutipannya diaudit terhadap sumber, dan
   teks itu dibaca sebagaimana akan dibaca seorang ulama tradisional, seorang ulama Syiah, dan seorang sejarawan skeptis.

Kitab suci tidak pernah diketik atau dihasilkan. Ayat dirujuk menurut nomor, diperiksa terhadap teks beku di repositori islam.museum,
dan diparafrasekan.

## Apa yang diperiksa, dan apa yang tidak

| Diperiksa | Tidak diperiksa |
|---|---|
| Setiap nomor ayat dan hadis yang dikutip memang ada (dengan program) | Bahwa setiap kutipan ayat dan hadis dibaca dengan benar: 270 diaudit lewat contoh. Kutipan dari kitab para ulama diperiksa satu per satu bila kitabnya dapat dibuka |
| Tidak ada lingkaran dalam pembacaan mana pun (dengan program) | Apakah seorang ulama akan menarik anak panah semacam ini |
| Kesesuaian dengan penandaan kedua secara buta pada 80 argumen: 78% pada akar utama (kappa 0.69), 81% pada kebutuhan akan premis lain (kappa 0.55) | Kesesuaian dengan pembaca manusia |
| Ayat-ayat kunci terhadap tafsir berbahasa Arab | Setiap ayat terhadap sebuah tafsir |
| Bab-bab yang berkaitan dengan langkah-langkah, dalam kitab-kitab hadis | Seluruh korpus hadis, baris demi baris |

Banyak kitab berbahasa Arab dibaca lewat pindaian yang dibaca mesin, yang mengandung kesalahan. Bab-bab menyebutkan di mana sebuah sumber hanya dilihat lewat
pengarang lain, dan menandai beberapa pernyataan yang sumbernya tidak ditemukan.

## Apa yang paling akan memperbaikinya

- **Telaah oleh para ulama**, dari lebih dari satu mazhab. Tidak ada yang sepenting itu.
- Pembacaan Syiah yang ditarik dari karya-karya mereka sendiri, dengan imamah pada tempatnya.
- Argumen-argumen yang dibaca ulang dari bahasa Arab.
- Bahasa Arab dan bahasa-bahasa lain museum.

Situs ini diterbitkan di theory.islam.museum ketika sang pendiri memulai penerapan.
