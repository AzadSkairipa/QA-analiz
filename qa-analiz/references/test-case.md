# Test case hazırlanması

## Texnikanı tələbə görə seç

| Tələbdə var | Texnika |
|---|---|
| Aralıq, uzunluq, say | Sərhəd dəyərləri: min-1, min, max, max+1 |
| Giriş növləri | Ekvivalentlik sinifləri: hər sinifdən bir nümayəndə |
| Bir neçə şərtin kombinasiyası | Qərar cədvəli |
| Status və mərhələlər | Vəziyyət keçidləri, icazəsiz keçidlər də daxil |
| Rollar | Rol və əməliyyat matrisi |

Sonra tələbin yazmadığı, amma real olan halları əlavə et: ikiqat klik, səhifənin yenilənməsi, şəbəkənin kəsilməsi, boşluqlar, xüsusi simvollar və Azərbaycan hərfləri (ə, ı, İ, ğ, ş), paralel sessiya.

## Yaxşı test case

- Bir test case bir şeyi yoxlayır, yıxılanda səbəb aydın olur.
- Başqa testin nəticəsindən asılı deyil.
- Test məlumatı konkretdir: "yanlış email" yox, `user@`.
- Gözlənilən nəticə müşahidə olunandır: "düzgün işləyir" yox, görünən mətn, status və ya yazılan məlumat.
- Gözlənilən nəticə tələbdə yoxdursa, "Dəqiqləşdirilməlidir (S-01)" yaz və açıq suala bağla.

Eyni riski təkrar yoxlayan halları birləşdir. Say hədəf deyil, əhatə hədəfdir.

## Hesabat bölmələri

**Test case-lər** (`--landscape` istifadə et)

| ID | Tələb | Başlıq | İlkin şərt | Addımlar və məlumat | Gözlənilən nəticə | Növ | Priority |
|---|---|---|---|---|---|---|---|

Növ: pozitiv, neqativ, sərhəd, təhlükəsizlik və s. Addımları xanada `1. ...<br>2. ...` kimi yaz.

**Əhatə matrisi** - hər tələb və onu yoxlayan test case ID-ləri. Əhatə olunmayan tələbi gizlətmə, səbəbini yaz.

**Smoke dəsti** - hər build-də işlədiləcək ən kiçik dəst.
