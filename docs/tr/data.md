# Veri: kuramın neye dayandığı, neyin eksik olduğu ve nereden geldiği

20 Aralık 2026 tarihli envanter. Kaynak dosyalar bulundukları yerde durur; hiçbiri bu depoya kopyalanmamıştır.

## Elde olanlar

| Veri | Boyut | Nerede | Nasıl kullanıldı |
|---|---|---|---|
| Kur'an, Arapça (Tanzil) ve çeviriler | 6.236 âyet | islam.museum `data/passage/quran-*` | Hepsi İngilizce (Pickthall) okundu. Arapça henüz okumada kullanılmadı. |
| Hadis, altı kitap ve Mâlik'in Muvatta'ı, Arapça | dosyalarda numaralanmış 36.390 kayıt (hepsinin metni yok) | microSD `hadithapi/` | Hadis katmanına karşı arandı; yaklaşık %5'i okundu. |
| Hadis pasaj kayıtları ve Kırk Hadis | yaklaşık 254 kayıt ve 42 haber | islam.museum | İlk hadis katmanı. |
| Kur'an tefsirleri, OCR | 20'den fazla eser | microSD `islam-museum-harvest/books/tafsir/` | Anahtar okumaları sınamak için kullanıldı. |
| Akaid eserleri, OCR (Tahâvî'nin Akîdesi ve şerhi, el-İbâne, Der' teârüz, Kitâbü'l-Îmân ve diğerleri) | 20 klasör | microSD `islam-museum-harvest/books/aqeedah/` | Sıralamaları karşılaştırmak için kullanıldı. |
| Fıkıh usulü (el-Müstasfâ, el-Muvâfakât) | OCR | microSD `books/usul/` | Sonraki eserlerin düğümleri için kaynaklar. |

OCR müzenin kendi derleme çalışmasıyla yapıldı (derleme kayıt defterine bakın). Tanıma hataları içerir.

## Eksik olanlar

| Veri | Neden önemli | Nereden alınır | Durum |
|---|---|---|---|
| Gwynne, *Logic, Rhetoric, and Legal Reasoning in the Qur'an* (2004) | En yakın önceki çalışma | Kurucu temin etti; bu depoya konmadı | Okundu; nüshada eksik olan s. 31 ve 191 hariç |
| el-Elmâ'î, *Menâhicü'l-cedel fi'l-Kur'ân*; İbnü'l-Hanbelî, *İstihrâcü'l-cidâl* | Kur'an'daki delil üzerine Arapça incelemeler | archive.org taraması; Türâs 242 | Okundu |
| Gazâlî, *el-Kıstâsü'l-müstakîm*, tamamı | Çıkarım biçimleri | ghazali.org | İngilizce okundu |
| Nesefî'nin akîdesi ve Teftâzânî şerhi; Cüveynî'nin *İrşâd*'ı; Gazâlî'nin *İktisâd*'ı | Adımların kelâmî sıralaması | Halk kütüphanelerindeki taranmış baskılar (archive.org, waqfeya) | Gereken bölümleri çevrimiçi okundu (Şâmile, Türâs, archive.org) |
| Dört Sünen için hadis derecelendirmesi | Zayıf bir haber ok taşımamalı | Elbânî ve Arnaût'un derecelendirmeleri; dorar.net | Açık hadis dosyalarında kayıtlı dereceler bölümlerde verilmiştir; dorar.net kullanılmadı |
| Kur'ân Arapça Külliyatı (kelime kelime dil bilgisi) | Çeviride değil Arapçada "çünkü", "ki", "eğer" ifadelerini bulmak | corpus.quran.com (ücretsiz, GNU lisansı) | Toplanmadı |
| Sünnî olmayanların kendi sıralamaları hakkında kaynaklar (örneğin Şiî beş esas) | Bu görüşleri adil biçimde anlatmak için gerekli | Kendi birincil eserleri | Gereken bölümleri okundu (Şeyh Müfîd, İbn Babeveyh, Allâme Hillî ve diğerleri); ayrı bir okuma çizilmedi |

## Açık çevrimiçi veri

20 Aralık 2026'da tarandı (`data/checks/open-data.md`, lisanslar okunduğu gibi). Kur'an ya da hadis delillerinin açık bir
notlaması bulunamadı. Önce alınmaya değer olanlar: amaç, sebep ve
şartı işaretleyen Kur'ân Arapça Külliyatı kelime etiketleri (bir e-posta adresi gerektirir, bu yüzden bir kişinin istemesi gerekir); âyetler arası bağlantılar için QurSim ve QurAna
(lisans belirtilmemiş); ve Tefsir Merkezi'nin veri tabanı (CC BY 4.0).

## Veri değil, ama yine de eksik

Bir âlimin gözden geçirmesi. Hiçbir metin yığını onun yerini tutmaz.
