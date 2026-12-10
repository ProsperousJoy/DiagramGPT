Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 7 relationships.
Title: Investment Management

Elements:
E1. Label "ESDC's Investment Management https://iservice.prv/eng/finance/ipprocess/index.shtml"
E2. BusinessObject "Project (Business Object)"
E3. BusinessObject "Acquired Service (Business Object)"
E4. BusinessObject "Asset (Business Object)"
E5. Label "2022-01-12"
E6. BusinessProcess "Major Project >$5M (Business Process)"
E7. BusinessProcess "Project Size Identification (Business Process)"
E8. BusinessProcess "Major Project $2.5M to $5M (Business Process)"
E9. AndJunction "Junction"
E10. BusinessProcess "Identify Investment Type (Business Process)"
E11. BusinessEvent "Investment Need Identified (Business Event)"
E12. BusinessProcess "Major Project Up To $2.5M (Business Process)"
E13. AndJunction "Junction"
E14. Node "Node"
E15. Facility "Facility"

Relationships:
R1. Triggering from E11 to E10
R2. Triggering from E13 to E7 "PROJECT"
R3. Triggering from E10 to E13
R4. Triggering from E7 to E9
R5. Triggering from E9 to E6
R6. Triggering from E9 to E8
R7. Triggering from E9 to E12
