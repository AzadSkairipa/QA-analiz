# Test nəticələrinin analizi

## Ardıcıllıq

JUnit/XML hesabatını əl ilə sayma, skriptlə oxu: `python <skill-qovluğu>/scripts/yoxla.py junit hesabat.xml`. Testləri sayır, yıxılmaları xəta mətninə görə qruplaşdırır, ötürülənləri göstərir.

1. **Rəqəmləri yoxla:** ümumi = keçən + yıxılan + ötürülən + bloklanan. Uyğun gəlmirsə, bunu yaz. Faizi özün hesabla və məxrəci göstər: "icra olunanlardan" və "ümumidən" faizlər fərqli mənzərə yaradır.
2. **Yıxılmaları kök səbəbə görə qrupla:** eyni xəta mətni, stack trace, modul və ya vaxt. 40 yıxılan test tez-tez 3 problemdir.
3. **Hər qrupu təsnif et:**
   - **Məhsul xətası:** davranış gözləniləndən fərqlidir
   - **Test xətası:** köhnəlmiş selector, səhv assertion
   - **Mühit:** şəbəkə, baza, servis əlçatan deyil. Bu testlərin yoxladığı funksiya **yoxlanmamış** sayılır, "problem yoxdur" yox
   - **Flaky:** eyni kodda həm keçir, həm yıxılır. Bunu yalnız təkrar icra sübut edir, tək timeout yox.
   - **Naməlum:** sübut çatmır
4. **Ötürülən testlərə bax:** kritik axını yoxlayan skip olunmuş test yaşıl nəticənin arxasında gizlənən riskdir.
5. **"Keçdi"yə də şübhə et.** Baza işləməyən icrada keçən baza testi, 0 saniyəlik test, nəticəni yoxlamayan test yalançı yaşıl ola bilər.
6. **Zəncirvari yıxılma:** fərqli mətnli iki yıxılma bir səbəbdən ola bilər (baza yoxdur → sifariş yaranmır → düymə görünmür). Mətnə görə qruplaşdırandan sonra buna bax.
7. **Ötürülən test nə vaxtdan söndürülüb?** Tarixi varsa, günlə yaz.
8. **Nəticə çıxacaq versiyanındır?** Faylda versiya və tarix yoxdursa, bunu yaz.
9. **Trend:** əvvəlki nəticə verilibsə, yeni yıxılanları köhnələrdən ayır.

## Hesabat bölmələri

**Nəticələr** - göstərici, say, faiz.

**Yıxılma qrupları**

| Qrup | Testlər | Təsnifat | Sübut | Severity | Növbəti addım |
|---|---|---|---|---|---|

**Release üçün faktlar** (qərar soruşulubsa). Hər birinin yanında "indi yoxlanıb" və ya "deyilib" yaz:

- nə çıxır, hansı versiya, son versiyada qısa yoxlama keçib?
- açıq, düzəlib-yoxlanıb, düzəlib-yoxlanmayıb, təxirə salınıb problemlər;
- yoxlanmayan sahələr və hər birinin riski;
- data dəyişikliyi geri qaytarılır, canlı ayarlar və açarlar hazırdır;
- **geri dönüş yolu:** necə, neçə dəqiqəyə, sınanıb?
- release-dən sonra ilk saatlarda nəyə baxılacaq və kim baxacaq.

"Release edə bilərik?" qısa sualdır: qərar, saxlayan səbəblər və nəyin dəyişməli olduğu kifayətdir. Mühit və naməlum qruplara severity yazılmır.

**Release qərarı** (soruşulubsa və ya kontekst tələb edirsə)

- **Go:** əsas axınlar yoxlanılıb, açıq Critical və High yoxdur
- **Şərtli Go:** qalan risk məlumdur, şərtləri və məsul şəxsi yaz
- **No-Go:** açıq Critical var və ya əsas axın yoxlanılmayıb. Qərarı dəyişəcək addımları yaz (məsələn: mühiti düzəlt, 3 testi təkrar işlət, ödənişi əl ilə yoxla)

Bu, tövsiyədir, son qərar komandanındır. Keçmə faizi tək başına əsas deyil: 98% keçib, ödəniş testi yıxılıbsa, nəticə No-Go ola bilər. Komandanın öz çıxış meyarları varsa, onları istifadə et.
