# Hesabat şablonu

Boş bölməni çıxar, başlıqları sorğunun dilinə çevir. Oxuyan ilk abzasdan vəziyyəti anlamalıdır.

```markdown
# QA analiz: <mövzu>
Tarix: <tarix> | Obyekt: <versiya, URL, sənəd> | Mühit: <...> | Rol: <...>

## Xülasə
<2–3 cümlə: vəziyyət və niyə. Sonra ən vacib 1–3 problem.>

| Göstərici | Say |
|---|---|
| Bənd (keçdi / keçmədi / qismən / yoxlanmayıb / aid deyil) | |
| Problem (Critical / High / Medium / Low) | |
| Yoxlanmayan P0 | |

## Əhatə
<Nə yoxlandı, nə yoxlanmadı və niyə.>

## <Rejimin bölmələri: uyğun reference faylının sonu>

## Problemlər
| ID | Severity | Priority | Yer | Problem | Tövsiyə |
|---|---|---|---|---|---|

### <ID>: <başlıq>
<Yalnız Critical və High üçün tam kart, `bug.md` formatında.>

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

**Yoxlama:** göndərməzdən əvvəl sayları cədvəldən yenidən say, hər ID-nin bir dəfə işləndiyinə, hər iddianın sübutuna və məxfi məlumatın gizləndiyinə bax.

**ID:** problemlər `BUG-01`, tələb tapıntıları `F-01`, suallar `S-01`. Layihənin öz sistemi varsa, onu davam etdir.
