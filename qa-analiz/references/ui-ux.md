# UI/UX analizi

İki sual var: **element işləyir?** və **adam onu tapır, başa düşür, rahat işlədir?** Birincisi bug-dır, ikincisi çox vaxt gözlə görünür, amma heç kim yazmır. Hər ikisinə bax.

**Əsas qayda: elementin ekranda olması onun işləməsi demək deyil.** Göz ikonu parol sahəsinin yanındadır, basanda reaksiya da verir, amma parol görünmür. Ona görə hər elementə bas və **vəd etdiyi nəticəni** gör. "İkon var" sübut deyil, "basdım, `Test1234` göründü, yenə basdım, gizləndi" sübutdur.

## 1. Ardıcıllıq

1. **Əsas işi yaz:** bu ekrana adam niyə gəlir? Bir cümlə. Qalan hər şey buna görə qiymətləndirilir.
2. **5 saniyə baxışı:** ekranı aç, 5 saniyəyə nə gördüyünü yaz: bura haradır, nə etmək olar, əsas düymə hansıdır.
3. **Ölç:** `scripts/ui_olcu.js` mətnini brauzerdə işlət. Kiçik, örtülü, adsız, kəsilən, zəif kontrastlı elementləri və sıra xətalarını göstərir, klik etmir. Hər ekran ölçüsündə, hər iki rəng rejimində, pəncərə və menyu açıqkən təkrarla. Nəticə namizəddir, gözlə təsdiqlə. Brauzer aləti yoxdursa, əl ilə bax və ölçülmədiyini yaz.
4. **Element cədvəlini doldur** (bölmə 2): ekrandakı hər düymə, ikon, sahə, seçim, tab, açar, link.
5. **Olmayanı axtar** (bölmə 3).
6. **Yer, ölçü, mətn, üslub** (bölmə 4–6).
7. **Əsas işi başdan-sona gör** (bölmə 7).
8. Eyni elementi digər səhifələrlə tutuşdur.

Ekran ölçüləri: 360, 768, 1366, 1920 px. Ən azı 360 və 1366.

## 2. Hər element üçün

| Element | Vəd (adı, ikonu) | Basdım, nə oldu | Təkrar / əks | Klaviatura | Nəticə |
|---|---|---|---|---|---|

Heç bir elementi "adi düymədir" deyib buraxma, buraxılanı `yoxlanmayıb` yaz. Canlı mühitdə yaradan, göndərən, silən düymədə `SKILL.md`, bölmə 3: icazəsiz basma.

1. **Vəd:** adına və ikonuna baxıb nə gözləyirsən? Basmazdan **əvvəl** yaz, yoxsa nə olsa, "belə olmalıdır" görünəcək.
2. **Nəticə:** basandan sonra vəd olunan şey **həqiqətən** dəyişdi? Yalnız ikon, rəng və ya animasiya dəyişibsə, işləmir.
3. **Əks hərəkət:** aç → bağla, göstər → gizlət, seç → ləğv et. Əvvəlki vəziyyət tam qayıdır?
4. **Təkrar:** 3 dəfə ardıcıl bas. Vəziyyət və ikon bir-birindən ayrılmır?
5. **Klik sahəsi:** ikonun ortasına, kənarına və mətninə bas. Hamısı eyni işləyir?
6. **Yan təsir:** yazılan mətn, seçim, səhifənin yeri itmir? Forma öz-özünə göndərilmir?
7. **Klaviatura:** Tab ilə çatılır, fokus görünür, Enter və ya Space işləyir.
8. **Vəziyyətlər:** adi, üstündə, basılan, fokus, passiv, yüklənən. Passivdirsə, səbəb görünür. Yüklənəndə ikinci klik iş görmür.
9. **Toxunma:** telefonda da işləyir? Yalnız siçanla üstünə gələndə görünən düyməyə telefonda çatmaq olmur.

### Parolun göz düyməsi

Uydurma dəyər yaz (`Test1234`), istifadəçinin real parolunu yox. Qeydiyyat, giriş, bərpa və parol dəyişmə ekranlarının **hər birində**, hər parol sahəsində ayrıca:

- [ ] Göz düyməsi var, yeri sahənin içində və ya yanındadır, hansı sahəyə aid olduğu aydındır
- [ ] Açılışda parol gizlidir
- [ ] Gözə basanda **yazılan simvollar oxunur** (sahənin növü `password` → `text`), yalnız ikon dəyişmir
- [ ] Yenidən basanda gizlənir. 3 dəfə təkrarda da
- [ ] İkon vəziyyətə uyğundur və hər sahədə eyni məna verir
- [ ] Yazılan dəyər dəyişmir, silinmir, yazmağa davam etmək olur
- [ ] Forma göndərilmir, səhifə yenilənmir (formada `type` yazılmayan `<button>` göndərir)
- [ ] İki sahə varsa, göz yalnız öz sahəsini və ya aydın şəkildə hər ikisini açır
- [ ] Uzun parolda mətn gözün altına girmir, iki göz görünmür (Edge öz gözünü də göstərir)
- [ ] Səhvdən və göndərişdən sonra parol açıq qalmır
- [ ] Telefonda barmaqla basılır, klaviatura ilə çatılır, adı var ("Parolu göstər")
- [ ] Parolu yapışdırmaq olur

Göz var, parolu göstərmir: **bug**, Medium. Göz yoxdur: **boşluq**, parol təkrarsız bir dəfə yazılırsa, Medium, qalan halda Low.

## 3. Olmayan element

Olmayan düymə xəta vermir, ona görə ayrıca axtar. Sol sütun ekranda varsa, sağdakını gözlə:

| Varsa | Gözlənilir |
|---|---|
| Parol sahəsi | Göz düyməsi, qaydalar yazmazdan əvvəl görünür |
| Axtarış | Təmizləmək, nəticə sayı, "tapılmadı" mətni |
| Filtr | Aktiv filtrlər görünür, hamısını sıfırlamaq |
| Pəncərə | X, Esc, ləğv |
| Çoxaddımlı forma | Hansı addımda olduğu, geri |
| Silmək | Təsdiq və ya geri qaytarmaq |
| Fayl sahəsi | Format və hədd, seçilən faylın adı, çıxarmaq |
| Uzun siyahı | Axtarış, sıralama, neçə qeyd olduğu |
| Kod, açar, link | Kopyalamaq və "kopyalandı" bildirişi |
| Kod təsdiqi | Nömrəni dəyişmək, yenidən göndərmək, geri sayım |
| Seçim siyahısı (10+) | İçində axtarış |
| Uzun mətn sahəsi | Simvol sayğacı |
| Qrafik | Vahid, dövr, üstünə gələndə dəqiq rəqəm |
| Cədvəl | Sütun adı sürüşəndə görünür |
| Alt səhifə | Geri yolu, harada olduğu |

Hər olmayan elementi bug sayma. Soruş: onsuz istifadəçi nə itirir? Cavab yoxdursa, yazma.

## 4. Yer və ölçü

**"Sağda, yoxsa solda?" sualının tək düzgün cavabı yoxdur.** Windows-da təsdiq çox vaxt solda, macOS-da sağdadır. Zövqlə yox, bu suallarla qiymətləndir:

| Sual | Düzgün | Səhv |
|---|---|---|
| İşin axınındadır? | Göndər düyməsi son sahənin altında, eyni xətdə | Forma solda, düymə ekranın sağ yuxarısında |
| Aid olduğu şeyin yanındadır? | Sətri silən düymə həmin sətirdə | Hansı qeydi sildiyi bilinmir |
| Bütün səhifələrdə eyni yerdədir? | "Yadda saxla" hər pəncərədə sağ altda | Birində sağda, digərində solda |
| İlk ekranda görünür? | Sürüşdürmədən və ya sabit paneldə | 1366×768-də ekrandan aşağıda |
| Təhlükəlidən ayrıdır? | "Sil" ayrı yerdə, başqa rəngdə | "Sil" və "Saxla" yan-yana, eyni görünüşdə |
| Düzülüb? | Sahə və düymələr bir xəttə oturur | 3–10 px sürüşüb, hündürlüklər fərqlidir |
| Ortadadırsa, səbəbi var? | Tək düyməli pəncərə, boş ekran | Uzun formada ortada qalan düymə |
| Barmaq çatır? | Telefonda əsas düymə aşağı yarıda, hündürlüyü 44 px-ə yaxın | Yuxarı küncdə kiçik ikon |

- **Ölçü:** 24 px-dən kiçik hədəf standartın minimumundan aşağıdır. Mətn içindəki link və ətrafı boş olan hədəf istisnadır, tək duran kiçik ikonu isə təklif kimi yaz. 44 px telefonda rahat ölçüdür, tələb deyil, tövsiyədir.
- **Məsafə:** yan-yana düymələrdə ən azı 8 px. Telefonda qonşusuna basmaq olmamalıdır.
- **Örtülmə:** sürüşdürəndə, klaviatura və kuki paneli açılanda, çat düyməsi yanında da bax.
- **Sıçrayış:** yüklənmədən sonra düymə yerini dəyişmir, yoxsa səhv düyməyə basılır.

## 5. Mətn və məna

- **Düymə nə edəcəyini deyir:** "Hesabatı göndər", "OK" yox. Təsdiq pəncərəsində "Bəli / Xeyr" əvəzinə "Sil / Saxla".
- **Ad və nəticə eynidir:** "Yadda saxla" göndərmir, "Bağla" silmir.
- **Mətn sığır:** düymədən çıxmır, üç nöqtə ilə mənasını itirmir, qəribə yerdən bölünmür. Ən uzun dil və ən uzun real dəyərlə yoxla.
- **Mətn elementə uyğundur:** sahənin adı, nümunəsi və səhv mesajı eyni şeydən danışır.
- **İkon tanışdır:** tanış deyilsə, yanında söz var. Eyni ikon iki yerdə iki iş görmür.
- **Mesaj baxılan yerdədir:** səhv sahənin yanında, nəticə düymənin yanında, oxunmağa vaxt çatır.

## 6. Görünüş

- **Bir əsas düymə:** ekranda ən seçilən düymə əsas işdir. Hamısı parlaqdırsa, heç biri seçilmir.
- **Ardıcıllıq:** eyni iş eyni rəng, ölçü, künc və şriftdədir. `ui_olcu.js`-in `duyme_uslubu` sayı 5–6-dan çoxdursa, bax niyə.
- **Qruplaşma:** aid olanlar yaxın, aid olmayanlar uzaqdır. Başlıq öz blokuna daha yaxındır.
- **Kliklənən kliklənən kimi görünür:** adi mətn link kimi, link adi mətn kimi görünmür.
- **Rəng tək daşıyıcı deyil:** qırmızı/yaşıl ilə yanaşı söz və ya işarə var.
- **Hər iki rejim və real data:** boş, 1 qeyd, çox qeyd, uzun ad, şəkilsiz qeyd.

## 7. İstifadəçiyə faydası

1. **Əsas işi gör və say:** klik, ekran, sahə, geri qayıtma. Hansı addımı çıxarsan, heç nə itmir?
2. **Hər blok üçün soruş:** hansı suala cavab verir? Kim, nə vaxt istifadə edir? Cavab yoxdursa, yığışdırmağı **təklif** et.
3. **Hər sahə üçün soruş:** bu məlumat indi lazımdır? Sistem özü bilə bilər?
4. **İlk dəfə gələn** və **hər gün işlədən** adamın gözü ilə ayrıca bax. Birinciyə izah, ikinciyə sürət lazımdır.
5. Əsəbi istifadəçi baxışı: `detalli-yoxlama.md`, bölmə 6.

Bu, peşəkar qiymətdir, real istifadəçi sınağı deyil. Mübahisəli yerdə 3–5 real adamın həmin işi necə gördüyünə baxmağı təklif et.

## 8. Bug, boşluq, yoxsa təklif?

| Növ | Nə vaxt | Nümunə |
|---|---|---|
| Bug | Vəd etdiyini etmir, ölçülən norma pozulur | Göz parolu göstərmir; kontrast 1,8:1 |
| Boşluq | Lazım olan yoxdur | Parolda göz yoxdur; filtri sıfırlamaq olmur |
| Təklif | İşləyir, daha rahat ola bilər | Düyməni sahənin altına gətirmək |

- **Severity nəticəyə görədir, görünüşə görə yox.** Əsas düymə telefonda örtülüdür və basılmır: High. 4 px sürüşmə: Low.
- Təkliflərə severity vermə, `M-01` kimi müşahidədə yaz.
- **Hər iradın səbəbi olsun:** kimə, nəyi edəndə mane olur. "Gözəl deyil", "müasir deyil" yazma.
- **Düzəliş konkret olsun:** "düyməni düzəldin" yox, "‹Göndər›i son sahənin altına, sol kənarla bir xəttə gətirin".
- Eyni kökdən gələnləri birləşdir: 40 kiçik ikon bir problemdir, sayı ilə.
- Yaxşı həll olunanı da yaz ki, düzəliş zamanı pozulmasın.

## Hesabat bölmələri

1. **Ekranlar və əsas iş:** ekran, adam niyə gəlir, neçə addıma görür
2. **Element cədvəli** (bölmə 2): işləməyənlər və yoxlanmayanlar tam, işləyənlər sayla
3. **Problemlər:** ekran şəkli, yer, səbəb, düzəliş. Ölçü varsa, rəqəmlə
4. **Olmayan elementlər**
5. **Təkliflər**, faydasına görə sıra ilə
6. Baxılan ekran ölçüləri, rejim, dil və baxılmayanlar
