Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 7 elements and 4 relationships.
Title: 05. Detail business role Automobil

Elements:
E1. BusinessRole "Automobil"
E2. Product "Evidence servisní a provozní historie"
E3. BusinessService "Evidence provozních údajů" (inside E2)
E4. BusinessFunction "Evidování servisní a provozní historie"
E5. BusinessFunction "Zapisování provozních údajů" (inside E4)
E6. BusinessObject "Servisní a provozní historie"
E7. BusinessObject "Provozní údaje"

Relationships:
R1. Aggregation from E6 to E7
R2. Serving from E3 to E1
R3. Access with accessType=Write from E4 to E6
R4. Realization from E5 to E3
