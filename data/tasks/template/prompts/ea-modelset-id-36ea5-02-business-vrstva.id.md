Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 44 elemen dan 41 hubungan.
Judul: 02. Business vrstva

Elemen:
E1. BusinessRole "Automobil"
E2. BusinessRole "Řidič"
E3. BusinessRole "Vlastník"
E4. BusinessRole "Autoservis"
E5. BusinessRole "Automobilka"
E6. BusinessRole "Pojišťovna"
E7. BusinessRole "Státní správa"
E8. BusinessRole "Třetí strana"
E9. BusinessObject "Servisní a provozní historie"
E10. BusinessObject "Provozní údaje"
E11. BusinessObject "Pravidelná prohlídka"
E12. AndJunction "Junction"
E13. BusinessObject "Garanční servisní úkon"
E14. Product "Evidence servisní a provozní historie"
E15. BusinessService "Evidence provozních údajů" (di dalam E14)
E16. BusinessService "Evidence pravidelných prohlídek" (di dalam E14)
E17. BusinessService "Evidence garančních servisních úkonů" (di dalam E14)
E18. BusinessService "Evidence nezáručních servisních úkonů" (di dalam E14)
E19. BusinessService "Evidence pojistných událostí" (di dalam E14)
E20. BusinessService "Evidence výrobní konfigurace auta" (di dalam E14)
E21. BusinessService "Evidence protokolů o krádeži auta" (di dalam E14)
E22. BusinessService "Evidence kontrol STK" (di dalam E14)
E23. BusinessObject "Nezáruční servisní úkon"
E24. BusinessObject "Výrobní konfigurace auta"
E25. BusinessFunction "Evidování servisní a provozní historie"
E26. BusinessFunction "Zapisování provozních údajů" (di dalam E25)
E27. BusinessFunction "Zapisování pravidelných prohlídek" (di dalam E25)
E28. BusinessFunction "Zapisování garančních servisních úkonů" (di dalam E25)
E29. BusinessFunction "Zapisování nezáručních servisních úkonů" (di dalam E25)
E30. BusinessFunction "Zapisování pojistných událostí" (di dalam E25)
E31. BusinessFunction "Zapisování výrobních konfigurací aut" (di dalam E25)
E32. BusinessFunction "Zapisování protokolů o krádežích aut" (di dalam E25)
E33. BusinessFunction "Zapisování kontroly STK" (di dalam E25)
E34. BusinessObject "Pojistná událost"
E35. BusinessObject "Protokol o krádeži auta"
E36. BusinessFunction "Prohlížení provozních údajů" (di dalam E25)
E37. BusinessFunction "Prohlížení pravidelných prohlídek" (di dalam E25)
E38. BusinessFunction "Prohlížení garančních servisních úkonů" (di dalam E25)
E39. BusinessFunction "Prohlížení nezáručních servisních úkonů" (di dalam E25)
E40. BusinessFunction "Prohlížení pojistných událostí" (di dalam E25)
E41. BusinessFunction "Prohlížení výrobních konfigurací aut" (di dalam E25)
E42. BusinessFunction "Prohlížení protokolů o krádežích aut" (di dalam E25)
E43. BusinessFunction "Prohlížení kontrol STK" (di dalam E25)
E44. BusinessObject "Kontrola STK"

Hubungan:
R1. Aggregation dari E9 ke E24
R2. Aggregation dari E9 ke E13
R3. Aggregation dari E9 ke E10
R4. Aggregation dari E9 ke E23
R5. Aggregation dari E9 ke E11
R6. Aggregation dari E9 ke E34
R7. Aggregation dari E9 ke E35
R8. Aggregation dari E9 ke E44
R9. Serving dari E22 ke E12
R10. Serving dari E15 ke E12
R11. Serving dari E20 ke E12
R12. Serving dari E18 ke E12
R13. Serving dari E17 ke E12
R14. Serving dari E16 ke E12
R15. Serving dari E21 ke E12
R16. Serving dari E19 ke E12
R17. Access dengan accessType=Write dari E25 ke E9
R18. Realization dari E27 ke E16
R19. Realization dari E28 ke E17
R20. Realization dari E29 ke E18
R21. Realization dari E30 ke E19
R22. Realization dari E31 ke E20
R23. Realization dari E32 ke E21
R24. Realization dari E33 ke E22
R25. Realization dari E36 ke E15
R26. Realization dari E37 ke E16
R27. Realization dari E38 ke E17
R28. Realization dari E26 ke E15
R29. Realization dari E39 ke E18
R30. Realization dari E40 ke E19
R31. Realization dari E41 ke E20
R32. Realization dari E42 ke E21
R33. Realization dari E43 ke E22
R34. Serving dari E12 ke E1
R35. Serving dari E12 ke E4
R36. Serving dari E12 ke E7
R37. Serving dari E12 ke E3
R38. Serving dari E12 ke E6
R39. Serving dari E12 ke E2
R40. Serving dari E12 ke E8
R41. Serving dari E12 ke E5
