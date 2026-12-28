# Sessiya, retest və regression

## 1. Sessiya

Böyük yoxlama bir oturuşa sığmır. Hər sessiyanın bir mövzusu, 60–90 dəqiqəlik həddi və yekunu olsun.

| Mərhələ | Pay | İş |
|---|---|---|
| Hazırlıq | 10% | Əvvəlki yekun, məlum problemlər, icazə siyahısı |
| Xəritə | 15% | Ekranlar, dəyişikliklər |
| Yoxlama | 60% | İcra siyahısı, sonra sərbəst axtarış |
| Yekun | 15% | Sübut, təmizlik, növbəti addım |

**Bir neçə günlük plan.** Mövzuları riskə görə düz: 1) şikayətlər və əsas axınlar; 2) data və rəqəmlər; 3) hesab, rol, ödəniş; 4) hesabat, bildiriş, inteqrasiya; 5) qalan modullar, dil, mobil, yekun hesabat. Çatdırılmayan P0 növbəti günün birinci işidir.

**Günün yekunu**

```markdown
## <tarix> <mövzu>
- Yoxlandı: X / Y (P0: a / b)
- Yeni problemlər: ID və bir cümlə
- Status dəyişənlər: ID, əvvəl → indi
- Yoxlanmadı: nə və niyə
- Komandaya suallar:
- Test datası: yaradılan, silinən, qalan
- Növbəti ilk iş:
```

## 2. Retest

1. Orijinal addımları eyni şərt və eyni data növü ilə təkrarla.
2. Köhnə data ilə də yoxla: düzəliş çox vaxt yalnız yeni qeydlərə təsir edir.
3. Düzəlişin qonşusunu yoxla.
4. Status ver:

| Status | Nə vaxt |
|---|---|
| 🟢 Düzəlib | Eyni şərtlə təkrarlanmır |
| 🟠 Qismən | Bir hissəsi qalıb, nəyin qaldığı yazılır |
| 🔴 Açıq | Eyni problem təkrarlanır |
| 🔁 Geri qayıdıb | Əvvəl düzəlmişdi |
| ⚪ Yoxlanmayıb | Səbəbi yazılır |

"Düzəltdik" sözü status deyil. Aralıqlı xəta bir dəfə görünmədisə, düzəlmiş sayılmır.

## 3. Regression: nəyi təkrar yoxlamalı

| Sual | Nə seçilir |
|---|---|
| Nə dəyişib? | Dəyişən hissə və onun datasını işlədənlər |
| Nə mütləq işləməlidir? | Giriş, əsas axın, ödəniş |
| Səhv olsa, nə geri qaytarılmaz? | Silmə, göndəriş, pul, data təcridi |
| Nə mühitdən asılıdır? | Saat qurşağı, poçt, açar, domen, limit |
| Nə indicə düzəlib? | Düzəliş və qonşusu |
| Nə tez-tez sınır? | Keçmiş problemlər üzrə ilk üç sahə |

**Təsir sahəsi.** Dəyişən hər şey üçün soruş: başqa harada işlənir? Ortaq komponent, baza sorğusu, eyni məntiqin mobil versiyası, digər rolun ekranı, hesabat, ixrac, məktub, bildiriş, arxa plan işi, icazə. Bu siyahı təkrar yoxlamanın sərhədidir.

Yoxlamanı istifadəçiyə gedəcək **son versiyada** et, əvvəl keşi təmizlə. Ən çox səssiz sınanlar: saylar və cəmlər, boş vəziyyət, icazələr, dar ekran, yüklənmə və xəta halları, sürət.

Kod varsa, dəyişən faylları (`git diff --stat`) funksiyalara bağla və seçimi əsaslandır. Nəyi buraxdığını da yaz.
