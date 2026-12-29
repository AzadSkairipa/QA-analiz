# Qeyri-funksional yoxlama

Bu, ilkin baxışdır. Tam audit (əlçatanlıq sertifikatı, yük testi, pentest) ayrıca mütəxəssis işidir, hesabatda bunu yaz.

## Sürət

- Əsas səhifələri 3 dəfə ölç: soyuq və isti keş. Orta yox, ən pis nəticəni də yaz.
- Hədəf yoxdursa, istinad kimi: əsas məzmun 2,5 saniyə, klikə reaksiya 0,2 saniyə. Bunu tələb yox, istinad adlandır.
- 1 saniyədən uzun işdə göstərici, 10 saniyədən uzunda gedişat və ləğv.
- Böyük data ilə: 1 000 sətir, uzun dövr. Yavaş şəbəkə rejimi.

## Mobil və brauzer

- 320, 375, 768 px və masaüstü: üfüqi sürüşmə yoxdur, heç nə kəsilmir, hər düyməyə çatmaq olur.
- Klaviatura açılanda sahə və düymə görünür. Ekran dönəndə məlumat qalır.
- Chrome, Safari, Firefox: istifadəçilərin real payına görə seç.
- Emulyasiya real cihaz deyil, fərqi yaz.

## Əlçatanlıq

- Yalnız klaviatura ilə əsas axın: ardıcıllıq, görünən fokus, tələyə düşməmək.
- Sahələrin adı, düymələrin mətni, şəkillərin təsviri, səhvin sahəyə bağlanması.
- Kontrast: adi mətn 4,5:1, böyük mətn 3:1. **Hər iki rejimdə** (işıqlı və qaranlıq) ölç: səhv çox vaxt yalnız birində olur. Məna yalnız rənglə verilmir.
- 200% böyütmədə məzmun itmir. Toxunma hədəfi ən azı 24 px.

## Dil

- Bütün mətn seçilmiş dildədir: menyu, xəta, məktub, ixrac, AI cavabı. Seçim yeniləmədən sonra qalır.
- Bir anlayışa bir termin. Düymə mətni kəsilmir. Cəm forması ("1 xəbərlər") düzgündür.
- Azərbaycan və türk dili: `İ/i`, `I/ı`, `ə` axtarışda, böyük hərfdə və fayl adında. Sağdan sola dillərdə düzülüş.
- Tarix, rəqəm, valyuta formatı.

## Təhlükəsizliyə ilkin baxış

Zəiflik axtarışı deyil, adi istifadəçinin görə bildiyi səhvlərdir:

- Çıxışdan sonra "geri" düyməsi data göstərmir. Şifrə dəyişəndə digər sessiyaların taleyi aydındır.
- Menyudan gizlənən səhifə birbaşa linklə də bağlıdır (öz test rolunla).
- Giriş və bərpa mesajı hesabın olub-olmadığını açmır.
- Token, parol və şəxsi məlumat URL-də, konsolda və xəta mətnində görünmür.
- Mətn sahəsinə yazılan `<b>x</b>` digər ekranda mətn kimi görünür, qalın yazı kimi yox.
- Ünvandakı yönləndirmə parametri (`next=`, `url=`) istifadəçini kənar sayta aparmır.
- Cavablarda ekrana lazım olmayan məlumat (başqasının e-poçtu, daxili açar) yoxdur. Şəxsi fayllar girişsiz linklə açılmır.
- Bütün səhifələr HTTPS-dir. Həssas dəyişiklik təkrar təsdiq istəyir.

## Hesabat bölmələri

| Sahə | Yoxlama | Nəticə | Ölçü və sübut | Tövsiyə |
|---|---|---|---|---|
