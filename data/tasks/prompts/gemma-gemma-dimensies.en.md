Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 6 elements and 4 relationships.
Title: Dimensies

Elements:
E1. Grouping "Dimensies"
E2. BusinessObject "Hoofdstuk"
E3. BusinessObject "Begroting"
E4. BusinessObject "Periode" (inside E1)
E5. BusinessObject "Archief"
E6. BusinessObject "Archiefstuk"

Relationships:
R1. Association with isDirected=true from E2 to E4 "binnen"
R2. Association with isDirected=true from E3 to E4 "valt binnen"
R3. Association with isDirected=true from E5 to E4 "stamt uit"
R4. Association with isDirected=true from E6 to E4 "stamt uit"
