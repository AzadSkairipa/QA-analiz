# Yoxlama kataloqu

İstənilən məhsul üçün başlanğıc test case-lər. Uyğun bölmələri seç, addımı və gözlənilən nəticəni məhsula uyğunlaşdır, məhsulun öz qaydalarını əlavə et.

**İcazə:** 🔍 = baxış, adətən heç nə dəyişmir. ✋ = data yaradır, dəyişir, göndərir və ya endirir, canlı mühitdə əvvəl icazə al.

**✋ bəndi bütöv buraxma.** Çoxunun göndərmədən yoxlanan hissəsi var: sahəyə səhv dəyər yazıb mesaja baxmaq, göz düyməsi, uzunluq həddi, düymənin nə vaxt aktivləşdiyi, linkin hara apardığı. Onu yoxla, statusa `qismen` yaz. Dayan, əgər yazmaq özü avtomatik saxlayırsa.

**Gözlənilən nəticə** ümumi peşəkar normadır, tələb deyil. Məhsul başqa cür işləyirsə, əvvəl tələbə və qərarlara bax, sonra bug, boşluq və ya sual kimi yaz.

**Priority** başlanğıc qiymətdir, məhsulun riskinə görə dəyiş.

| Bölmə | Mövzu |
|---|---|
| `GIR` | Qeydiyyat, giriş, sessiya |
| `HES` | Profil və hesab ayarları |
| `FRM` | Forma və sahələr |
| `CRD` | Yarat, dəyiş, sil |
| `SYH` | Siyahı, axtarış, filtr |
| `FYL` | Fayl yükləmə |
| `EKS` | Hesabat və ixrac |
| `MSJ` | E-poçt, SMS, bildiriş |
| `ROL` | Rol, komanda, icazə |
| `SBT` | Səbət və sifariş |
| `ODN` | Tarif, ödəniş, abunəlik (yalnız test mühiti) |
| `VAX` | Tarix və vaxt |
| `ASN` | Uzun və arxa planda gedən işlər |
| `INT` | Xarici sistemlərə qoşulma |
| `NAV` | Naviqasiya və ekran vəziyyətləri |
| `MOB` | Mobil |
| `UIX` | Düymə, yerləşmə, dizayn və rahatlıq |
| `AXN` | Uçdan-uca axınlar |

Rəqəm, API, AI, sürət, əlçatanlıq və təhlükəsizlik üçün ayrıca fayllar var.

## GIR: Qeydiyyat, giriş, sessiya

Qeydiyyatı yoxlayanda `HES` bölməsinə də bax: nömrə və e-poçtun sonradan dəyişməsi oradadır.

| ID | Pr. | İcazə | Test | Addım və məlumat | Gözlənilən nəticə |
|---|---|---|---|---|---|
| TC-GIR-01 | P0 | ✋ | Yeni qeydiyyat | Düzgün məlumat → təsdiq → ilk giriş | Hesab yaranır, istifadəçi növbəti addımı görür |
| TC-GIR-02 | P0 | ✋ | Səhv məlumatı düzəltmək | E-poçt və ya nömrəni səhv yaz, təsdiq ekranına keç | Geri qayıdıb düzəltmək olur, köhnə kod etibarsız olur |
| TC-GIR-03 | P0 | ✋ | Mövcud hesab | Qeydiyyatda olan ünvan, böyük hərf və boşluqla | İkinci hesab yaranmır, giriş və bərpa yolu göstərilir |
| TC-GIR-04 | P1 | ✋ | Təsdiq kodu | Səhv, köhnə, vaxtı bitmiş, təkrar istənilən kod | Yalnız son kod işləyir, gözləmə vaxtı və cəhd həddi görünür |
| TC-GIR-05 | P1 | ✋ | Yarımçıq qeydiyyat | Təsdiqdən əvvəl çıx, sonra eyni ünvanla qayıt | Davam etmək olur, ünvan "tutulmuş" qalmır |
| TC-GIR-06 | P0 | ✋ | Giriş | Düzgün, səhv parol, mövcud olmayan hesab | Mesaj hesabın olub-olmadığını açmır, cəhdlər məhdudlaşır |
| TC-GIR-07 | P0 | ✋ | Parolun bərpası | Linki iki dəfə aç, yeni link istə, köhnəsini yoxla | Link bir dəfəlik və müddətlidir, bərpadan sonra giriş işləyir |
| TC-GIR-08 | P1 | ✋ | Digər giriş üsulu | Google, Apple və ya telefonla açılmış hesabda parol təyin etmək, üsulu ayırmaq | İstifadəçi hesabsız qalmır |
| TC-GIR-09 | P0 | ✋ | Çıxış | Çıx, "geri" düyməsini bas, ikinci taba bax | Şəxsi data görünmür |
| TC-GIR-10 | P1 | ✋ | Sessiyanın bitməsi | Forma doludur, sessiya bitir | Məlumat itmir və ya əvvəlcədən xəbərdarlıq çıxır, girişdən sonra həmin yerə qayıdır |
| TC-GIR-11 | P1 | ✋ | Ünvanın formatı | Giriş və parol bərpasında `ad`, `ad@`, `ad@domen` | Səhv dərhal sahənin yanında yazılır |
| TC-GIR-12 | P0 | 🔍 | Parol sahəsi | Yazarkən, səhvdən sonra, səhifənin mətnində | Parol və ipucu açıq görünmür |
| TC-GIR-13 | P0 | 🔍 | Parolun göz düyməsi | Qeydiyyat, giriş, bərpa və dəyişmədə hər parol sahəsinə `Test1234` yaz, gözə bas, yenə bas | Birinci klikdə `Test1234` oxunur, ikincidə gizlənir. Yalnız ikonun dəyişməsi keçmir. Göz yoxdursa, boşluqdur |
| TC-GIR-14 | P1 | 🔍 | Göz düyməsinin yan təsiri | Gözə 3 dəfə bas, yazmağa davam et, ikinci sahəyə bax, telefonda və klaviatura ilə təkrarla | Dəyər dəyişmir, forma göndərilmir, digər sahə səhvən açılmır, uzun parol gözün altına girmir |

## HES: Profil və hesab ayarları

| ID | Pr. | İcazə | Test | Addım və məlumat | Gözlənilən nəticə |
|---|---|---|---|---|---|
| TC-HES-01 | P0 | ✋ | Telefon və e-poçtu dəyişmək | Dəyiş → təsdiqlə → yenilə → çıx və gir | Yeni məlumat qalır, giriş və bildiriş yeni ünvana keçir |
| TC-HES-02 | P0 | ✋ | Köhnə ünvana çıxış yoxdur | Köhnə nömrəyə gələn kodu ala bilmirsən | Başqa təsdiq yolu var |
| TC-HES-03 | P1 | ✋ | Başqa hesabda olan ünvan | İkinci test hesabının ünvanını yaz | Dəyişmir, səbəb yazılır, digər hesab haqqında məlumat verilmir |
| TC-HES-04 | P1 | ✋ | Xəbərdarlıq | Ünvan və ya parol dəyişdi | Köhnə ünvana bildiriş gəlir |
| TC-HES-05 | P1 | ✋ | Ad və şəkil | Uzun ad, ə/ı/İ, böyük fayl, silmək | Digər ekran və sənədlərdə də yenilənir |
| TC-HES-06 | P0 | ✋ | Parolu dəyişmək | Səhv cari parol, zəif parol, düzgün hal → çıx → yeni və köhnə parolla gir | Yalnız yeni parol işləyir, hər səhvin öz mesajı var, digər sessiyaların taleyi aydındır |
| TC-HES-07 | P1 | 🔍 | Aktiv cihazlar | Siyahıya bax | Cihaz və vaxt düzgündür, yalnız biri "cari"dir |
| TC-HES-08 | P0 | ✋ | Köhnə hesab | Ən köhnə hesabda eyni dəyişiklikləri et | Təzə hesabla eyni nəticə |
| TC-HES-09 | P0 | 🔍 | Hesabı silmək | Pəncərəni aç, TƏSDİQLƏMƏ | Nəyin silinəcəyi, müddət və bərpa yolu yazılır |
| TC-HES-10 | P0 | 🔍 | Öz məlumatı | Menyu, profil, sənədlərdə ad və ünvan | Məhz bu istifadəçinin məlumatıdır, ad və soyad yerini dəyişmir |

## FRM: Forma və sahələr

| ID | Pr. | İcazə | Test | Addım və məlumat | Gözlənilən nəticə |
|---|---|---|---|---|---|
| TC-FRM-01 | P0 | ✋ | Məcburi sahələr | Boş, yalnız boşluq | Səhv sahənin yanında yazılır, düymənin niyə passiv olduğu aydındır |
| TC-FRM-02 | P1 | ✋ | Uzunluq həddi | min-1, min, max, max+1 | Hədd əvvəlcədən görünür, mətn səssiz kəsilmir |
| TC-FRM-03 | P1 | ✋ | Hərflər | ə, ı, İ, ğ, kiril, ərəb, emoji, apostrof | Saxlanır, tapılır, ixracda düzgündür |
| TC-FRM-04 | P1 | ✋ | Rəqəm və pul | 0, mənfi, 1,5 və 1.5, çox böyük | Qayda aydındır, yuvarlaqlaşdırma düzgündür |
| TC-FRM-05 | P1 | ✋ | Kopyala-yapışdır və avtomatik doldurma | Boşluqlu dəyər, brauzerin doldurması | Yazılmış kimi qəbul olunur |
| TC-FRM-06 | P0 | ✋ | Səhvdən sonra | Bir sahəni səhv yaz, göndər | Digər sahələr boşalmır |
| TC-FRM-07 | P0 | ✋ | İkiqat göndəriş | İki ayrı klik, arası 50–150 ms, yavaş şəbəkədə də. Enter + klik. Avtomatik `dblclick` xətanı gizlədə bilər | Bir qeyd yaranır |
| TC-FRM-08 | P1 | ✋ | Yarımçıq çıxış | Yaz, bağla, geri qayıt | Qaralama və ya xəbərdarlıq var |
| TC-FRM-09 | P1 | ✋ | Asılı sahələr | Seçimi dəyiş, sonra geri qaytar | Gizlənən sahənin köhnə dəyəri göndərilmir |
| TC-FRM-10 | P2 | 🔍 | Klaviatura | Tab, Enter, Esc | Ardıcıllıq məntiqlidir |
| TC-FRM-11 | P0 | ✋ | Sahələrin uyğunluğu | Hər sahəyə fərqli dəyər yaz, saxla, yenidən aç | Hər dəyər öz sahəsindədir. Ad, nümunə mətn və seçim siyahısı sahəyə uyğundur (ölkə / rayon qarışmır) |
| TC-FRM-12 | P0 | ✋ | Uğur mesajı | Şəbəkəni yavaşlat və ya kəs, saxla | Uğur mesajı yalnız server təsdiqləyəndən sonra çıxır, uğursuz olanda dəyişiklik geri qayıdır |

## CRD: Yarat, dəyiş, sil

| ID | Pr. | İcazə | Test | Addım və məlumat | Gözlənilən nəticə |
|---|---|---|---|---|---|
| TC-CRD-01 | P0 | ✋ | Yaratmaq | Bir qeyd yarat | Siyahıda, axtarışda, hesabatda görünür |
| TC-CRD-02 | P0 | ✋ | İkinci və üçüncü | Ardıcıl 3 qeyd | Hamısı yaranır, əvvəlkinin məlumatı qalmır |
| TC-CRD-03 | P0 | ✋ | Dəyişmək | Bir sahəni dəyiş, saxla, yenidən aç | Yalnız həmin sahə dəyişir, digər ekranlarda da |
| TC-CRD-04 | P0 | ✋ | Silmək | Asılı qeydi olan elementi sil | Asılılıq göstərilir, təsdiq istənilir |
| TC-CRD-05 | P1 | ✋ | Bərpa etmək | Səhvən silinəni qaytarmaq | Yol var və ya geri dönməz olduğu əvvəlcədən yazılır |
| TC-CRD-06 | P1 | ✋ | Dublikat | Eyni ad, böyük hərflə, boşluqla | Qayda aydındır |
| TC-CRD-07 | P1 | ✋ | İki tab | Eyni qeydi iki tabda dəyiş | Biri digərini səssiz silmir |
| TC-CRD-08 | P1 | ✋ | Köhnə qeyd | Ən köhnə qeydi aç və saxla | Açılır, məlumat itmir |
| TC-CRD-09 | P1 | ✋ | Limit | Son icazəli və bir artıq | Əvvəlcədən bildirilir |
| TC-CRD-10 | P2 | 🔍 | Tarixçə | Kim, nə vaxt dəyişib | Vacib obyektlərdə görünür |

## SYH: Siyahı, axtarış, filtr

| ID | Pr. | İcazə | Test | Addım və məlumat | Gözlənilən nəticə |
|---|---|---|---|---|---|
| TC-SYH-01 | P0 | 🔍 | Filtr | Hər filtr ayrıca və birlikdə | Say və siyahı birlikdə dəyişir |
| TC-SYH-02 | P0 | 🔍 | Axtarış | Tam, qismən, səhv yazılış, ə/e, böyük və kiçik hərf (`STUDIO` / `studio`, I / ı / İ / i) | Qayda aydındır, hərflər düzgün tapılır |
| TC-SYH-03 | P1 | 🔍 | Boş nəticə | Uyğun olmayan şərt | Səbəb və filtri təmizləmək yolu |
| TC-SYH-04 | P0 | 🔍 | Səhifələmə | Bütün səhifələrdəki qeydləri say, ümumi sayla tutuşdur | Təkrar və itən qeyd yoxdur |
| TC-SYH-05 | P1 | 🔍 | Sıralama | Rəqəm, tarix, ad (ə, ş) | Rəqəm mətn kimi sıralanmır |
| TC-SYH-06 | P1 | 🔍 | Vəziyyəti saxlamaq | Detala keç, geri qayıt, linki paylaş | Filtr və səhifə qalır |
| TC-SYH-07 | P1 | ✋ | Toplu əməliyyat | Bir neçəsini seç, səhifəni dəyiş | Neçə qeydə təsir edəcəyi yazılır |
| TC-SYH-08 | P2 | 🔍 | Böyük siyahı | Ən çox datası olan hesab | Donmur, say dəqiqdir |
| TC-SYH-09 | P1 | 🔍 | Sürətli axtarış | Tez-tez yaz və sil, yavaş şəbəkədə | Nəticə son yazılan sözə aiddir, köhnə cavab onu əvəz etmir |
| TC-SYH-10 | P0 | 🔍 | Nasazlıq boş nəticə kimi görünmür | Brauzerdə yalnız data sorğusunu blokla (DevTools → Network → Block request URL), səhifəni yenilə | "Yüklənmədi, yenidən cəhd et" yazılır. "Nəticə yoxdur", 0 və ya "yaradın" yazılmır |

## FYL: Fayl yükləmə

| ID | Pr. | İcazə | Test | Addım və məlumat | Gözlənilən nəticə |
|---|---|---|---|---|---|
| TC-FYL-01 | P0 | ✋ | Düzgün fayl | İcazəli hər format | Yüklənir, açılır, düzgün göstərilir |
| TC-FYL-02 | P1 | ✋ | Hədd | Maksimum, bir az böyük, 0 bayt | Hədd əvvəlcədən yazılır, səbəb aydındır |
| TC-FYL-03 | P0 | ✋ | Səhv format | Uzantısı dəyişdirilmiş zərərsiz fayl | Rədd olunur |
| TC-FYL-04 | P1 | ✋ | Ad | ə/ş, boşluq, çox uzun, eyni ad | Fayl itmir, digərinin üstünə yazılmır |
| TC-FYL-05 | P1 | ✋ | Kəsilmə | Yükləmə zamanı ləğv et, şəbəkəni kəs | Yarımçıq qeyd qalmır, təkrar cəhd olur |
| TC-FYL-06 | P1 | ✋ | Əvəz etmək və silmək | Yüklə → əvəz et → sil | Köhnəsi görünmür |
| TC-FYL-07 | P1 | ✋ | Toplu idxal | Düzgün, səhv, təkrar, boş sətir | Hər sətrin nəticəsi yazılır, nümunə fayl var |

## EKS: Hesabat və ixrac

| ID | Pr. | İcazə | Test | Addım və məlumat | Gözlənilən nəticə |
|---|---|---|---|---|---|
| TC-EKS-01 | P0 | ✋ | Real format | Hər format, `yoxla.py fayl` | Seçilən formatla eynidir, açılır |
| TC-EKS-02 | P0 | ✋ | Rəqəmlər | Fayl, ekran, eyni filtr | Say və cəm eynidir, sətir kəsilmir |
| TC-EKS-03 | P1 | ✋ | Hərf və format | Excel-də aç: ə, tarix, pul, uzun nömrə | Pozulmur, nömrə 1E+11 olmur |
| TC-EKS-04 | P1 | ✋ | Boş və böyük dövr | 0 qeyd, ən uzun dövr | İzah və ya gedişat var |
| TC-EKS-05 | P1 | ✋ | Köhnə hesabat | Tarixçədən bir ay əvvəlkini endir | Öz dövrünün datasıdır |
| TC-EKS-06 | P1 | ✋ | Başqasına göndərmək | Razılığı olan xarici ünvan | Çatır, açılır, giriş tələbi aydındır |
| TC-EKS-07 | P2 | ✋ | Fayl adı və dil | Endirilən fayla bax | Anlaşılan ad, interfeysin dili |
| TC-EKS-08 | P0 | ✋ | Rəsmi sənəd | Qaimə, müqavilə, arayış: hər sahəni mənbə ilə tutuşdur | Ad, ünvan, tarix, məbləğ və nömrə daxil edilənlə eynidir |

## MSJ: E-poçt, SMS, bildiriş

| ID | Pr. | İcazə | Test | Addım və məlumat | Gözlənilən nəticə |
|---|---|---|---|---|---|
| TC-MSJ-01 | P0 | ✋ | Başqasına çatma | Razılığı olan xarici ünvan, fərqli poçt xidmətləri | Gələnlər qutusuna düşür |
| TC-MSJ-02 | P0 | ✋ | Düzgün alıcı və məzmun | Mövzu, ad, hər link | Düzgün adam, düzgün dil, linklər işləyir |
| TC-MSJ-03 | P0 | ✋ | Texniki etibar | Alınan məktubun başlığı | spf, dkim, dmarc "pass" |
| TC-MSJ-04 | P0 | ✋ | Çatmayan ünvan | Mövcud olmayan ünvan | "Çatdırıldı" yazılmır, səbəb görünür |
| TC-MSJ-05 | P0 | ✋ | İmtina | İmtina linki, sonra yeni göndəriş | Girişsiz işləyir, bir daha gəlmir |
| TC-MSJ-06 | P1 | ✋ | Təkrar | Eyni hadisə iki dəfə | Dublikat gəlmir və ya qayda yazılır |
| TC-MSJ-07 | P1 | ✋ | Kanalı dəyişmək | E-poçt → SMS, yeni nömrə | Köhnə kanala artıq getmir |
| TC-MSJ-08 | P1 | ✋ | Söndürmək | Bir növü söndür | Yalnız o dayanır, vacib təhlükəsizlik bildirişi qalır |
| TC-MSJ-09 | P1 | ✋ | Görünüş | Telefon, masaüstü, qaranlıq rejim, şəkilsiz | Oxunur |
| TC-MSJ-10 | P1 | ✋ | Cavab | Məktuba cavab yaz | İtmir və ya cavab olunmadığı yazılır |
| TC-MSJ-11 | P0 | ✋ | SMS kodu | Fərqli operatorların öz nömrələri, gəlmə vaxtını ölç | Gəlir, gecikəndə istifadəçi nə edəcəyini görür |
| TC-MSJ-12 | P0 | ✋ | SMS həddi | Yeni kodu ardıcıl istə | Gözləmə və gündəlik hədd var, yad nömrəyə saysız SMS göndərmək olmur |
| TC-MSJ-13 | P1 | 🔍 | Köhnə xəbərdarlıq | Bir neçə gün əvvəlki bildirişlərə bax | "Yeni" və "bu gün" kimi görünmür, mətndəki "son 6 saatda" tarixlə əvəz olunur, təkrar yoxdur |

## ROL: Rol, komanda, icazə

| ID | Pr. | İcazə | Test | Addım və məlumat | Gözlənilən nəticə |
|---|---|---|---|---|---|
| TC-ROL-01 | P0 | ✋ | Dəvət | Razılığı olan xarici ünvan | Çatır, qəbuldan sonra düzgün icazə |
| TC-ROL-02 | P0 | ✋ | İcazə sərhədi | Hər rol × hər əməliyyat, menyu və birbaşa link | İcazəsiz əməliyyat hər iki yolla bağlıdır |
| TC-ROL-03 | P0 | ✋ | Data sərhədi | İki öz test hesabı | Biri digərinin datasını axtarış, ixrac və linklə görmür |
| TC-ROL-04 | P1 | ✋ | İcazəni götürmək | İstifadəçi içəridə olarkən | Növbəti əməliyyatda qüvvəyə minir |
| TC-ROL-05 | P0 | ✋ | Üzvü çıxarmaq | Datası olan üzv | Girişi bağlanır, yaratdıqları qalır |
| TC-ROL-06 | P1 | ✋ | Dəvəti ləğv etmək | Ləğv et, köhnə linki aç | İşləmir, yenidən göndərmək olur |
| TC-ROL-07 | P1 | 🔍 | Sahibi dəyişmək | Sahib gedəndə | Yol var, son sahib təsadüfən silinmir |

## SBT: Səbət və sifariş

| ID | Pr. | İcazə | Test | Addım və məlumat | Gözlənilən nəticə |
|---|---|---|---|---|---|
| TC-SBT-01 | P0 | ✋ | Səbətə atmaq | Siyahıdan və məhsul səhifəsindən | Düzgün məhsul, say və qiymət |
| TC-SBT-02 | P0 | ✋ | Sayı dəyişmək | +, −, əl ilə: 0, mənfi, 1,5, 999 | Cəm dərhal yenilənir, mümkün olmayan say qəbul olunmur |
| TC-SBT-03 | P0 | ✋ | Cəm | 2–3 məhsul, fərqli say, endirim, çatdırılma | Sətirlərin cəmi = yekun, hər addımda eyni |
| TC-SBT-04 | P0 | ✋ | Stokda olmayan | Bitmiş məhsul, səbətdə ikən bitən | Almaq olmur, səbəb yazılır |
| TC-SBT-05 | P1 | ✋ | Silmək və qayıtmaq | Məhsulu sil, səhifəni yenilə, çıx və gir | Səbət düzgün qalır, səhvən silinəni qaytarmaq asandır |
| TC-SBT-06 | P0 | ✋ | Rəsmiləşdirmə | Hər ödəniş üsulu və çatdırılma növü | Yalnız seçilənə aid sahələr çıxır, hamısı işləyir |
| TC-SBT-07 | P0 | ✋ | Sifarişdən sonra | Təsdiq, məktub, sifarişlərim | Nömrə, məhsul, ünvan və məbləğ hər yerdə eynidir |
| TC-SBT-08 | P1 | ✋ | Qiymət dəyişəndə | Səbətdə ikən qiymət dəyişir | İstifadəçi ödənişdən əvvəl xəbərdar olunur |
| TC-SBT-09 | P1 | ✋ | Dəyişmək və ləğv | Göndərilməmiş sifariş | Yol var, pulun qayıtma müddəti yazılır |

## ODN: Tarif, ödəniş, abunəlik (yalnız test mühiti)

| ID | Pr. | İcazə | Test | Addım və məlumat | Gözlənilən nəticə |
|---|---|---|---|---|---|
| TC-ODN-01 | P0 | ✋ | Uğurlu ödəniş | Rəsmi test kartı | Bir dəfə tutulur, xidmət açılır, qəbz gəlir |
| TC-ODN-02 | P0 | ✋ | Uğursuz ödəniş | Rədd, təsdiq tələb edən, vaxtı bitmiş test kartı | Səbəb yazılır, səbət itmir, təkrar cəhd olur |
| TC-ODN-03 | P0 | ✋ | İkiqat klik və yeniləmə | Ödə düyməsi, geri, yenilə | Pul iki dəfə tutulmur |
| TC-ODN-04 | P0 | ✋ | Kəsilmə | Ödənişdən sonra səhifəni bağla | Status sonradan düzgün görünür |
| TC-ODN-05 | P0 | 🔍 | Qiymət | Sayt, səbət, qaimə, vergi, valyuta | Hamısında eynidir, əlavə xərc əvvəlcədən görünür |
| TC-ODN-06 | P1 | ✋ | Endirim | Düzgün, bitmiş, təkrar, limitli kod | Qayda aydındır, bir dəfə tətbiq olunur |
| TC-ODN-07 | P1 | ✋ | Paketi dəyişmək | Yuxarı, aşağı, dövrün ortası | Fərq və tarix əvvəlcədən yazılır |
| TC-ODN-08 | P0 | ✋ | Ləğv və geri qaytarma | Abunəliyi ləğv et | Yol tapılır, son tarix və datanın taleyi yazılır |
| TC-ODN-09 | P1 | 🔍 | Bitmə | Sınaq və ya paket bitir | Əvvəlcədən xəbərdarlıq, data itmir |

## VAX: Tarix və vaxt

| ID | Pr. | İcazə | Test | Addım və məlumat | Gözlənilən nəticə |
|---|---|---|---|---|---|
| TC-VAX-01 | P0 | 🔍 | Saat qurşağı | Eyni hadisə: siyahı, detal, ixrac, məktub | Eyni vaxt |
| TC-VAX-02 | P1 | ✋ | Gün sərhədi | 23:59, 00:00, server gecəsi | Düzgün günə düşür |
| TC-VAX-03 | P1 | 🔍 | Dövr | "Son 7 gün", başlanğıc = son, tərs aralıq | Daxil olan günlər yazılır, tərs aralıq rədd olunur |
| TC-VAX-04 | P1 | ✋ | Xüsusi tarixlər | 29 fevral, ayın 31-i, il sonu | Səhv olmur |
| TC-VAX-05 | P1 | 🔍 | Gələcək və köhnə | Mənbədən gələn tarix | Gələcək tarix görünmür |
| TC-VAX-06 | P2 | 🔍 | Format | 10.11.2026 | Gün və ay qarışmır |
| TC-VAX-07 | P0 | 🔍 | Vaxt və sıra | Fərqli mənbədən 5 qeydin vaxtını orijinalı ilə tutuşdur, siyahının sırasına bax | Vaxt orijinalla eynidir, sıra vaxta uyğundur, yeni qeyd saatlarla gecikmir |

## ASN: Uzun və arxa planda gedən işlər

| ID | Pr. | İcazə | Test | Addım və məlumat | Gözlənilən nəticə |
|---|---|---|---|---|---|
| TC-ASN-01 | P0 | ✋ | Gedişat | Uzun iş başlat | Gedişat, bitmə və uğursuzluq görünür |
| TC-ASN-02 | P0 | ✋ | Səhifəni bağlamaq | Bağla, sonra qayıt | İş davam edir, nəticə tapılır |
| TC-ASN-03 | P1 | ✋ | Uğursuzluq | İşi səhv məlumatla başlat | Səbəb və təkrar cəhd var, "gözləyir"də qalmır |
| TC-ASN-04 | P1 | ✋ | Ləğv | Yarıda dayandır | Yarımçıq nəticə tam kimi görünmür |
| TC-ASN-05 | P1 | ✋ | Paralel | Eyni işi iki dəfə başlat | İkiqat nəticə yaranmır |
| TC-ASN-06 | P1 | 🔍 | Canlı yenilənmə | Səhifəni uzun müddət açıq saxla, şəbəkəni kəs və qaytar | Status yenilənir, köhnə məlumat canlı kimi görünmür |

## INT: Xarici sistemlərə qoşulma

| ID | Pr. | İcazə | Test | Addım və məlumat | Gözlənilən nəticə |
|---|---|---|---|---|---|
| TC-INT-01 | P0 | ✋ | Qoşmaq və ayırmaq | Qoş → işlət → ayır → yenidən qoş | Hər addım işləyir, köhnə data qayda ilə qalır |
| TC-INT-02 | P0 | ✋ | İcazənin bitməsi | Xarici tərəfdə icazəni ləğv et | İstifadəçi xəbərdar olunur, səssiz dayanmır |
| TC-INT-03 | P1 | ✋ | Xarici xəta | Servis işləmir və ya gecikir | Əsas iş dayanmır, səbəb görünür |
| TC-INT-04 | P1 | ✋ | İki tərəfin uyğunluğu | Bir tərəfdə dəyiş | Digərində düzgün və bir dəfə dəyişir |
| TC-INT-05 | P1 | ✋ | Başqa hesab | Səhv hesab qoşulub | Hansı hesabın qoşulduğu görünür, dəyişmək olur |

## NAV: Naviqasiya və ekran vəziyyətləri

| ID | Pr. | İcazə | Test | Addım və məlumat | Gözlənilən nəticə |
|---|---|---|---|---|---|
| TC-NAV-01 | P0 | 🔍 | Bütün linklər | Menyu, altlıq, düymə, məktub linkləri | 404 və ölü link yoxdur |
| TC-NAV-02 | P0 | 🔍 | Boş vəziyyət | Yeni hesab | Nə etmək lazım olduğu yazılır |
| TC-NAV-03 | P0 | 🔍 | Xəta vəziyyəti | Səhv link, kəsilən şəbəkə | Səbəb, çıxış yolu, təkrar cəhd |
| TC-NAV-04 | P1 | ✋ | Çoxaddımlı proses | Hər addımda geri, yenilə, brauzerin "geri" düyməsi | Seçimlər qalır, addım atlanmır |
| TC-NAV-05 | P1 | 🔍 | Birbaşa link | Girişsiz və başqa rolla aç | Girişdən sonra həmin səhifə açılır |
| TC-NAV-06 | P1 | 🔍 | Baxışın izi | Səhifəni aç və bağla | Özü qeyd və ya qaralama yaratmır |
| TC-NAV-07 | P1 | 🔍 | Vədlər | Qiymət, kömək, FAQ, reklam cümlələri | Məhsulda həqiqətən var |
| TC-NAV-08 | P2 | 🔍 | Mətnlər | Bütün ekranlar | Yazı xətası, qarışıq dil və termin yoxdur |
| TC-NAV-09 | P1 | 🔍 | Şəkil və ikonlar | Bütün ekranlar, boş data ilə də | Sınıq şəkil, `undefined`, `null`, xam işarə (`**`, `&quot;`) və ya şablon mətni yoxdur |
| TC-NAV-10 | P1 | 🔍 | Üst-üstə düşmə | Düymələr, uzun mətn, dar ekran | Heç bir düymə digərinin altında qalmır, mətni tam oxunur |
| TC-NAV-11 | P0 | 🔍 | Linkin ünvanı | Hər menyu linkinə bas, açılan səhifəni adla tutuşdur | Link yazdığı yerə aparır |
| TC-NAV-12 | P0 | 🔍 | Kontakt ünvanları | Saytdakı hər e-poçt: domen var və poçt qəbul edir (`nslookup -type=MX domen`), telefon və sosial linklər | Hamısı işləyir və bu şirkətə məxsusdur |
| TC-NAV-13 | P1 | 🔍 | Xəta kodu | Hər bölmədə olmayan ünvan | 404 qaytarır, ekranda aydın mesaj var |
| TC-NAV-14 | P1 | 🔍 | İstifadəçi məzmunu | Profil, şərh, ad: açıq görünən mətnlər | Söyüş və şəxsi məlumat üçün qayda var, şikayət etmək olur |
| TC-NAV-15 | P1 | 🔍 | Qaranlıq və işıqlı rejim | Əsas ekranları hər iki rejimdə aç: tab, sahə, düymə, pəncərə, qrafik | Bütün yazılar oxunur, ağ fonda açıq yazı qalmır |
| TC-NAV-16 | P1 | 🔍 | Tərcümə, ölkə adı və bayraq | Hər dildə ana səhifəni aç, ölkə siyahısına bax | Söz əvəzinə açar (`nav_title`) və `<b>` görünmür, ad və bayraq ölkəyə uyğundur |

## MOB: Mobil

| ID | Pr. | İcazə | Test | Addım və məlumat | Gözlənilən nəticə |
|---|---|---|---|---|---|
| TC-MOB-01 | P0 | 🔍 | Əsas axın | 360 px, bir əllə | Hər addım tamamlanır, düymələr görünür |
| TC-MOB-02 | P1 | 🔍 | Klaviatura | Hər sahəyə toxun | Düzgün klaviatura açılır, düymə örtülmür |
| TC-MOB-03 | P1 | 🔍 | Cədvəl və qrafik | Geniş cədvəl | Oxunur, sürüşdürmək olur |
| TC-MOB-04 | P1 | ✋ | Kəsilmə | Zəng, digər tətbiq, şəbəkə dəyişməsi | Məlumat qalır |
| TC-MOB-05 | P1 | ✋ | Tətbiq icazələri | Kamera, bildiriş: rədd et | İzah var, sonradan açmaq olur |
| TC-MOB-06 | P2 | ✋ | Tətbiqin yenilənməsi | Köhnə versiyadan yeniyə | Giriş və data qalır |

## UIX: Düymə, yerləşmə, dizayn və rahatlıq

Metod, element cədvəli və göz düyməsinin tam siyahısı `ui-ux.md` faylındadır. Ölçü bəndlərini `scripts/ui_olcu.js` ilə başla, nəticəni gözlə təsdiqlə. Bəndləri 360 və 1366 px-də keç.

| ID | Pr. | İcazə | Test | Addım və məlumat | Gözlənilən nəticə |
|---|---|---|---|---|---|
| TC-UIX-01 | P0 | 🔍 | Hər element işləyir | Hər düymə, ikon, tab, açar: əvvəl nə vəd etdiyini yaz, sonra bas. Yaradan, göndərən və silən düymə icazə ilə | Vəd olunan nəticə görünür. Yalnız ikonun və ya rəngin dəyişməsi nəticə sayılmır |
| TC-UIX-02 | P0 | 🔍 | Əks hərəkət | Göstər / gizlət, aç / bağla, seç / ləğv et, 3 dəfə ardıcıl | Əvvəlki vəziyyət tam qayıdır, ikon vəziyyətlə eynidir |
| TC-UIX-03 | P1 | 🔍 | Olmayan element | Ekranı `ui-ux.md`, bölmə 3-dəki cədvəllə tutuşdur | Parolda göz, axtarışda təmizləmək, pəncərədə bağlamaq, filtrdə sıfırlamaq var |
| TC-UIX-04 | P1 | 🔍 | Klik sahəsi | İkonun ortasına, kənarına və yazısına bas, telefonda da | Hamısı eyni işi görür |
| TC-UIX-05 | P0 | 🔍 | Örtülən düymə | Sürüşdür, kuki paneli, çat düyməsi, klaviatura və menyu açıq | Heç bir düymə başqa elementin altında qalmır |
| TC-UIX-06 | P1 | 🔍 | Əsas düymənin yeri | Ekranı aç, 1366×768 və 360 px | Əsas düymə bir baxışda seçilir, aid olduğu sahənin yanında və axının sonundadır |
| TC-UIX-07 | P1 | 🔍 | Sağ, sol, orta | Eyni düyməni bütün səhifə və pəncərələrdə tutuşdur | Yeri, sırası və adı hər yerdə eynidir, ortada durursa, səbəbi var |
| TC-UIX-08 | P0 | 🔍 | Təhlükəli düymə | "Sil", "Ləğv et", "Dayandır" düymələrinin yeri, rəngi, təsdiqi. TƏSDİQLƏMƏ | Əsas düymədən ayrıdır, fərqlənir, təsdiq və ya geri qaytarmaq var |
| TC-UIX-09 | P1 | 🔍 | Ölçü və məsafə | `ui_olcu.js`: `kicik_24px`, `cox_yaxin`, `ust_uste_dusen` | Hədəf ən azı 24 px, qonşu düymə səhvən basılmır |
| TC-UIX-10 | P1 | 🔍 | Düzülüş | `ui_olcu.js`: `sahe_xetti_pozulub`, `eyni_setirde_ferqli` | Sahə, yazı və düymələr bir xəttə oturur, hündürlükləri eynidir |
| TC-UIX-11 | P1 | 🔍 | Mətn düyməyə sığır | Ən uzun dil, ən uzun real dəyər, 200% böyütmə | Mətn kəsilmir, düymədən çıxmır, mənası itmir |
| TC-UIX-12 | P1 | 🔍 | Ad və iş uyğundur | Hər düymənin adını nəticəsi ilə tutuşdur | Düymə etdiyi işi deyir, "OK" və "Bəli" əvəzinə feil yazılır |
| TC-UIX-13 | P1 | 🔍 | İkonun mənası | Yazısı olmayan hər ikon | Mənası aydındır və ya izahı var, eyni ikon iki iş görmür |
| TC-UIX-14 | P1 | 🔍 | Düymənin vəziyyətləri | Üstünə gəl, bas, Tab ilə keç, passiv və yüklənən hal | Hər vəziyyət fərqlənir, passivin səbəbi yazılır, fokus görünür |
| TC-UIX-15 | P1 | 🔍 | Kliklənən görünüş | Link, kart, başlıq, adi mətn | Kliklənən kliklənən kimi görünür, kliklənməyən yox. Klaviatura ilə də çatılır |
| TC-UIX-16 | P1 | 🔍 | Mesajın yeri | Səhv dəyər yaz, sonra düzəlt | Mesaj sahənin yanındadır, səbəbi deyir, düzələndə itir |
| TC-UIX-17 | P2 | 🔍 | Ardıcıl üslub | Eyni işi görən düymələr, başlıqlar, kartlar (`eyni_ad_ferqli_uslub`) | Rəng, ölçü, künc və şrift eynidir |
| TC-UIX-18 | P1 | 🔍 | 5 saniyə baxışı | Ekranı aç, 5 saniyəyə bağla | Bura haradır, nə etmək olar və əsas düymə hansıdır, aydındır |
| TC-UIX-19 | P0 | ✋ | Əsas işin yolu | Ən vacib işi başdan-sona gör: klik, ekran, sahə və geri qayıtmanı say | Kömək olmadan alınır, çıxarıla bilən addım yoxdur |
| TC-UIX-20 | P2 | 🔍 | Blokun faydası | Hər blok üçün: hansı suala cavab verir, kimə lazımdır | Cavabı olmayan blok təklif kimi yazılır |
| TC-UIX-21 | P1 | 🔍 | Pəncərə | X, Esc, kənara klik, kiçik ekran | Bağlanır, yazılan mətn xəbərdarlıqsız itmir, düymələr görünür |
| TC-UIX-22 | P2 | 🔍 | Sıçrayış | Səhifəni yavaş şəbəkədə aç | Yükləndikcə düymə yerini dəyişmir |

## AXN: Uçdan-uca axınlar

| ID | Pr. | İcazə | Test | Addım və məlumat | Gözlənilən nəticə |
|---|---|---|---|---|---|
| TC-AXN-01 | P0 | ✋ | Yeni istifadəçi | Qeydiyyatdan ilk faydalı nəticəyə qədər | Kənardan kömək olmadan alınır, vaxtı yazılır |
| TC-AXN-02 | P0 | ✋ | Bir obyektin həyatı | Yarat → işlət → dəyiş → paylaş → sil | Hər ekranda uyğun görünür |
| TC-AXN-03 | P0 | ✋ | İki tərəfli proses | Göndərən və alan, təsdiqləyən və istəyən | Hər iki tərəf düzgün status görür |
| TC-AXN-04 | P1 | ✋ | Qayıdan istifadəçi | Uzun fasilədən sonra giriş, köhnə data | İşi davam etdirir |
| TC-AXN-05 | P1 | ✋ | Dəvətli istifadəçi | Dəvətdən ilk işə qədər | İcazəsi çatmayan yerdə səbəb görünür |
| TC-AXN-06 | P1 | 🔍 | Kömək almaq | Dəstək yolunu tap | Kontakt işləyir, cavab müddəti yazılır |
