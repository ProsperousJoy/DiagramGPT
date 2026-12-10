Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 21 elements and 24 relationships.
Title: 15. Datový model

Elements:
E1. Container "Vlastní síť"
E2. BusinessObject "Servisní a provozní historie" (inside E1)
E3. BusinessObject "Pravidelná prohlídka" (inside E1)
E4. BusinessObject "Garanční servisní úkon" (inside E1)
E5. BusinessObject "Nezáruční servisní úkon" (inside E1)
E6. BusinessObject "Provozní údaje" (inside E1)
E7. BusinessObject "Výrobní konfigurace auta" (inside E1)
E8. BusinessObject "Pojistná událost" (inside E1)
E9. BusinessObject "Protokol o krádeži auta" (inside E1)
E10. BusinessObject "Kontrola STK" (inside E1)
E11. DataObject "Provozní záznam" (inside E1)
E12. DataObject "Databáze záznamů" (inside E1)
E13. DataObject "Servisní záznam" (inside E1)
E14. Artifact "Distribuovaný orientovaný acyklický graf" (inside E1)
E15. Artifact "Potvrzený uzel grafu" (inside E1)
E16. Artifact "Digitální podpis auta a časové razítko" (inside E15)
E17. Artifact "Digitální podpis autora a časové razítko" (inside E15)
E18. Artifact "Výpis z autodiagnostiky" (inside E15)
E19. Artifact "CID dokumentu" (inside E15)
E20. Container "Síť IPFS"
E21. Artifact "Dokument" (inside E20)

Relationships:
R1. Realization from E11 to E6
R2. Aggregation from E12 to E11
R3. Aggregation from E12 to E13
R4. Realization from E12 to E2
R5. Aggregation from E14 to E15
R6. Realization from E14 to E12
R7. Realization from E15 to E13
R8. Aggregation from E2 to E8
R9. Aggregation from E2 to E10
R10. Aggregation from E2 to E9
R11. Aggregation from E2 to E5
R12. Aggregation from E2 to E3
R13. Aggregation from E2 to E6
R14. Aggregation from E2 to E4
R15. Aggregation from E2 to E7
R16. Realization from E13 to E10
R17. Realization from E13 to E9
R18. Realization from E13 to E8
R19. Realization from E13 to E7
R20. Realization from E13 to E3
R21. Realization from E13 to E5
R22. Realization from E13 to E4
R23. Realization from E15 to E11
R24. Association from E21 to E19
