Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 18 elemen dan 15 hubungan.
Judul: 06. Detail business role Automobilka

Elemen:
E1. BusinessRole "Automobilka"
E2. AndJunction "Junction"
E3. Product "Evidence servisní a provozní historie"
E4. BusinessObject "Servisní a provozní historie"
E5. BusinessObject "Provozní údaje"
E6. BusinessService "Evidence provozních údajů" (di dalam E3)
E7. BusinessService "Evidence pravidelných prohlídek" (di dalam E3)
E8. BusinessService "Evidence garančních servisních úkonů" (di dalam E3)
E9. BusinessService "Evidence výrobní konfigurace auta" (di dalam E3)
E10. BusinessObject "Pravidelná prohlídka"
E11. BusinessObject "Garanční servisní úkon"
E12. BusinessFunction "Evidování servisní a provozní historie"
E13. BusinessFunction "Prohlížení provozních údajů" (di dalam E12)
E14. BusinessFunction "Prohlížení pravidelných prohlídek" (di dalam E12)
E15. BusinessFunction "Prohlížení garančních servisních úkonů" (di dalam E12)
E16. BusinessFunction "Zapisování výrobních konfigurací aut" (di dalam E12)
E17. BusinessFunction "Prohlížení výrobních konfigurací aut" (di dalam E12)
E18. BusinessObject "Výrobní konfigurace auta"

Hubungan:
R1. Aggregation dari E4 ke E5
R2. Aggregation dari E4 ke E10
R3. Aggregation dari E4 ke E18
R4. Aggregation dari E4 ke E11
R5. Serving dari E6 ke E2
R6. Serving dari E9 ke E2
R7. Serving dari E8 ke E2
R8. Serving dari E7 ke E2
R9. Access dengan accessType=Write dari E12 ke E4
R10. Realization dari E16 ke E9
R11. Realization dari E13 ke E6
R12. Realization dari E14 ke E7
R13. Realization dari E15 ke E8
R14. Realization dari E17 ke E9
R15. Serving dari E2 ke E1
