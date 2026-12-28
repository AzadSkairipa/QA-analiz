# Tələblərin analizi

Hər tələb üçün soruş: bunu keçdi/keçmədi şəklində yoxlaya bilərəmmi? "Yox"dursa, səbəb tapıntıdır. Bu mərhələdə tapılan boşluq ən ucuz düzələndir.

## Nəyə baxmalı

- **Qeyri-müəyyənlik:** "tez", "rahat", "lazım olduqda", "və s." kimi ölçülməyən sözlər.
- **Ziddiyyət:** tələblər bir-biri ilə, maketlə, mövcud davranışla və ya qanunla uyğun gəlmir.
- **Boşluq:** `detalli-yoxlama.md`-dəki 12 ox. Xüsusilə: dəyişmək, geri qayıtmaq, ləğv etmək, limit, xəta, boş vəziyyət, rol.
- **Vəziyyətlər:** hansı statuslar var, hansı keçid qadağandır, kim keçirir.
- **Asılılıq:** xarici servis işləməsə və ya gec cavab versə nə olur.
- **Köhnə data:** yeni qayda mövcud qeydlərə necə tətbiq olunur.
- **Qeyri-funksional:** sürət, təhlükəsizlik, əlçatanlıq, dil. Yalnız bu funksiyaya aid olanı yaz.
- **Ölçmə:** uğurlu olduğunu necə biləcəyik.

Tələb yoxdursa, müşahidə olunan davranışdan fərziyyə siyahısı çıxar və "Fərziyyə" kimi işarələ.

## Şübhəli sözlər

Söz özü xəta deyil. İki nəfər onu fərqli hazırlaya və ya yoxlaya bilərsə, sual ver.

| Növ | Sözlər | Sual |
|---|---|---|
| Ölçüsüz keyfiyyət | tez, sürətli, yüngül, etibarlı | Neçə saniyə, hansı şəraitdə? |
| Zövq | rahat, sadə, müasir, gözəl | İstifadəçi nəyi edə bilsə, tamam sayılır? |
| Məcburiliyi bilinmir | olsa yaxşıdır, mümkünsə, istəyə görə | Olmasa, qəbul edilir? |
| Tezlik və say | bəzən, adətən, bir neçə, böyük | Rəqəm nədir? Qalan hallarda nə olur? |
| Açıq siyahı | və s., kimi, məsələn | Tam siyahı hansıdır? |
| Kim bilinmir | göndərilir, yenilənir, təsdiqlənir | Kim edir, kim alır? |
| Vaxt | dərhal, real vaxtda, mütəmadi | Nə qədər müddətə, hansı tezlikdə? |
| Mütləq | həmişə, heç vaxt, bütün | İstisna həqiqətən yoxdur? |
| Tərifsiz | uyğun, düzgün, lazımi | Hansı şərtlə uyğun sayılır? |
| Müqayisə | daha yaxşı, daha sürətli | Nədən və nə qədər? |
| Xəta | xəta göstərilir | Hansı mətn, sonra nə etmək olar, yazılan məlumat qalır? |

"Olmalıdır", "ola bilər" kimi sözlərin məcburiliyini sənədin öz tərifindən götür. Tərif yoxdursa, fərz etmə, soruş.

## Hesabat bölmələri

**Tapıntılar**

| ID | Tələb | Problem | Növ | Təsir | Təklif və ya sual |
|---|---|---|---|---|---|

Təsir (High/Medium/Low): aydınlaşdırılmasa, səhv işlənmə ehtimalı və nəticəsi. Bu, severity deyil, Critical işlənmir. Sənəddə maddələr nömrəlidirsə, həmin nömrələrə uyğunlaşdır (1-ci maddə → T-01).

**Risklər** - şərt → nəticə → kimə təsir edir, azaltma yolu.

**Hazırlıq qərarı** - "Başlamaq olar", "Şərtlə olar" (şərtlər) və ya "Olmaz" (bloklayan ID-lər).
