Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 5 elements and 2 relationships.
Title: Organisatie

Elements:
E1. Grouping "Organisatie"
E2. BusinessObject "Plan"
E3. BusinessObject "Programma" (inside E1)
E4. BusinessObject "Kostenplaats"
E5. BusinessObject "Project" (inside E1)

Relationships:
R1. Association with isDirected=true from E3 to E2 "binnen programma"
R2. Association with isDirected=true from E5 to E4 "heeft"
