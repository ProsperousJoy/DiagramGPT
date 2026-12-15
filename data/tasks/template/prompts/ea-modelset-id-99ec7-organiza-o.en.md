Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 7 elements and 7 relationships.
Title: Organização

Elements:
E1. BusinessActor "PICK"
E2. BusinessActor "Departamento de Vendas"
E3. BusinessActor "Departamento de Operações"
E4. BusinessActor "Departamento de Projetos"
E5. BusinessActor "Unidade de Hardware"
E6. BusinessActor "Unidade de Software"
E7. BusinessCollaboration "Equipa de Hardware e Software"

Relationships:
R1. Aggregation from E1 to E2
R2. Aggregation from E1 to E4
R3. Aggregation from E1 to E3
R4. Aggregation from E3 to E5
R5. Aggregation from E3 to E6
R6. Aggregation from E7 to E5
R7. Aggregation from E7 to E6
