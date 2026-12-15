Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 18 elements and 15 relationships.
Title: 06. Detail business role Automobilka

Elements:
E1. BusinessRole "Automobilka"
E2. AndJunction "Junction"
E3. Product "Evidence servisní a provozní historie"
E4. BusinessObject "Servisní a provozní historie"
E5. BusinessObject "Provozní údaje"
E6. BusinessService "Evidence provozních údajů" (inside E3)
E7. BusinessService "Evidence pravidelných prohlídek" (inside E3)
E8. BusinessService "Evidence garančních servisních úkonů" (inside E3)
E9. BusinessService "Evidence výrobní konfigurace auta" (inside E3)
E10. BusinessObject "Pravidelná prohlídka"
E11. BusinessObject "Garanční servisní úkon"
E12. BusinessFunction "Evidování servisní a provozní historie"
E13. BusinessFunction "Prohlížení provozních údajů" (inside E12)
E14. BusinessFunction "Prohlížení pravidelných prohlídek" (inside E12)
E15. BusinessFunction "Prohlížení garančních servisních úkonů" (inside E12)
E16. BusinessFunction "Zapisování výrobních konfigurací aut" (inside E12)
E17. BusinessFunction "Prohlížení výrobních konfigurací aut" (inside E12)
E18. BusinessObject "Výrobní konfigurace auta"

Relationships:
R1. Aggregation from E4 to E5
R2. Aggregation from E4 to E10
R3. Aggregation from E4 to E18
R4. Aggregation from E4 to E11
R5. Serving from E6 to E2
R6. Serving from E9 to E2
R7. Serving from E8 to E2
R8. Serving from E7 to E2
R9. Access with accessType=Write from E12 to E4
R10. Realization from E16 to E9
R11. Realization from E13 to E6
R12. Realization from E14 to E7
R13. Realization from E15 to E8
R14. Realization from E17 to E9
R15. Serving from E2 to E1
