# Deneyler

```bash
python3 scripts/check.py --museum ../islam-museum     # structure, circles, verses; writes layers.md and the figures
python3 scripts/check_text.py --museum ../islam-museum --hadith <folder of hadith data>   # every citation in the chapters
python3 scripts/analyse.py                            # what every reading needs; how much rests on single arrows
./.venv/bin/python scripts/logic.py                   # do key steps follow from their premises? (Z3 solver)
```

## Yapı (81 adım, 443 delil, altı okuma)

- Hiçbir okumada **kısır döngü yoktur** ve her adıma her okumada ulaşılabilir.
- **Her okumada menteşe için gerekenler:** algı, başka türlü de olabilecek düzenli bir evren, onu yapacak ilme ve güce sahip bir Yaratıcı, iradesi olan ve insanlara
  seslenebilen bir Yaratıcı, metni onun okuduğu ve iddiayı onun ileri sürdüğü, metnin anlaşılabilir olduğu ve onu başka hiçbir gizli failin getirmediği.
- **İki gövde birbirinden bağımsızdır.** Yaratıcı'yı reddetmek, metni onun okuduğu ve iddiayı onun ileri sürdüğü olgusuna dokunmaz;
  tersi de öyledir. Birincisini reddetmek öbür 80 adımdan 51'ini, ikincisini 37'sini düşürür; 32'si ikisine de ihtiyaç duyar.
- **Duyarlılık.** Gereken her adım her yoldan sırayla çıkarıldı (her okumada 181 ila 198 deneme). Yaratıcı, altı okumanın dördünde
  hâlâ en az 43 adımı taşır. Eş'arî okumada ve bugünün okuru için, tek bir çıkarma onun ağırlığını 10'a ya da 13'e düşürebilir, çünkü o zaman başka deliller onun yerini
  tutar. Metin ve menteşe için rakamlar daha kırılgandır: dar noktadan, yani *gönderildi*'den *getirdiği doğrudur*'a giden tek bir
  okun çıkarılması, onları sıfıra yakın bir değere indirir. Menteşe demek budur.

## Mantık

Yedi anahtar çıkarım önermeler olarak yazıldı ve sınandı. Hepsi geçerlidir ve her birinde her öncül gereklidir. Bu, öncüllerin doğru olup olmadığı hakkında
hiçbir şey söylemez. Bir itirazcının hangilerini reddetmesi gerektiğini gösterir.

| Çıkarım | En çok baskı altındaki öncül |
|---|---|
| Bir Yaratıcı (52:35) | hiçbir şey yoktan çıkmaz |
| Tek Yaratıcı (21:22) | iki ilâh çatışırdı |
| Bir hesap, adaletten (45:21) | hesapları açık bırakan âdil bir Yaratıcı onları sonradan görmelidir |
| Bir hesap, amaçtan (23:115) | dönüş olmasaydı yaratma amaçsız olurdu |
| Menteşe, mucize yoluyla (2:23, 17:88) | o başka hiçbir gizli failin işi değildir |
| Gönderilmişten doğruya (4:87) | mesajı aldığı gibi ulaştırdı |
| Aldatmaz | aldatmak bir noksanlıktır ve hiçbir şeye ihtiyacı olmayanda noksan yoktur |
