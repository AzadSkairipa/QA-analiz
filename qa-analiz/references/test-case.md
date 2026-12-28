# Test case hazırlanması

## Texnikanı tələbə görə seç

| Tələbdə var | Texnika |
|---|---|
| Aralıq, uzunluq, say | Sərhəd dəyərləri: min-1, min, max, max+1 |
| Giriş növləri | Ekvivalentlik sinifləri: hər sinifdən bir nümayəndə |
| Bir neçə şərtin kombinasiyası | Qərar cədvəli |
| Status və mərhələlər | Vəziyyət keçidləri, icazəsiz keçidlər də daxil |
| Rollar | Rol və əməliyyat matrisi |
| Çoxlu müstəqil parametr | Cütlük üsulu: hər iki dəyər cütü ən azı bir dəfə |
| Zəncirvari proses | Ssenari: əsas yol, alternativ yol, səhv yolu |

Sonra `yoxlama-kataloqu.md`-dən uyğun bölmələri götür və tələbin yazmadığı halları əlavə et. Kataloqu olduğu kimi köçürmə: addımı, məlumatı və gözlənilən nəticəni məhsula uyğunlaşdır.

**Test məlumatı.** Real adamın məlumatını işlətmə. E-poçt üçün `example.com` və ya istifadəçinin öz qutusu, heç vaxt çatmamalı ünvan üçün `.invalid`. Kart üçün yalnız ödəniş xidmətinin rəsmi test nömrəsi. Hərflər üçün `Şəhla Əliyeva-İsmayılova`, `O'Brien`, `محمد`. Köhnə, sərhəd və boş qeydi qəsdən seç: təzə data ilə hər şey düzgün görünür.

## Yaxşı test case

- Bir test case bir şeyi yoxlayır, yıxılanda səbəb aydın olur.
- Başqa testin nəticəsindən asılı deyil.
- Test məlumatı konkretdir: "yanlış email" yox, `user@`.
- Gözlənilən nəticə müşahidə olunandır: "düzgün işləyir" yox, görünən mətn, status və ya yazılan məlumat.
- Gözlənilən nəticə tələbdə yoxdursa, "Dəqiqləşdirilməlidir (S-01). Təklif: …" yaz və açıq suala bağla. Təklif tələb kimi görünməməlidir.

Eyni riski təkrar yoxlayan halları birləşdir. Say hədəf deyil, əhatə hədəfdir.

**Skriptlə yoxla:** `python <skill-qovluğu>/scripts/yoxla.py lint hesabat.md` qeyri-müəyyən gözlənilən nəticəni ("düzgün işləyir"), boş xananı və təkrar ID-ni göstərir. İki nəfər eyni nəticəyə baxıb "keçdi" və ya "keçmədi"də razılaşa bilmirsə, bəndi yenidən yaz.

**Texnikanın həddi.** Bu üsullar yalnız bildiyin qaydaları yoxlayır. Bilmədiyin həddi (bazadakı sahə uzunluğu, serverin fayl limiti) tapmaq üçün sərbəst axtarış lazımdır. Səhv dəyərləri bir-bir yoxla, birlikdə versən, biri digərini gizlədir.

## Hesabat bölmələri

**Test case-lər** (`--landscape` istifadə et)

| ID | Tələb | Başlıq | İlkin şərt | Addımlar və məlumat | Gözlənilən nəticə | Növ | Priority |
|---|---|---|---|---|---|---|---|

Növ: pozitiv, neqativ, sərhəd, təhlükəsizlik və s. Addımları xanada `1. ...<br>2. ...` kimi yaz.

**Əhatə matrisi** (`yoxla.py matris` hazırlayır) - hər tələb və onu yoxlayan test case ID-ləri. Əhatə olunmayan tələbi gizlətmə, səbəbini yaz.

**Smoke dəsti** - hər build-də işlədiləcək ən kiçik dəst.
