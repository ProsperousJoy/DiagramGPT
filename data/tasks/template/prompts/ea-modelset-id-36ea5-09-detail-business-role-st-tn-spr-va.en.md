Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 13 relationships.
Title: 09. Detail business role Státní správa

Elements:
E1. BusinessRole "Státní správa"
E2. AndJunction "Junction"
E3. Product "Evidence servisní a provozní historie"
E4. BusinessService "Evidence provozních údajů" (inside E3)
E5. BusinessService "Evidence protokolů o krádeži auta" (inside E3)
E6. BusinessService "Evidence kontrol STK" (inside E3)
E7. BusinessObject "Servisní a provozní historie"
E8. BusinessObject "Provozní údaje"
E9. BusinessFunction "Evidování servisní a provozní historie"
E10. BusinessObject "Protokol o krádeži auta"
E11. BusinessFunction "Prohlížení provozních údajů" (inside E9)
E12. BusinessFunction "Zapisování protokolů o krádežích aut" (inside E9)
E13. BusinessFunction "Prohlížení protokolů o krádežích aut" (inside E9)
E14. BusinessFunction "Zapisování kontroly STK" (inside E9)
E15. BusinessFunction "Prohlížení kontrol STK" (inside E9)
E16. BusinessObject "Kontrola STK"

Relationships:
R1. Aggregation from E7 to E16
R2. Aggregation from E7 to E8
R3. Aggregation from E7 to E10
R4. Serving from E6 to E2
R5. Serving from E4 to E2
R6. Serving from E5 to E2
R7. Access with accessType=Write from E9 to E7
R8. Realization from E12 to E5
R9. Realization from E14 to E6
R10. Realization from E11 to E4
R11. Realization from E13 to E5
R12. Realization from E15 to E6
R13. Serving from E2 to E1
