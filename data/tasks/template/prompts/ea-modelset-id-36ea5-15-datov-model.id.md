Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 21 elemen dan 24 hubungan.
Judul: 15. Datový model

Elemen:
E1. Container "Vlastní síť"
E2. BusinessObject "Servisní a provozní historie" (di dalam E1)
E3. BusinessObject "Pravidelná prohlídka" (di dalam E1)
E4. BusinessObject "Garanční servisní úkon" (di dalam E1)
E5. BusinessObject "Nezáruční servisní úkon" (di dalam E1)
E6. BusinessObject "Provozní údaje" (di dalam E1)
E7. BusinessObject "Výrobní konfigurace auta" (di dalam E1)
E8. BusinessObject "Pojistná událost" (di dalam E1)
E9. BusinessObject "Protokol o krádeži auta" (di dalam E1)
E10. BusinessObject "Kontrola STK" (di dalam E1)
E11. DataObject "Provozní záznam" (di dalam E1)
E12. DataObject "Databáze záznamů" (di dalam E1)
E13. DataObject "Servisní záznam" (di dalam E1)
E14. Artifact "Distribuovaný orientovaný acyklický graf" (di dalam E1)
E15. Artifact "Potvrzený uzel grafu" (di dalam E1)
E16. Artifact "Digitální podpis auta a časové razítko" (di dalam E15)
E17. Artifact "Digitální podpis autora a časové razítko" (di dalam E15)
E18. Artifact "Výpis z autodiagnostiky" (di dalam E15)
E19. Artifact "CID dokumentu" (di dalam E15)
E20. Container "Síť IPFS"
E21. Artifact "Dokument" (di dalam E20)

Hubungan:
R1. Realization dari E11 ke E6
R2. Aggregation dari E12 ke E11
R3. Aggregation dari E12 ke E13
R4. Realization dari E12 ke E2
R5. Aggregation dari E14 ke E15
R6. Realization dari E14 ke E12
R7. Realization dari E15 ke E13
R8. Aggregation dari E2 ke E8
R9. Aggregation dari E2 ke E10
R10. Aggregation dari E2 ke E9
R11. Aggregation dari E2 ke E5
R12. Aggregation dari E2 ke E3
R13. Aggregation dari E2 ke E6
R14. Aggregation dari E2 ke E4
R15. Aggregation dari E2 ke E7
R16. Realization dari E13 ke E10
R17. Realization dari E13 ke E9
R18. Realization dari E13 ke E8
R19. Realization dari E13 ke E7
R20. Realization dari E13 ke E3
R21. Realization dari E13 ke E5
R22. Realization dari E13 ke E4
R23. Realization dari E15 ke E11
R24. Association dari E21 ke E19
