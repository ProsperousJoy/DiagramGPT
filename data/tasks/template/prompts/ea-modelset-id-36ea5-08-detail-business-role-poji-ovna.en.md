Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 21 elements and 18 relationships.
Title: 08. Detail business role Pojišťovna

Elements:
E1. BusinessRole "Pojišťovna"
E2. AndJunction "Junction"
E3. BusinessObject "Servisní a provozní historie"
E4. BusinessObject "Provozní údaje"
E5. Product "Evidence servisní a provozní historie"
E6. BusinessObject "Nezáruční servisní úkon"
E7. BusinessService "Evidence provozních údajů" (inside E5)
E8. BusinessService "Evidence nezáručních servisních úkonů" (inside E5)
E9. BusinessService "Evidence pojistných událostí" (inside E5)
E10. BusinessService "Evidence výrobní konfigurace auta" (inside E5)
E11. BusinessService "Evidence protokolů o krádeži auta" (inside E5)
E12. BusinessObject "Výrobní konfigurace auta"
E13. BusinessFunction "Evidování servisní a provozní historie"
E14. BusinessObject "Pojistná událost"
E15. BusinessFunction "Prohlížení provozních údajů" (inside E13)
E16. BusinessFunction "Prohlížení nezáručních servisních úkonů" (inside E13)
E17. BusinessFunction "Zapisování pojistných událostí" (inside E13)
E18. BusinessFunction "Prohlížení pojistných událostí" (inside E13)
E19. BusinessFunction "Prohlížení výrobních konfigurací aut" (inside E13)
E20. BusinessFunction "Prohlížení protokolů o krádežích aut" (inside E13)
E21. BusinessObject "Protokol o krádeži auta"

Relationships:
R1. Aggregation from E3 to E21
R2. Aggregation from E3 to E4
R3. Aggregation from E3 to E14
R4. Aggregation from E3 to E6
R5. Aggregation from E3 to E12
R6. Serving from E7 to E2
R7. Serving from E10 to E2
R8. Serving from E8 to E2
R9. Serving from E11 to E2
R10. Serving from E9 to E2
R11. Access with accessType=Write from E13 to E3
R12. Realization from E17 to E9
R13. Realization from E15 to E7
R14. Realization from E16 to E8
R15. Realization from E18 to E9
R16. Realization from E19 to E10
R17. Realization from E20 to E11
R18. Serving from E2 to E1
