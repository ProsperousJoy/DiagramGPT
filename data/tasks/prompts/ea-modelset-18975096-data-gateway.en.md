Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 6 elements and 5 relationships.
Title: Data Gateway

Elements:
E1. Product "Data Gateway"
E2. ApplicationInterface "Data Procurement Interface" (inside E1)
E3. ApplicationService "Data Procurement Service" (inside E1)
E4. ApplicationService "Gateway Storage Service" (inside E1)
E5. ApplicationService "Gateway Data Access Service" (inside E1)
E6. ApplicationService "Gateway Metadata Service" (inside E1)

Relationships:
R1. Serving from E4 to E5
R2. Serving from E4 to E3
R3. Serving from E4 to E6
R4. Serving from E5 to E6
R5. Serving from E3 to E2
