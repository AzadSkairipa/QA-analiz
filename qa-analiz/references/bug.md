# Bug analizi

## Ardıcıllıq

1. **Faktları topla:** nə gözlənilirdi, nə baş verdi, harada, nə vaxtdan, kimlərdə.
2. **Təkrarla:** mümkündürsə, ən qısa addımlara qədər sadələşdir və tezliyi yaz (məsələn 3/3). Təkrarlaya bilmədinsə və ya cəhd etmədinsə, bunu açıq yaz.
3. **Daralt:** işləyən və işləməyən hal arasında fərqi tap: məlumat, rol, brauzer, versiya, vaxt.
4. **Səbəbi izlə:** simptomdan geriyə get. Xətanın göründüyü yer çox vaxt yarandığı yer deyil. Səbəb bütün faktları izah etmirsə, hələ tapılmayıb.
5. **Təsir sahəsinə bax:** eyni kod və ya məntiq başqa harada işlənir, neçə istifadəçi və hansı data təsirlənib.
6. **Qərarlara bax:** nəzərdə tutulubsa, bug deyil. Amma istifadəçi səbəbini görmürsə, UX boşluğudur.

### Səbəbi ayırmaq

- **Fakt və yozum:** "Yaşıl mesaj çıxdı" faktdır, "yadda saxlandı" yozumdur.
- **Ən azı iki fərziyyə yaz** və onları ayıran təcrübəni seç: "A doğrudursa, bunu görərəm, B doğrudursa, onu." Tək fərziyyə yalnız özünü təsdiqləyir.
- **Hər dəfə bir şeyi dəyiş:** data, istifadəçi, mühit, vaxt, ardıcıllıq, ikinci sessiya, keş.
- **Addımları azalt:** xəta qaldıqca artıq addımı və datanı çıxar.
- **Qatı tap:** eyni işi ekranla və şəbəkə sorğusu ilə müqayisə et.

| Ekran | API | Çox güman ki |
|---|---|---|
| Səhv | Düz | Ekran tərəfi: göndərmə, göstərmə, köhnə vəziyyət |
| Düz | Səhv | Yoxlama yalnız ekrandadır, birbaşa sorğu ondan yan keçir |
| Səhv | Səhv | Server, data və ya inteqrasiya |
| Düz | Düz | Şərt tapılmayıb: vaxt, sessiya, data, eyni vaxtda iş |

- **Aralıqlı xəta** nəzarət etmədiyin bir şərt deməkdir. Hər halın vaxtını, istifadəçisini və datasını yaz, naxış adətən üçüncü-dördüncüdə görünür.
- Kod sətrini tapmaq şərt deyil. Komandanın işə başlaması üçün kifayət edəndə dayan.

Səbəbə inam dərəcəsi ver: **Təsdiqlənib** (kod, təkrarlama və ya sistemin öz açıq cavabı, məsələn serverin rədd mətni ilə sübut olunub), **Ehtimal** (faktlara uyğundur, sübut natamamdır), **Naməlum**. Bir neçə fərziyyə varsa, hər birini ayıran yoxlamanı yaz.

Bir şikayətdə bir neçə müstəqil xəta varsa, ayrı bug kimi yaz. Davranış tələbə uyğundursa, bug yox, tələb sualı ola bilər.

## Hesabat bölmələri

Hər bug üçün:

- **Başlıq:** harada, nə, hansı şərtdə. Məsələn: "Ödəniş: promo kod iki dəfə tətbiq olunur, əgər səhifə yenilənərsə"
- **Severity / təklif olunan Priority** və bir cümlə əsaslandırma
- **Mühit**, **İlkin şərt**, **Təkrarlama addımları**
- **Gözlənilən nəticə** (mənbəyi ilə) və **Faktiki nəticə**
- **Sübut:** loq sətri, skrinşot, sorğu
- **Səbəb** və inam dərəcəsi
- **Təsir sahəsi**
- **Keçid yolu:** düzələnə qədər istifadəçi nə edə bilər. Yazmazdan əvvəl sına, sınamamısansa, "sınanmayıb" yaz
- **Düzəliş tövsiyəsi** və düzəlişdən sonra yoxlanılacaq retest və regression halları
- **Qəbul meyarı:** nə görünəndə düzəlmiş sayılır

Çatışmayan sahəni uydurma, "Məlumat yoxdur" yaz və açıq suallara əlavə et.
