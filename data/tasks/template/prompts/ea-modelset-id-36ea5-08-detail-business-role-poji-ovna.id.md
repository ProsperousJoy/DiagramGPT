Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 21 elemen dan 18 hubungan.
Judul: 08. Detail business role Pojišťovna

Elemen:
E1. BusinessRole "Pojišťovna"
E2. AndJunction "Junction"
E3. BusinessObject "Servisní a provozní historie"
E4. BusinessObject "Provozní údaje"
E5. Product "Evidence servisní a provozní historie"
E6. BusinessObject "Nezáruční servisní úkon"
E7. BusinessService "Evidence provozních údajů" (di dalam E5)
E8. BusinessService "Evidence nezáručních servisních úkonů" (di dalam E5)
E9. BusinessService "Evidence pojistných událostí" (di dalam E5)
E10. BusinessService "Evidence výrobní konfigurace auta" (di dalam E5)
E11. BusinessService "Evidence protokolů o krádeži auta" (di dalam E5)
E12. BusinessObject "Výrobní konfigurace auta"
E13. BusinessFunction "Evidování servisní a provozní historie"
E14. BusinessObject "Pojistná událost"
E15. BusinessFunction "Prohlížení provozních údajů" (di dalam E13)
E16. BusinessFunction "Prohlížení nezáručních servisních úkonů" (di dalam E13)
E17. BusinessFunction "Zapisování pojistných událostí" (di dalam E13)
E18. BusinessFunction "Prohlížení pojistných událostí" (di dalam E13)
E19. BusinessFunction "Prohlížení výrobních konfigurací aut" (di dalam E13)
E20. BusinessFunction "Prohlížení protokolů o krádežích aut" (di dalam E13)
E21. BusinessObject "Protokol o krádeži auta"

Hubungan:
R1. Aggregation dari E3 ke E21
R2. Aggregation dari E3 ke E4
R3. Aggregation dari E3 ke E14
R4. Aggregation dari E3 ke E6
R5. Aggregation dari E3 ke E12
R6. Serving dari E7 ke E2
R7. Serving dari E10 ke E2
R8. Serving dari E8 ke E2
R9. Serving dari E11 ke E2
R10. Serving dari E9 ke E2
R11. Access dengan accessType=Write dari E13 ke E3
R12. Realization dari E17 ke E9
R13. Realization dari E15 ke E7
R14. Realization dari E16 ke E8
R15. Realization dari E18 ke E9
R16. Realization dari E19 ke E10
R17. Realization dari E20 ke E11
R18. Serving dari E2 ke E1
