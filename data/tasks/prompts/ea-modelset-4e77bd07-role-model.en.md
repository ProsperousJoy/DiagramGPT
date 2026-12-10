Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 7 elements and 2 relationships.
Title: Role Model

Elements:
E1. BusinessRole "DAE Governor"
E2. BusinessRole "Data Consumer"
E3. BusinessRole "Data Provider"
E4. BusinessObject "Data"
E5. BusinessRole "Authoritative Data Source"
E6. BusinessRole "Deputy Data Subject"
E7. BusinessRole "Data Subject"

Relationships:
R1. Serving from E3 to E2 "Provides Data"
R2. Serving from E6 to E7 "Acts on Behalf"
