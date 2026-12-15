Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 13 hubungan.
Judul: 09. Detail business role Státní správa

Elemen:
E1. BusinessRole "Státní správa"
E2. AndJunction "Junction"
E3. Product "Evidence servisní a provozní historie"
E4. BusinessService "Evidence provozních údajů" (di dalam E3)
E5. BusinessService "Evidence protokolů o krádeži auta" (di dalam E3)
E6. BusinessService "Evidence kontrol STK" (di dalam E3)
E7. BusinessObject "Servisní a provozní historie"
E8. BusinessObject "Provozní údaje"
E9. BusinessFunction "Evidování servisní a provozní historie"
E10. BusinessObject "Protokol o krádeži auta"
E11. BusinessFunction "Prohlížení provozních údajů" (di dalam E9)
E12. BusinessFunction "Zapisování protokolů o krádežích aut" (di dalam E9)
E13. BusinessFunction "Prohlížení protokolů o krádežích aut" (di dalam E9)
E14. BusinessFunction "Zapisování kontroly STK" (di dalam E9)
E15. BusinessFunction "Prohlížení kontrol STK" (di dalam E9)
E16. BusinessObject "Kontrola STK"

Hubungan:
R1. Aggregation dari E7 ke E16
R2. Aggregation dari E7 ke E8
R3. Aggregation dari E7 ke E10
R4. Serving dari E6 ke E2
R5. Serving dari E4 ke E2
R6. Serving dari E5 ke E2
R7. Access dengan accessType=Write dari E9 ke E7
R8. Realization dari E12 ke E5
R9. Realization dari E14 ke E6
R10. Realization dari E11 ke E4
R11. Realization dari E13 ke E5
R12. Realization dari E15 ke E6
R13. Serving dari E2 ke E1
