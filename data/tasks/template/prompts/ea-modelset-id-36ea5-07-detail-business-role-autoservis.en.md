Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 29 elements and 26 relationships.
Title: 07. Detail business role Autoservis

Elements:
E1. BusinessRole "Autoservis"
E2. BusinessObject "Servisní a provozní historie"
E3. BusinessObject "Provozní údaje"
E4. AndJunction "Junction"
E5. BusinessObject "Pravidelná prohlídka"
E6. Product "Evidence servisní a provozní historie"
E7. BusinessService "Evidence provozních údajů" (inside E6)
E8. BusinessService "Evidence pravidelných prohlídek" (inside E6)
E9. BusinessService "Evidence garančních servisních úkonů" (inside E6)
E10. BusinessService "Evidence nezáručních servisních úkonů" (inside E6)
E11. BusinessService "Evidence pojistných událostí" (inside E6)
E12. BusinessService "Evidence výrobní konfigurace auta" (inside E6)
E13. BusinessService "Evidence kontrol STK" (inside E6)
E14. BusinessObject "Garanční servisní úkon"
E15. BusinessObject "Nezáruční servisní úkon"
E16. BusinessFunction "Evidování servisní a provozní historie"
E17. BusinessFunction "Zapisování pravidelných prohlídek" (inside E16)
E18. BusinessFunction "Zapisování garančních servisních úkonů" (inside E16)
E19. BusinessFunction "Zapisování nezáručních servisních úkonů" (inside E16)
E20. BusinessObject "Výrobní konfigurace auta"
E21. BusinessObject "Pojistná událost"
E22. BusinessFunction "Prohlížení provozních údajů" (inside E16)
E23. BusinessFunction "Prohlížení pravidelných prohlídek" (inside E16)
E24. BusinessFunction "Prohlížení garančních servisních úkonů" (inside E16)
E25. BusinessFunction "Prohlížení nezáručních servisních úkonů" (inside E16)
E26. BusinessFunction "Prohlížení pojistných událostí" (inside E16)
E27. BusinessFunction "Prohlížení výrobních konfigurací aut" (inside E16)
E28. BusinessFunction "Prohlížení kontrol STK" (inside E16)
E29. BusinessObject "Kontrola STK"

Relationships:
R1. Aggregation from E2 to E5
R2. Aggregation from E2 to E21
R3. Aggregation from E2 to E29
R4. Aggregation from E2 to E20
R5. Aggregation from E2 to E15
R6. Aggregation from E2 to E3
R7. Aggregation from E2 to E14
R8. Serving from E13 to E4
R9. Serving from E7 to E4
R10. Serving from E12 to E4
R11. Serving from E10 to E4
R12. Serving from E9 to E4
R13. Serving from E8 to E4
R14. Serving from E11 to E4
R15. Access with accessType=Write from E16 to E2
R16. Realization from E17 to E8
R17. Realization from E18 to E9
R18. Realization from E19 to E10
R19. Realization from E22 to E7
R20. Realization from E23 to E8
R21. Realization from E24 to E9
R22. Realization from E25 to E10
R23. Realization from E26 to E11
R24. Realization from E27 to E12
R25. Realization from E28 to E13
R26. Serving from E4 to E1
