Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 10 relationships.
Title: Organization Decomposition Diagram

Elements:
E1. BusinessActor "ArchiSurance"
E2. BusinessActor "Front Office"
E3. BusinessActor "Homeowner's & Travel Back Office"
E4. BusinessActor "Auto Back Office"
E5. BusinessActor "Shared Service Center"
E6. BusinessActor "Legal Expense Back Office"
E7. Location "Home & Away Headquarters"
E8. Location "PRO-FIT Headquarters"
E9. Location "LegallyYours Headquarters"

Relationships:
R1. Composition from E1 to E2
R2. Composition from E1 to E3
R3. Composition from E1 to E6
R4. Composition from E1 to E4
R5. Composition from E1 to E5
R6. Aggregation from E7 to E2
R7. Aggregation from E7 to E3
R8. Aggregation from E8 to E4
R9. Aggregation from E8 to E5
R10. Aggregation from E9 to E6
