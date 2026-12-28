# Hesabat şablonu

Yalnız tam həcmli iş üçündür (`SKILL.md`, bölmə 1). Boş bölməni çıxar, başlıqları sorğunun dilinə çevir. **Eyni məlumat bir yerdə yazılır:** rejimin öz cədvəli problemi göstərirsə, "Problemlər" cədvəlini təkrarlama. Oxuyan ilk abzasdan vəziyyəti anlamalıdır.

```markdown
# QA analiz: <mövzu>
Tarix: <tarix> | Obyekt: <versiya, URL, sənəd> | Mühit: <...> | Rol: <...>

## Xülasə
<2–3 cümlə: vəziyyət və niyə. Sonra ən vacib 1–3 problem.>

<Xülasə cədvəli: aşağıdan rejimə uyğun olanı.>

## Əhatə
<Nə yoxlandı, nə yoxlanmadı və niyə.>

## <Rejimin bölmələri: uyğun reference faylının sonu>

## Əvvəlki problemlərin vəziyyəti
<Eyni məhsul əvvəl yoxlanıbsa. Köhnə hesabatdakı hər problem burada olmalıdır.>
| ID | Problem | Əvvəl | İndi | Sübut və ya səbəb |
|---|---|---|---|---|

## Problemlər
| ID | Severity | Priority | Yer | Problem | Tövsiyə |
|---|---|---|---|---|---|

### <ID>: <başlıq>
<Critical: tam kart. High: qısa kart. Ekran şəkli varsa, burada: ![izah](ekran.png)>

## Müşahidələr
<Bug sayılmayanlar: bir dəfə görülən hal, qərar gözləyən davranış, təkmilləşdirmə.>

## Açıq suallar
<Kim cavab verməlidir, cavab nəyi dəyişir.>

## Qalan risk
<Yoxlanmayan vacib hallar və onları kim yoxlaya bilər.>

## Davam üçün lazımdır
<Test mühiti, hesab, rol, ünvan və icazələr: bir siyahıda, hansı bəndləri açdığı ilə.>

## Tövsiyələr
<Ardıcıllıqla. Eyni kökdən gələnlər birlikdə.>

## Test datası
<Yaradılan, silinən, qalan.>
```

**Xülasə cədvəli rejimə görə**

| Rejim | Göstəricilər |
|---|---|
| Məhsulun yoxlanması | Bənd (keçdi / keçmədi / qismən / yoxlanmayıb / aid deyil), problem (Critical / High / Medium / Low), yoxlanmayan P0 |
| Tələblər və test case | Tapıntı (High / Medium / Low), açıq sual, test case (P0 / P1 / P2), cavab gözləyən test case |
| Rəqəmlər | Tutuşdurma (uyğun / uyğun deyil / yoxlanmayıb), problem |
| Test nəticələri | Test (keçdi / yıxıldı / ötürüldü), yıxılma qrupu, yoxlanmayan əsas axın |
| Bug və şikayət | Cədvəl lazım deyil |

**Kart.** Critical üçün tam kart (`bug.md`). High üçün qısa kart: addımlar, gözlənilən və faktiki, sübut, qəbul meyarı. Medium və Low üçün cədvəl kifayətdir. Tələb tapıntısına (`F-01`) kart yazılmır, orada təkrarlama addımı yoxdur.

**Yoxlama:** göndərməzdən əvvəl sayları cədvəldən yenidən say, hər ID-nin bir dəfə işləndiyinə, hər iddianın sübutuna və məxfi məlumatın gizləndiyinə bax.

## Hesabat harada aldadır

| Yanlış | Düzgün |
|---|---|
| "94% keçib", 80 testdən 30-u işlədilməyib | "50 testdən 47-si keçib, 30-u işlədilməyib" |
| Bloklanan testlər saydan düşüb | Ayrıca sətir, səbəbi ilə |
| 89,6% "90%, şərt ödənib" kimi yazılıb | "89,6%, 90% şərti ödənməyib" |
| "Bir neçə xırda problem", halbuki High açıqdır | Severity üzrə siyahı |
| "Sistem stabildir" | Nə yoxlanıb və nə tapılıb |
| "Qalanı da keçəcək" | "30 test qalır" |
| "Xəta 100% artıb" (1-dən 2-yə) | Sayları yaz |
| Təkrar yoxlanan test iki dəfə sayılıb | Hər test bir dəfə, son nəticəsi ilə |
| "Release təsdiqləndi" | "Təklif: Go. Qərar: <məsul şəxs>" |

Yalnız xülasəni oxuyan adamda bütün hesabatı oxuyanla eyni təəssürat qalmalıdır.

**Obyekt–əməliyyat cədvəli nümunəsi**

| Obyekt | Yarat | Bax | Dəyiş | Göndər | Sil | Bərpa et |
|---|---|---|---|---|---|---|
| Sifariş | işləyir | işləyir | işləmir (BUG-02) | aid deyil | işləyir | yoxdur (BUG-05) |
| Üzv | işləyir | işləyir | yoxdur (S-01) | aid deyil | işləmir (BUG-03) | yoxlanmayıb |

Müşahidələr `M-01` kimi nömrələnir.

**ID:** əvvəlki hesabatın nömrələri dəyişmir və başqa problemə verilmir. Yeni məhsulda problemlər `BUG-01`, tələb tapıntıları `F-01`, suallar `S-01`. Layihənin öz sistemi varsa, onu davam etdir.
