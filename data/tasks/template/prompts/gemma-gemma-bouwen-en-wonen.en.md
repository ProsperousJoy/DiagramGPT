Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 7 relationships.
Title: Bouwen en Wonen

Elements:
E1. Grouping "Bouwen en Wonen"
E2. BusinessObject "NatuurlijkPersoon"
E3. BusinessObject "Projectleider" (inside E1)
E4. BusinessObject "NietNatuurlijkPersoon"
E5. BusinessObject "Projectontwikkelaar" (inside E1)
E6. BusinessObject "Plan" (inside E1)
E7. BusinessObject "Gebouw" (inside E1)
E8. BusinessObject "Programma"
E9. BusinessObject "Omgevingsvergunning"

Relationships:
R1. Association with isDirected=true from E6 to E7 "Bestaat uit"
R2. Association with isDirected=true from E3 to E6 "is projectleider van"
R3. Specialization from E3 to E2
R4. Specialization from E5 to E4
R5. Association with isDirected=true from E5 to E6 "heeft"
R6. Association with isDirected=true from E8 to E6 "binnen programma"
R7. Association with isDirected=true from E9 to E6 "betrekking op"
