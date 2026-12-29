# Rəqəmlərin yoxlanması

Ekrandakı hər rəqəm iddiadır. İki ekran fərqli rəqəm göstərirsə, onlar eyni şeyi fərqli qayda ilə sayır. İki qaydanı tap.

## 1. Siyahı çıxar

Kartlar, tab sayları, nişanlar, faizlər, qrafiklər, "x / y", cəm sətirləri, ixrac fayllarının sətirləri, məktub və bildirişlərdəki rəqəmlər. Hər biri üçün yaz: istifadəçi bunun nəyi saydığını düşünür?

## 2. Üç yerlə tutuşdur

1. Yanındakı siyahı, bütün səhifələri ilə.
2. Digər ekranlar: dashboard, siyahı, hesabat, ixrac, API, AI cavabı.
3. Mənbə: baza sorğusu və ya API, girişin varsa.

Eyni dövrü, filtri və rolu saxla, ölçmələri yaxın vaxtda et. Canlı data dəyişirsə, bitmiş dövr seç. CSV-yə yaz və `yoxla.py say` ilə yoxla:

```csv
gosterici,sert,yer,deyer
Sifariş sayı,2026-11-01..2026-11-30,Dashboard,1240
Sifariş sayı,2026-11-01..2026-11-30,Hesabat,1198
```

Sonra filtri, axtarışı, dövrü və rolu dəyiş, yenidən tutuşdur.

## 3. Tipik səbəblər

- **Dövr:** "Son 7 gün" 7, yoxsa 8 gündür? Bu gün daxildir? Son 168 saat, yoxsa təqvim günləri? Kartın linkindəki tarixləri say: kart və açdığı siyahı fərqli dövr işlədə bilər.
- **Saat qurşağı:** gün serverdə UTC, brauzerdə yerli vaxtla başlayır.
- **Status:** "aktiv" iki ekranda fərqli mənadadır.
- **Vahid:** biri sifarişi, digəri məhsulu sayır.
- **Kənarda qalanlar:** silinmiş, arxiv, test, gizli qeydlər.
- **Limit:** say 1 000 və ya 10 000-də kəsilir.
- **Qalıq son günə yazılır:** günlərin cəmi düzdür, amma son gün şişir. Cəmlə kifayətlənmə, ilk, orta və son günü ayrıca tutuşdur.
- **Növlər fərqlidir:** bir ekran bütün növləri, digəri yalnız birini sayır. Sayı növ üzrə böl, tək-tək tutuşdur.
- **Səhifələmə:** ümumi yox, cari səhifə sayılır.
- **Dublikat:** birləşdirmə sətirləri çoxaldır.
- **Yuvarlaqlaşdırma:** hissələr əvvəl yuvarlanır, sonra toplanır.
- **Köhnəlmə:** bir rəqəm keşdən, digəri canlıdır.
- **İcazə:** say istifadəçinin görmədiyi qeydləri də əhatə edir.

## 4. Məntiq yoxlaması

- Hissələrin cəmi = ümumi (`yoxla.py cem fayl.csv --sutun pay --hedef 100`). Faizlər = 100% (yuvarlaqlaşdırma üçün ±0,2). Gizlənən "naməlum" payı göstərilir.
- Faizin məxrəci yazılır. Kiçik bazadan çıxan böyük faiz izah olunur.
- Yarımçıq dövr tam dövrlə müqayisə olunmur.
- Data çatmayanda sistem qəti nəticə, risk və tövsiyə çıxarmır.
- Gələcək tarix, mənfi say, 100%-dən böyük pay yoxdur.

**Vaxt və sıra.** Saat səhv görünəndə dərhal "saat qurşağı" yazma:

1. Fərqli mənbələrdən 5 qeyd götür, hər birinin orijinalını aç. Səhifənin `article:published_time` və ya `<time>` dəyəri saat qurşağını da göstərir.
2. Göstərilən vaxt orijinalla eynidirsə, vaxt düzgündür. Sıraya bax: yenidən köhnəyə düzülüşdə bəzi qeydlər tam bir neçə saat sürüşübsə, sıralama və ya saxlama səhvdir.
3. Yeni qeyd gec görünürmü? Orijinalda 1 saat əvvəl çıxan qeydi axtar.

**Data seçimi:** ən köhnə qeyd, dövrün ilk və son dəqiqəsi, silinmiş qeyd, 0 və 1 nəticə, limitdən çox nəticə.

## 5. Bug, yoxsa iki fərqli göstərici?

Yazısı, yeri və ya linki iki rəqəmin eyni olduğunu deyirsə, **bug**. Fərqli olduqları aydın yazılıbsa, **müşahidə**.

## Hesabat bölmələri

| Ekran | Göstərici | Göstərir | Digər yer | Mənbə | Uyğundur | Səbəb |
|---|---|---|---|---|---|---|

Mənbəyə girişin yoxdursa, "Mənbə" sütununu çıxar və bunu əhatədə yaz. Hər uyğunsuzluq üçün: fərqləndirən şərt, necə təsdiqlənib, ən kiçik düzəliş (sorğu və ya yazı). Sonda yoxlana bilməyən rəqəmlər.
