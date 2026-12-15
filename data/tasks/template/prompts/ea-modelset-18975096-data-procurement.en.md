Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 7 elements and 6 relationships.
Title: Data Procurement

Elements:
E1. ApplicationInteraction "Personal Data Connection Interaction"
E2. Product "Data Gateway"
E3. ApplicationInterface "Data Procurement Interface" (inside E2)
E4. ApplicationService "Data Procurement Service" (inside E2)
E5. ApplicationService "Gateway Storage Service" (inside E2)
E6. ApplicationService "Gateway Data Access Service" (inside E2)
E7. ApplicationService "Gateway Metadata Service" (inside E2)

Relationships:
R1. Serving from E5 to E6
R2. Serving from E5 to E7
R3. Serving from E5 to E4
R4. Serving from E6 to E7
R5. Serving from E4 to E3
R6. Association from E1 to E3
