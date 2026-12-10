Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 5 elements and 6 relationships.
Title: Bouwstenen-services

Elements:
E1. BusinessService "Bedrijfsservice"
E2. BusinessProcess "Bedrijfsproces"
E3. BusinessService "Deelservice"
E4. BusinessProcess "Deelproces"
E5. BusinessProcess "Processtap"

Relationships:
R1. Aggregation from E1 to E3
R2. Aggregation from E2 to E4
R3. Realization from E2 to E1
R4. Aggregation from E4 to E5
R5. Realization from E4 to E3
R6. Realization from E5 to E3
