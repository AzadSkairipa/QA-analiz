# Detallı yoxlama

Komanda "bizdə işləyir" deyir, müştəri isə şikayət edir. Səbəb odur ki, test edən öz hesabı, öz ünvanı və təzə data ilə yoxlayır. Müştəri başqasına göndərir, aylar sonra qayıdır, səhv yazır və fikrini dəyişir.

## 1. On iki ox

Funksiyanı əsas halda bir dəfə yoxla, sonra hər oxda **bir şeyi dəyiş** və təkrarla.

| № | Ox | Sual | Nümunə |
|---|---|---|---|
| 1 | Özüm / başqası | Öz ünvanımla, hesabımla işləyir. Başqası ilə? | Məktub özümə gəlir, xarici ünvana getmir |
| 2 | İndi / sonra | Yaradanda olur. Aylar sonra, köhnə qeydlə? | Qeydiyyatdan sonra nömrə dəyişmir |
| 3 | Sıfır / bir / çox | 0, 1, 2, limit, limit + 1 | İkinci element əlavə olunmur |
| 4 | Yarat / dəyiş / sil / bərpa et | Əməliyyatın əksi var? | Bloklamaq olur, açmaq olmur |
| 5 | Rol | Sahib edir. Dəvətli, məhdud, çıxarılmış istifadəçi? | Düymə gizlidir, link açıqdır |
| 6 | Tarif və vəziyyət | Paketdə yoxdursa, sınaq bitibsə, hesab dayanıbsa? | Boş səhifə, səbəb yoxdur |
| 7 | Daxil / xaric | Sistemdə "oldu". Qarşı tərəfdə də oldu? | "Göndərildi", amma spamdadır |
| 8 | Təkrar | İki klik, yeniləmə, iki tab, iki cihaz | İki sifariş yaranır |
| 9 | Kəsilmə | Yarıda çıxsam, şəbəkə kəsilsə, sessiya bitsə? | Doldurulan forma itir |
| 10 | Yayılma | Burada dəyişdi. Digər yerlərdə? | Ad profildə yenidir, qaimədə köhnə |
| 11 | Dil və format | ə, ı, İ, kiril, ərəb, emoji, uzun mətn, ölkə kodu | Axtarış "ş" hərfini tapmır |
| 12 | Geri bildiriş | Alınmayanda səbəb və növbəti addım görünür? | Düymə passivdir, niyəsi yazılmır |

Vaxt azdırsa, 1, 2, 5, 7 və 10-cu oxları yoxla: şikayətlər ən çox bunlardan gəlir.

## 2. Ardıcıllıq

1. **Xəritə çıxar.** Yalnız ekranlara baxsan, görünməyən hissələr qalır. Yeddi tərəfdən bax:

   | Tərəf | Sual |
   |---|---|
   | Quruluş | Nədən ibarətdir: səhifələr, servislər, arxa plan işləri |
   | Funksiya | Nə edir: qaydalar, hesablamalar, yoxlamalar, xəta emalı |
   | Data | Nə daxil olur, harada saxlanır, haradan çıxır, nə qədər yaşayır |
   | Qapılar | Haradan girilir və çıxılır: ekran, API, fayl, məktub, inteqrasiya |
   | Platforma | Nədən asılıdır: brauzer, cihaz, xarici servis |
   | İstifadə | Kim, harada, nə qədər tez-tez, hansı tələskənlikdə işlədir |
   | Zaman | Növbə, gözləmə, son tarix, saat qurşağı, köhnəlmə, eyni vaxtda iki nəfər |

   Bilmədiyin xananı suala çevir. Hesabatda hansı tərəflərə baxmadığını yaz.
2. **Obyektləri yaz:** hesab, sifariş, sənəd, mesaj, fayl, abunəlik və s.
3. **Obyekt–əməliyyat cədvəlini doldur:** yarat, bax, tap, dəyiş, göndər, dayandır, sil, bərpa et, ixrac et. Xanalar: işləyir / işləmir / yoxdur / yoxlanmayıb.
4. **"Yoxdur" xanasında soruş:** real istifadəçiyə lazım olarmı? Lazımdırsa, boşluqdur.
5. **İşləyən xanaları oxlardan keçir.**
6. **Zənciri sona qədər izlə:** əməliyyat → mesaj → yeniləmə → çıxıb girmək → digər modullar → qarşı tərəf.
7. **Qonşuya bax:** nömrə dəyişmirsə, e-poçt, ad və ünvan necədir?

## 3. Üç istifadəçi

Hər modulda ən azı üç adamı oyna: bu gün gələn yeni istifadəçi; yarım ildir işlədən və məlumatı dəyişən istifadəçi; dəvətlə gələn, az icazəsi olan istifadəçi.

## 4. Sərbəst axtarış

Məqsəd cümləsi yaz: "`<sahə>` hissəsini `<rol, data>` ilə araşdırıram ki, `<nəyi>` öyrənim." 60–90 dəqiqədən uzun etmə.

- **Bir qeydi izlə:** yaranandan silinənə qədər göründüyü bütün ekranlarda.
- **Pis məhəllə:** əvvəl çox xəta çıxan və yeni dəyişən hissə.
- **Kəsilmələr:** hər addımda geri, yenilə, bağla.
- **Şübhəli yer:** qəribə görünən şeydə bir-bir dəyiş ki, nə vaxt baş verdiyini dəqiq bil.
- **Vədlər:** ekrandakı, qiymət səhifəsindəki və kömək bölməsindəki hər cümləni yoxla.

## 5. Dinamik elementlər

Əvvəl hər düymə və ikona bas, vəd etdiyi nəticəni gör (`ui-ux.md`, bölmə 2). Pəncərə, menyu, bildiriş və siyahı üçün: düzgün vaxtda açılır və bağlanır; Esc, X və kənara klik işləyir və yazılan mətn xəbərdarlıqsız itmir; başqa elementin altında qalmır; uzun mətn və çox element düzülüşü pozmur; kiçik ekranda hər düyməyə çatmaq olur; hərəkət edən element klik yerini dəyişmir.

## 6. Üç əlavə baxış

**Göndərilən məlumat.** Ekran "uğurlu" deyir, server də qəbul edir, amma sorğunun içi səhv ola bilər. Əsas formalarda brauzerin şəbəkə bölməsində gedən sorğunu aç: hər sahə yazdığınla eynidir? Boş, `[object Object]`, köhnə dəyər, səhv vaxt qurşağı, seçilməmiş variant yoxdur?

**Vəziyyətlərin kəsişməsi.** Ayrıca işləyən iki şey birlikdə sına bilər. Ekrandakı müstəqil vəziyyətləri yaz (süzgəc, tab, açıq pəncərə, dil, seçilmiş sətirlər) və cüt-cüt birləşdir: süzgəc açıqkən tabı dəyiş, sətir seçiliykən səhifəni dəyiş.

**Əsəbi istifadəçi.** Xətanı yox, narahatlığı tapır. Məhsulun ən çətin real istifadəçisini konkret təsvir et (yaş, iş, nəyə vaxtı yoxdur) və onun **bir əsas işini** görməyə çalış. Yaz: neçə addım, harada dayandı, hansı sözü başa düşmədi, nə vaxt əl çəkərdi. Sonra roldan çıx və süz:

| Şikayət | Necə yazılır |
|---|---|
| Məşğul, amma bacarıqlı adam da ilişərdi | Problem və ya boşluq |
| Yalnız bu adama aiddir, amma real maneədir | Müşahidə |
| Sadəcə yeniliyi sevmir | Yazılmır |

## 7. Bitmə meyarı

- Obyekt–əməliyyat cədvəlində boş xana yoxdur.
- P0 bəndlərinin hamısının nəticəsi və sübutu var.
- Yoxlanmayanların səbəbi yazılıb.
- Tapılan hər boşluq qonşu ekranlarda da yoxlanıb.

## Hesabat bölmələri

Obyekt–əməliyyat cədvəli, tapıntılar (`bug.md` formatında), qalan risk.
