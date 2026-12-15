Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 7 elements and 4 relationships.
Title: 04. Enterprise business function usage of CRM application functions

Elements:
E1. Label "Enterprise Business Function Usage of CRM Application Functions"
E2. BusinessFunction "Enterprise: Marketing & Sales"
E3. BusinessFunction "Enterprise: Customer Service"
E4. ApplicationFunction "CRM"
E5. ApplicationFunction "Acquisition" (inside E4)
E6. ApplicationFunction "Understanding" (inside E4)
E7. ApplicationFunction "Retention" (inside E4)

Relationships:
R1. Serving from E5 to E2
R2. Serving from E6 to E2
R3. Serving from E6 to E3
R4. Serving from E7 to E3
