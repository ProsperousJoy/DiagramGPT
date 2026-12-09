Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 9 relationships.
Title: Overview

Elements:
E1. BusinessActor "Individual"
E2. BusinessActor "Organization"
E3. Product "Data Gateway"
E4. BusinessActor "Data Authority"
E5. Product "Data Station"
E6. BusinessObject "Data" (inside E5)
E7. BusinessRole "Data Consumer"
E8. BusinessRole "Data Provider"
E9. BusinessObject "Train"

Relationships:
R1. Serving from E3 to E1 "owner"
R2. Association from E3 to E5 "connectsTo"
R3. Serving from E5 to E8 "providesData"
R4. Serving from E5 to E7 "usesData"
R5. Serving from E5 to E4 "owner"
R6. Specialization from E1 to E4
R7. Specialization from E2 to E4
R8. Association from E9 to E5 "visits"
R9. Association from E9 to E7 "owner"
