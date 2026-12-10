Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 6 elements and 4 relationships.
Title: Train Station business interaction

Elements:
E1. BusinessRole "Data Consumer"
E2. Product "Data Station"
E3. BusinessService "Personal Health Train"
E4. BusinessService "Secure Runtime Environment" (inside E2)
E5. BusinessObject "Data" (inside E2)
E6. BusinessProcess "Algorithm" (inside E3)

Relationships:
R1. Serving from E3 to E1
R2. Flow from E6 to E4 "runs at"
R3. Serving from E2 to E1 "usesData"
R4. Access with accessType=Write from E4 to E5
