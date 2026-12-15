Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 30 elements and 27 relationships.
Title: 10. Detail business role Třetí strana

Elements:
E1. BusinessRole "Třetí strana"
E2. BusinessObject "Servisní a provozní historie"
E3. BusinessObject "Provozní údaje"
E4. BusinessObject "Pravidelná prohlídka"
E5. AndJunction "Junction"
E6. Product "Evidence servisní a provozní historie"
E7. BusinessObject "Garanční servisní úkon"
E8. BusinessService "Evidence provozních údajů" (inside E6)
E9. BusinessService "Evidence pravidelných prohlídek" (inside E6)
E10. BusinessService "Evidence garančních servisních úkonů" (inside E6)
E11. BusinessService "Evidence nezáručních servisních úkonů" (inside E6)
E12. BusinessService "Evidence pojistných událostí" (inside E6)
E13. BusinessService "Evidence výrobní konfigurace auta" (inside E6)
E14. BusinessService "Evidence protokolů o krádeži auta" (inside E6)
E15. BusinessService "Evidence kontrol STK" (inside E6)
E16. BusinessObject "Nezáruční servisní úkon"
E17. BusinessObject "Výrobní konfigurace auta"
E18. BusinessFunction "Evidování servisní a provozní historie"
E19. BusinessFunction "Prohlížení provozních údajů" (inside E18)
E20. BusinessFunction "Prohlížení pravidelných prohlídek" (inside E18)
E21. BusinessFunction "Prohlížení garančních servisních úkonů" (inside E18)
E22. BusinessFunction "Prohlížení nezáručních servisních úkonů" (inside E18)
E23. BusinessFunction "Zapisování nezáručních servisních úkonů" (inside E18)
E24. BusinessFunction "Prohlížení pojistných událostí" (inside E18)
E25. BusinessFunction "Prohlížení výrobních konfigurací aut" (inside E18)
E26. BusinessFunction "Prohlížení protokolů o krádežích aut" (inside E18)
E27. BusinessFunction "Prohlížení kontrol STK" (inside E18)
E28. BusinessObject "Pojistná událost"
E29. BusinessObject "Protokol o krádeži auta"
E30. BusinessObject "Kontrola STK"

Relationships:
R1. Aggregation from E2 to E30
R2. Aggregation from E2 to E3
R3. Aggregation from E2 to E17
R4. Aggregation from E2 to E29
R5. Aggregation from E2 to E16
R6. Aggregation from E2 to E28
R7. Aggregation from E2 to E4
R8. Aggregation from E2 to E7
R9. Serving from E15 to E5
R10. Serving from E8 to E5
R11. Serving from E13 to E5
R12. Serving from E11 to E5
R13. Serving from E10 to E5
R14. Serving from E9 to E5
R15. Serving from E14 to E5
R16. Serving from E12 to E5
R17. Access with accessType=Write from E18 to E2
R18. Realization from E19 to E8
R19. Realization from E20 to E9
R20. Realization from E21 to E10
R21. Realization from E22 to E11
R22. Realization from E24 to E12
R23. Realization from E25 to E13
R24. Realization from E26 to E14
R25. Realization from E27 to E15
R26. Realization from E23 to E11
R27. Serving from E5 to E1
