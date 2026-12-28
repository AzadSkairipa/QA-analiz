# Detallı yoxlama

Əsas axının işləməsi keyfiyyət demək deyil. Real istifadəçi səhv yazır, fikrini dəyişir, geri qayıdır və yarımçıq çıxır. Boşluqların çoxu ekranda görünən xətada yox, **olmayan imkanda** gizlənir, ona görə yalnız mövcud düymələri yoxlamaq onları tapmır.

**Nümunə:** istifadəçi qeydiyyatda telefon nömrəsini səhv yazır və OTP ekranına keçir. Kod başqa nömrəyə gedir, nömrəni dəyişmək imkanı isə yoxdur. Hər düymə "işləyir", amma istifadəçi ilişib qalır. Bunu yalnız "burada səhv etsəm, necə düzəldərəm?" sualı üzə çıxarır.

## Metod

1. **Xəritə çıxar.** Axının bütün ekranlarını, hər ekranda sahələri, düymələri, linkləri və keçidləri siyahıla. Xəritə olmadan nəyin yoxlanılmadığı bilinmir.
2. **Hər addıma və sahəyə aşağıdakı sualları ver.** Uyğun olmayanı keç.
3. **Hər cavabı yaz:** OK, Tapıntı, Yoxlanılmayıb (səbəbi ilə) və ya Aid deyil.

### Hər addım üçün

| Sual | Nə axtarılır |
|---|---|
| Səhv etsəm, düzəldə bilərəm? | Əvvəlki addımın məlumatını dəyişmək imkanı |
| Geri qayıtsam nə olur? | Brauzerin və tətbiqin geri düyməsi, məlumatın qalması |
| Yarımçıq çıxsam? | Yenidən girəndə davam, nömrə və ya email-in "tutulmuş" qalması |
| Yeniləsəm və ya iki dəfə bassam? | Təkrar qeyd, təkrar kod, itən məlumat |
| Gözləsəm? | Kodun və sessiyanın vaxtının bitməsi, sonra aydın çıxış yolu |
| Uğursuz olsa? | Xəta mesajı səbəbi və növbəti addımı deyir |
| Ləğv edə bilərəm? | Hər ekrandan çıxış, dalan ekran yoxdur |

### Hər sahə üçün

- Boş, yalnız boşluq, min-1, min, max, max+1, kopyala-yapışdır, avtomatik doldurma
- Format variantları: telefon üçün `+994501234567`, `0501234567`, `50 123 45 67`
- Artıq mövcud olan dəyər, başqa istifadəçinin dəyəri
- Yadda saxlandıqdan **sonra** görmək, dəyişmək, silmək. Dəyişiklik təsdiq tələb edirsə, köhnə dəyər nə vaxta qədər qüvvədədir?
- Dəyişiklik digər yerlərdə də yenilənir: profil, bildirişlər, giriş, admin paneli

### Hər obyekt üçün (hesab, sifariş, müraciət)

Tam həyat dövrü: yarat, bax, dəyiş, ləğv et, sil, bərpa et. Hər əməliyyatı hər rol üçün yoxla. Çatışmayan əməliyyat ya qərardır, ya boşluq, ona görə soruş.

### Bütün axın üçün

Mobil ekran, fərqli brauzer, zəif şəbəkə, klaviatura ilə istifadə, dil dəyişdirilməsi, ikinci cihazda eyni hesab.

## Çatışmayan imkan bug-dır?

Tələbdə varsa, **bug**. Tələbdə yoxdursa, amma istifadəçi ilişib qalırsa, **UX/tələb boşluğu** kimi yaz və severity-ni təsirə görə ver: qeydiyyatı tamamlaya bilmirsə, Low deyil. Keçid yolu olub-olmadığını da yoxla (məsələn, səhifəni yeniləmək axını başdan başladır).

Əvvəl test edilmiş məhsulda məlum tapıntıları istə. Onları təkrar "yeni" kimi təqdim etmə, retest et və eyni növ boşluğu digər ekranlarda axtar: nömrə dəyişmirsə, email, ad və parol necədir?

## Hesabat bölmələri

**Yoxlama xəritəsi**

| Ekran / addım | Element | Yoxlama | Nəticə | Tapıntı |
|---|---|---|---|---|

**Tapıntılar** - hər biri `bug.md` formatında.
