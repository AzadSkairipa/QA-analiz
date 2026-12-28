# API və inteqrasiya

Açarı istifadəçi özü mühit dəyişəninə yazır. Çatda istəmə, çap etmə. Səhv sorğular serverdə xəta yarada bilər: canlı mühitdə icazə al, hər halı bir-iki dəfə göndər.

## Tez başlanğıc

Oxuma sorğularını skriptlə yoxla. Faylda hər sətir: ünvan və gözlənilən kod.

```text
https://api.example.com/products 200
https://api.example.com/products/999999 404
https://api.example.com/products?page=abc 400|422
https://api.example.com/invoices 401
```

`yoxla.py link unvanlar.txt` yalnız GET göndərir, vaxtı və cavabdakı daxili xəta mətnini göstərir.

- **API üçün kodu yaz.** Cavab dəqiq tutuşdurulur, yönləndirmə izlənmir.
- **Adi linklər üçün yalnız ünvanı yaz.** Yönləndirmə sona qədər izlənir. Nəticə: `OK`, `YÖNLƏNİR` (işləyir, hara apardığına bax), `ƏL İLƏ YOXLA` (sayt skripti bloklaya bilər, brauzerdə aç), `FƏRQ` (problem). Yalnız `FƏRQ` problem sayılır, onu da yazmazdan əvvəl brauzerdə təsdiqlə.

 Açar lazımdırsa: `--token-env API_TOKEN`. Kod düzgün olsa da, məzmuna bax: boş siyahı ilə "tapılmadı" fərqlidir, səhv filtr bütün datanı qaytara bilər. Yaratmaq, dəyişmək və silmək sorğuları icazə ilə, ayrıca göndərilir.

## Hər endpoint üçün

| Yoxlama | Gözlənilən |
|---|---|
| Düzgün sorğu | 2xx, sənəddəki struktur və tiplər |
| Məcburi sahə yoxdur, səhv tip, boş, çox uzun | 4xx, hansı sahə olduğu yazılır. 500 yox |
| Mövcud olmayan ID | 404 |
| Açarsız, səhv, ləğv edilmiş, vaxtı bitmiş açar | 401 |
| İcazəsi az olan rol | 403 və ya 404, datasız |
| Öz ikinci test hesabının ID-si | Başqa hesabın datası görünmür |
| Eyni sorğu iki dəfə | Dublikat yaranmır və ya qayda yazılıb |
| Səhifələmə | Təkrar və itən qeyd yoxdur, son səhifə, limit həddi |
| Filtr və sıralama | Naməlum parametr səssiz udulmur |
| Tarix | ISO 8601 və saat qurşağı, mövcud olmayan tarix və tərs aralıq rədd olunur |
| Limit | 429 və nə vaxt təkrar etmək lazım olduğu |
| Boş nəticə | 200 və boş siyahı |

**Uyğunluq:** API-dəki say və mətn ekranla eynidir. Sənəddəki nümunə həqiqətən işləyir. Xəta strukturu hər yerdə eynidir, daxili məlumat (stack trace, SQL) görünmür. Açar URL-də ötürülmür.

## Webhook və xarici servis

- Xarici servis gec cavab verir, səhv cavab verir, işləmir: istifadəçi nə görür, əməliyyat nə vəziyyətdə qalır?
- Eyni hadisə iki dəfə və ya tərs ardıcıllıqla gəlir.
- İmza yoxlanır, uğursuz çatdırılma təkrarlanır və görünür.
- İki sistemdə qeydlərin sayı və statusu tutuşdurulur.

## Hesabat bölmələri

| Endpoint | Hal | Göndərilən | Gözlənilən | Faktiki | Nəticə |
|---|---|---|---|---|---|
