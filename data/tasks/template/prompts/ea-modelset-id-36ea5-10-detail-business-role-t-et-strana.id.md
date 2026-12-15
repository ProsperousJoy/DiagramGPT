Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 30 elemen dan 27 hubungan.
Judul: 10. Detail business role Třetí strana

Elemen:
E1. BusinessRole "Třetí strana"
E2. BusinessObject "Servisní a provozní historie"
E3. BusinessObject "Provozní údaje"
E4. BusinessObject "Pravidelná prohlídka"
E5. AndJunction "Junction"
E6. Product "Evidence servisní a provozní historie"
E7. BusinessObject "Garanční servisní úkon"
E8. BusinessService "Evidence provozních údajů" (di dalam E6)
E9. BusinessService "Evidence pravidelných prohlídek" (di dalam E6)
E10. BusinessService "Evidence garančních servisních úkonů" (di dalam E6)
E11. BusinessService "Evidence nezáručních servisních úkonů" (di dalam E6)
E12. BusinessService "Evidence pojistných událostí" (di dalam E6)
E13. BusinessService "Evidence výrobní konfigurace auta" (di dalam E6)
E14. BusinessService "Evidence protokolů o krádeži auta" (di dalam E6)
E15. BusinessService "Evidence kontrol STK" (di dalam E6)
E16. BusinessObject "Nezáruční servisní úkon"
E17. BusinessObject "Výrobní konfigurace auta"
E18. BusinessFunction "Evidování servisní a provozní historie"
E19. BusinessFunction "Prohlížení provozních údajů" (di dalam E18)
E20. BusinessFunction "Prohlížení pravidelných prohlídek" (di dalam E18)
E21. BusinessFunction "Prohlížení garančních servisních úkonů" (di dalam E18)
E22. BusinessFunction "Prohlížení nezáručních servisních úkonů" (di dalam E18)
E23. BusinessFunction "Zapisování nezáručních servisních úkonů" (di dalam E18)
E24. BusinessFunction "Prohlížení pojistných událostí" (di dalam E18)
E25. BusinessFunction "Prohlížení výrobních konfigurací aut" (di dalam E18)
E26. BusinessFunction "Prohlížení protokolů o krádežích aut" (di dalam E18)
E27. BusinessFunction "Prohlížení kontrol STK" (di dalam E18)
E28. BusinessObject "Pojistná událost"
E29. BusinessObject "Protokol o krádeži auta"
E30. BusinessObject "Kontrola STK"

Hubungan:
R1. Aggregation dari E2 ke E30
R2. Aggregation dari E2 ke E3
R3. Aggregation dari E2 ke E17
R4. Aggregation dari E2 ke E29
R5. Aggregation dari E2 ke E16
R6. Aggregation dari E2 ke E28
R7. Aggregation dari E2 ke E4
R8. Aggregation dari E2 ke E7
R9. Serving dari E15 ke E5
R10. Serving dari E8 ke E5
R11. Serving dari E13 ke E5
R12. Serving dari E11 ke E5
R13. Serving dari E10 ke E5
R14. Serving dari E9 ke E5
R15. Serving dari E14 ke E5
R16. Serving dari E12 ke E5
R17. Access dengan accessType=Write dari E18 ke E2
R18. Realization dari E19 ke E8
R19. Realization dari E20 ke E9
R20. Realization dari E21 ke E10
R21. Realization dari E22 ke E11
R22. Realization dari E24 ke E12
R23. Realization dari E25 ke E13
R24. Realization dari E26 ke E14
R25. Realization dari E27 ke E15
R26. Realization dari E23 ke E11
R27. Serving dari E5 ke E1
