Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 29 elemen dan 26 hubungan.
Judul: 07. Detail business role Autoservis

Elemen:
E1. BusinessRole "Autoservis"
E2. BusinessObject "Servisní a provozní historie"
E3. BusinessObject "Provozní údaje"
E4. AndJunction "Junction"
E5. BusinessObject "Pravidelná prohlídka"
E6. Product "Evidence servisní a provozní historie"
E7. BusinessService "Evidence provozních údajů" (di dalam E6)
E8. BusinessService "Evidence pravidelných prohlídek" (di dalam E6)
E9. BusinessService "Evidence garančních servisních úkonů" (di dalam E6)
E10. BusinessService "Evidence nezáručních servisních úkonů" (di dalam E6)
E11. BusinessService "Evidence pojistných událostí" (di dalam E6)
E12. BusinessService "Evidence výrobní konfigurace auta" (di dalam E6)
E13. BusinessService "Evidence kontrol STK" (di dalam E6)
E14. BusinessObject "Garanční servisní úkon"
E15. BusinessObject "Nezáruční servisní úkon"
E16. BusinessFunction "Evidování servisní a provozní historie"
E17. BusinessFunction "Zapisování pravidelných prohlídek" (di dalam E16)
E18. BusinessFunction "Zapisování garančních servisních úkonů" (di dalam E16)
E19. BusinessFunction "Zapisování nezáručních servisních úkonů" (di dalam E16)
E20. BusinessObject "Výrobní konfigurace auta"
E21. BusinessObject "Pojistná událost"
E22. BusinessFunction "Prohlížení provozních údajů" (di dalam E16)
E23. BusinessFunction "Prohlížení pravidelných prohlídek" (di dalam E16)
E24. BusinessFunction "Prohlížení garančních servisních úkonů" (di dalam E16)
E25. BusinessFunction "Prohlížení nezáručních servisních úkonů" (di dalam E16)
E26. BusinessFunction "Prohlížení pojistných událostí" (di dalam E16)
E27. BusinessFunction "Prohlížení výrobních konfigurací aut" (di dalam E16)
E28. BusinessFunction "Prohlížení kontrol STK" (di dalam E16)
E29. BusinessObject "Kontrola STK"

Hubungan:
R1. Aggregation dari E2 ke E5
R2. Aggregation dari E2 ke E21
R3. Aggregation dari E2 ke E29
R4. Aggregation dari E2 ke E20
R5. Aggregation dari E2 ke E15
R6. Aggregation dari E2 ke E3
R7. Aggregation dari E2 ke E14
R8. Serving dari E13 ke E4
R9. Serving dari E7 ke E4
R10. Serving dari E12 ke E4
R11. Serving dari E10 ke E4
R12. Serving dari E9 ke E4
R13. Serving dari E8 ke E4
R14. Serving dari E11 ke E4
R15. Access dengan accessType=Write dari E16 ke E2
R16. Realization dari E17 ke E8
R17. Realization dari E18 ke E9
R18. Realization dari E19 ke E10
R19. Realization dari E22 ke E7
R20. Realization dari E23 ke E8
R21. Realization dari E24 ke E9
R22. Realization dari E25 ke E10
R23. Realization dari E26 ke E11
R24. Realization dari E27 ke E12
R25. Realization dari E28 ke E13
R26. Serving dari E4 ke E1
