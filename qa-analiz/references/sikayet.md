# Müştəri şikayəti

"İşləmir" simptomdur, addım deyil. Səbəbi təxmin etməzdən əvvəl məlumatı topla. Yoxsa komanda öz hesabında yoxlayır, "bizdə işləyir" deyir və xəta qalır.

## 1. Lazım olan məlumat

| № | Məlumat | Niyə |
|---|---|---|
| 1 | Səhifə, düymə, addımlar | Eyni sözlə fərqli funksiyalar nəzərdə tutula bilər |
| 2 | Gözlədiyi və gördüyü, mesajın dəqiq mətni | Xəta yoxdur, yoxsa var, amma izah olunmur |
| 3 | İşlətdiyi məlumat: domen, format, fayl növü, məbləğ | Yalnız bəzi dəyərlərdə ola bilər |
| 4 | Tarix, saat, saat qurşağı | Yenilənmə və loqla tutuşdurmaq üçün |
| 5 | Hər dəfə, yoxsa bəzən | Aralıqlı xəta başqa cür araşdırılır |
| 6 | Əvvəl işləyirdi? | Yeni xəta, yoxsa həmişəki boşluq |
| 7 | Hesabın yaşı, rol, paket, giriş üsulu | Köhnə hesab və məhdud rol fərqli davranır |
| 8 | Brauzer, cihaz, versiya, dil | |
| 9 | Ekran şəkli və ya video | Deyilməyən detal görünür |

Hamısını birdən soruşma, təkrar üçün ən vacib 3–4 sualı ver. Parol, kod və kart məlumatı istəmə. Müştəriyə mesajın mətnini hazırla, göndərən istifadəçidir.

## 2. Ardıcıllıq

1. Təkrar kartını yaz. Boş sətir növbəti sualdır.
2. Eyni şərtlə təkrarla. Müştərinin hesabı köhnədirsə, təzə hesab sayılmır.
3. Bir şeyi dəyiş, işləyən və işləməyən hal arasındakı fərqi tap.
4. Nəticə: **Təkrarlandı** / **Loqla sübut olunub** (təkrarlanmayıb, amma sistemin öz qeydi səbəbi deyir) / **Təkrarlanmadı** (hansı şərtlərdə) / **Məlumat çatmır**. "Təkrarlanmadı" şikayəti bağlamır.
5. Eyni növ boşluğu qonşu funksiyalarda axtar.
6. Cavab hazırla: nə baş verib, indi nə etmək olar, nə vaxt xəbər veriləcək. Komanda təsdiqləmədən tarix vəd etmə.

## 3. Tez-tez gələn şikayətlər

**"Özümə gəlir, başqasına getmir" (məktub, dəvət, kod).** Göndərişi və çatdırılmanı ayrı yoxla:

| Ehtimal | Necə ayırmalı |
|---|---|
| "Test" düyməsi yalnız öz ünvanına göndərir | Test və əsl göndərişi ayrı sına |
| Poçt xidməti sınaq rejimindədir | Tam yeni xarici ünvan, xidmətin ayarı |
| SPF, DKIM, DMARC səhvdir | Alınan məktubun başlığı |
| Göndərən kimi istifadəçinin ünvanı yazılır | "From" və "Reply-To" |
| Spam qovluğu | Bir neçə poçt xidməti |
| Limit, imtina statusu, təkrar göndəriş qaydası | Hesabın və alıcının vəziyyəti |

Loq və ya qayıdan məktub varsa, serverin cavabı səbəbi deyir:

| Cavab | Mənası | Kim düzəldir |
|---|---|---|
| 5.1.1, "user unknown" | Alıcının ünvanı yoxdur | Müştəri ünvanı dəqiqləşdirir |
| 5.7.x, "unauthenticated", "DMARC", "SPF" | Göndərən domen təsdiqlənmir | Tətbiq istifadəçinin ünvanı adından göndərirsə: göndərən sistemin öz domeni olsun, istifadəçi "Reply-To"-da. Öz domenidirsə: SPF və DKIM. Müştəridən DMARC-ı zəiflətməyi istəmə |
| "not verified", "sandbox" | Xidmət yalnız təsdiqlənmiş ünvana göndərir | Poçt xidmətinin ayarı |
| "suppressed", "unsubscribed" | Əvvəl qayıdıb və ya imtina edib | Siyahıya bax, imtinanı pozma |
| 4.x.x, "try again", "greylisted" | Müvəqqəti rədd | Təkrar cəhd olurmu? |
| 250 və ya "accepted", amma görünmür | Qarşı server qəbul edib | Spam, filtr, karantin |

**"Məlumatımı dəyişə bilmirəm" (nömrə, e-poçt, ad).** Sahənin olması işlədiyini göstərmir: saxla → yenilə → çıx və gir → yeni məlumatla giriş → bildiriş yeni ünvana → köhnə ünvan azad olur → köhnə ünvana xəbərdarlıq. Köhnə nömrəyə çıxışı itirən istifadəçinin yolu varmı?

**"Rəqəm səhvdir".** `reqemler.md`.

**"Bəzən işləmir".** Saat, yük, ikiqat klik, sessiyanın yaşı, server fərqi, keş, xarici servis. Ən azı 10 cəhd et və hər birinin vaxtını yaz.

**"Data itib".** Dərhal Critical say. Yeni əməliyyat etmə, vaxtı və son addımları yaz, loq və ehtiyat nüsxə üçün komandaya bildir.

## Hesabat bölmələri

Şikayət adətən qısa işdir: səbəb, sübut, müştəriyə mətn, komandaya tapşırıq, yoxlanmayan hissə. **Müştəriyə göndəriləcək mətn həmişə çat cavabında olur,** hesabat yazılsa da. Mətndə vəd edilən iş hələ başlamayıbsa, bunu istifadəçiyə xatırlat.
