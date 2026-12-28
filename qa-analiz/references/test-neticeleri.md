# Test nəticələrinin analizi

## Ardıcıllıq

1. **Rəqəmləri yoxla:** ümumi = keçən + yıxılan + ötürülən + bloklanan. Uyğun gəlmirsə, bunu yaz. Faizi özün hesabla və məxrəci göstər: "icra olunanlardan" və "ümumidən" faizlər fərqli mənzərə yaradır.
2. **Yıxılmaları kök səbəbə görə qrupla:** eyni xəta mətni, stack trace, modul və ya vaxt. 40 yıxılan test tez-tez 3 problemdir.
3. **Hər qrupu təsnif et:**
   - **Məhsul xətası:** davranış gözləniləndən fərqlidir
   - **Test xətası:** köhnəlmiş selector, səhv assertion
   - **Mühit:** şəbəkə, baza, servis əlçatan deyil
   - **Flaky:** eyni kodda həm keçir, həm yıxılır. Bunu yalnız təkrar icra sübut edir, tək timeout yox.
   - **Naməlum:** sübut çatmır
4. **Ötürülən testlərə bax:** kritik axını yoxlayan skip olunmuş test yaşıl nəticənin arxasında gizlənən riskdir.
5. **Trend:** əvvəlki nəticə verilibsə, yeni yıxılanları köhnələrdən ayır.

## Hesabat bölmələri

**Nəticələr** - göstərici, say, faiz.

**Yıxılma qrupları**

| Qrup | Testlər | Təsnifat | Sübut | Severity | Növbəti addım |
|---|---|---|---|---|---|

**Release qərarı** (soruşulubsa və ya kontekst tələb edirsə)

- **Go:** əsas axınlar yoxlanılıb, açıq Critical və High yoxdur
- **Şərtli Go:** qalan risk məlumdur, şərtləri və məsul şəxsi yaz
- **No-Go:** açıq Critical var və ya əsas axın yoxlanılmayıb

Bu, tövsiyədir, son qərar komandanındır. Keçmə faizi tək başına əsas deyil: 98% keçib, ödəniş testi yıxılıbsa, nəticə No-Go ola bilər. Komandanın öz çıxış meyarları varsa, onları istifadə et.
