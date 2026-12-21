# Yöntem

## Nasıl yapıldı

1. **Kur'an delilleri için baştan sona okundu.** Altı okuyucu, Pickthall çevirisiyle 6.236 âyetin hepsini gözden geçirdi ve metnin bir iddiaya gerekçe verdiği her yeri
   kaydetti: her biri, dile getirilmiş ve varsayılmış öncülleriyle birlikte 333 delil. Daha sonra kırk dört delil daha eklendi: arkasında yeterince şey bulunmayan adımlar için ve
   Kur'an'ın delillerini ele alan iki Arapça kitaptan. Hadisten gelen 66 ile birlikte toplam 443 oldu.
2. **Hadis.** Müzenin pasaj kayıtları ve Nevevî'nin Kırk Hadis'i ilk katmanı verdi. Ardından altı kitap ve Muvatta (metni bulunan 35.982
   haber) program yoluyla tarandı ve yazarlar adımlarını ilgilendiren bölümleri okudu.
3. **Adımlar ve yollar.** Aynı sonuca varan deliller tek bir adım oldu. Her adıma yolları verildi: bir yolun
   sıraladıkları birlikte gereklidir ve bir yol yeter.
4. **Sınamalar.** İlk çizim Arapça tefsirlere, akaid eserlerine, kör bir ikinci etiketlemeye ve başka bir yapay zekâ modelinin
   bağımsız denemesine karşı sınandı ([independent-check.md](independent-check.md)). Birkaç kez yeniden çizildi.
   İlk oklarının çoğu değişti.
5. **Mezheplerin kendi kitapları**, zincirin ayrıldığı noktalarda okundu: haberler `data/checks/` içindedir.
6. **Bölümler** kaynaklardan yazıldı ve delil gerektirdiği yerde çizimi yeniden düzeltti.
7. **Gözden geçirme.** Tamamlanan metin mantığı bakımından eleştirildi, atıfları kaynaklara karşı denetlendi ve
   geleneksel bir âlimin, bir Şiî âlimin ve kuşkucu bir tarihçinin okuyabileceği gibi okundu.

Kutsal metin hiçbir zaman yazılmaz ya da üretilmez. Âyetler numarasıyla anılır, islam.museum
deposundaki dondurulmuş metinle denetlenir ve anlamı kendi sözlerimizle verilir.

## Neler denetlendi, neler denetlenmedi

| Denetlenen | Denetlenmeyen |
|---|---|
| Anılan her âyet ve hadis numarası vardır (program ile) | Her âyet ve hadis atfının doğru okunduğu: 270'i örnekleme yoluyla denetlendi. Âlimlerin kitaplarına yapılan atıflar, kitap açılabildiği yerde tek tek denetlendi |
| Hiçbir okumada kısır döngü yoktur (program ile) | Bir âlimin bu okları çizip çizmeyeceği |
| 80 delil üzerinde kör bir ikinci etiketlemeyle uyum: ana kökte %78 (kappa 0,69), başka bir öncüle ihtiyaç duyulup duyulmadığında %81 (kappa 0,55) | İnsan okuyucularla uyum |
| Anahtar âyetler Arapça tefsirlerle | Her âyetin bir tefsirle |
| Adımları ilgilendiren hadis kitaplarındaki bölümler | Bütün hadis külliyatı, satır satır |

Birçok Arapça kitap makineyle okunmuş taramalardan okundu ve bunlar hata içerir. Bölümler, bir kaynağın yalnızca başka bir yazar aracılığıyla
görüldüğü yerleri belirtir ve kaynağı bulunamayan az sayıdaki ifadeyi işaretler.

## Neler onu en çok geliştirir

- **Birden fazla mezhepten âlimlerin gözden geçirmesi.** Başka hiçbir şey bu kadar önemli değildir.
- Kendi eserlerinden çıkarılmış, imâmetin yerinde durduğu bir Şiî okuma.
- Delillerin Arapçasından yeniden okunması.
- Arapça ve müzenin öteki dilleri.

Site, kurucu bir dağıtım başlattığında theory.islam.museum adresinde yayımlanır.
