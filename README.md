# qa-analiz

**Müəllif / Author:** [Azad Musayev](https://github.com/AzadSkairipa)

**[AZ](#azərbaycanca) · [EN](#english)**

## Azərbaycanca

Claude üçün peşəkar QA analiz skill-i. İstənilən sayt, tətbiq və API üçün işləyir, kiçik suala qısa cavab, böyük işə Word hesabatı verir, sorğunun dilində.

**Nə edir**

- Tələblərdə boşluq, ziddiyyət və risk tapır
- Test case yazır, əhatəni göstərir
- Funksiyanı 12 istiqamətdə dərin yoxlayır ("özümə olur, başqasına?", "indi olur, aylar sonra?")
- Bug və müştəri şikayətini araşdırır, "bu xətadır, yoxsa belə olmalıdır?" sualını 11 meyarla cavablandırır
- Riski qiymətləndirir, az vaxtda haradan başlamağı göstərir
- Rəqəmləri ekran, hesabat və API arasında tutuşdurur
- Test və CI nəticələrini oxuyur, release üçün əsaslandırılmış qərar təklif edir
- UI/UX-ə baxır: hər düymə həqiqətən işləyirmi, yeri, ölçüsü, mətni, ardıcıllığı, istifadəçiyə rahatlığı
- AI funksiyalarını, API-ni, mobil görünüşü, dili və əlçatanlığı yoxlayır

**Nə etmir:** kodu düzəltmir, avtomatik test kodu yazmır, yük testi və pentest aparmır, "heç bir xəta yoxdur" zəmanəti vermir.

### Quraşdırma

- **Claude tətbiqi:** [`qa-analiz.skill`](qa-analiz.skill) faylını endirin və skill-ləri idarə etdiyiniz bölmədən yükləyin.
- **Claude Code:** `qa-analiz` qovluğunu `~/.claude/skills/` içinə köçürün.

Skriptlər üçün Python 3.8+ lazımdır, əlavə paket tələb olunmur.

**İstəyə bağlı:** lokal və ya test mühitini brauzer skripti ilə yoxlamaq üçün Anthropic-in [webapp-testing](https://github.com/anthropics/skills/tree/main/skills/webapp-testing) skill-ini də quraşdırın. Onsuz da hər şey işləyir.

### İstifadə

Adi sözlə yazın və materialı əlavə edin:

> Bu texniki tapşırığı analiz et, boşluqları tap və test case-ləri yaz

> Test mühitindəki qeydiyyat axınını detallı yoxla: \<link\>

> Bu səhifənin UI/UX-inə bax: düymələr işləyir, yeri düzgündür, istifadəçiyə rahatdır?

> Müştəri yazıb ki, hesabatı özünə göndərə bilir, başqasına yox. Səbəbini araşdır

> Bu test nəticələrinə bax, sabah release edə bilərik?

Nümunə nəticələr (uydurma data əsasında): [tələblərin analizi](numune/qeydiyyat-hesabati.docx), [müştəri şikayəti](numune/sikayet-hesabati.docx).

Eyni məhsulu tez-tez yoxlayırsınızsa, layihənizdə [`qa-qeydler.md`](qa-analiz/assets/qa-qeydler.md) saxlayın: mühit, rollar, qərarlar, məlum problemlər. Skill onu hər dəfə oxuyur.

### Təhlükəsizlik

Skill canlı mühitdə dəyişiklikdən, göndərişdən və silmədən əvvəl icazə istəyir. Yalnız yoxlamağa icazəniz olan sistemlərdə istifadə edin. Hesabatı paylaşmazdan əvvəl məxfi məlumatın gizləndiyinə baxın.

### Quruluş

| Yer | Nədir |
|---|---|
| `qa-analiz/SKILL.md` | Əsas qaydalar və rejimlər |
| `qa-analiz/references/` | Hər rejimin metodu, 177 bəndlik yoxlama kataloqu |
| `qa-analiz/scripts/yoxla.py` | İcra siyahısı, əhatə, rəqəm, fayl, link, test case, JUnit yoxlaması və iki hesabatın müqayisəsi (testləri: `tests/`) |
| `qa-analiz/scripts/ui_olcu.js` | Açıq səhifədə düymə, sahə və mətnlərin ölçülməsi, heç nəyə basmır |
| `qa-analiz/scripts/md_to_docx.py` | Word hesabatı |
| `qa-analiz/evals/` | Skill-in öz sınaq nümunələri |

### Mənbələr

Metodlar beynəlxalq QA təcrübəsinə və açıq repolara əsaslanır, öz sözlərimizlə uyğunlaşdırılıb: [`MENBELER.md`](qa-analiz/MENBELER.md).

### Müəlliflik və lisenziya

Skill-in müəllifi [Azad Musayevdir](https://github.com/AzadSkairipa). [MIT](LICENSE) lisenziyası ilə sərbəst istifadə edə, dəyişə və paylaşa bilərsiniz.

- **Məcburi:** skill-in surətini və ya dəyişdirilmiş versiyasını yayanda müəllif və lisenziya qeydini (`LICENSE`) saxlayın. Onu silib skill-i öz adınıza çıxarmaq lisenziyanın pozulmasıdır.
- **Xahiş:** təqdimat, məqalə və ya layihədə istifadə edəndə mənbəni göstərin:

> qa-analiz, müəllif: Azad Musayev, https://github.com/AzadSkairipa/QA-analiz

## English

A professional QA analysis skill for Claude. It works on any website, app or API and gives a short answer to a small question and an evidence-based Word report for a larger job, in the language you ask in. The instructions are written in Azerbaijani; Claude follows them in any language.

**What it does:** requirements review, test case design, deep exploratory checks along 12 axes ("works for me, but for someone else?", "works now, but months later?"), UI/UX review (does every control really work, placement, size, wording, consistency, ease of use), bug and customer complaint analysis, number reconciliation, API and AI feature checks, risk scoring, retest and regression scope, test run analysis and release recommendations.

**What it does not do:** fix code, write automated tests, run load tests or penetration tests, or promise that no bugs remain.

**Install:** upload [`qa-analiz.skill`](qa-analiz.skill) where you manage your skills in the Claude app, or copy the `qa-analiz` folder into `~/.claude/skills/` for Claude Code. The scripts need Python 3.8+ and no extra packages. Optionally add Anthropic's [webapp-testing](https://github.com/anthropics/skills/tree/main/skills/webapp-testing) skill for repeatable browser checks on local or staging sites.

**Use:** describe the task and attach the material, for example:

> Review this spec, find the gaps and write test cases

> Test the signup flow on our staging site in detail: \<link\>

The skill asks before it changes, sends or deletes anything on a live system. Use it only on systems you are allowed to test.

**Sources:** methods and open repositories that inspired this skill are credited in [`MENBELER.md`](qa-analiz/MENBELER.md).

**Author and license:** created by [Azad Musayev](https://github.com/AzadSkairipa), released under [MIT](LICENSE). You may use, change and share it. Copies and modified versions must keep the copyright and license notice. Please also credit the source when you mention or build on it:

> qa-analiz by Azad Musayev, https://github.com/AzadSkairipa/QA-analiz
