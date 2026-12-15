Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 6 relationships.
Title: Vermogen

Elements:
E1. Grouping "Vermogen"
E2. BusinessObject "Hypotheek" (inside E1)
E3. BusinessObject "Profiel"
E4. BusinessObject "Onroerend goed" (inside E1)
E5. BusinessObject "Vermogenscomponent" (inside E1)
E6. BusinessObject "Waardepeiling" (inside E1)
E7. BusinessObject "Bankrekening" (inside E1)
E8. BusinessObject "Motorvoertuig" (inside E1)
E9. BusinessObject "Client"

Relationships:
R1. Specialization from E2 to E5 "Vermogenscomponent generaliseert Hypotheek"
R2. Specialization from E4 to E5 "Vermogenscomponent generaliseert Onroerend goed"
R3. Specialization from E7 to E5 "Vermogenscomponent generaliseert Bankrekening"
R4. Specialization from E8 to E5 "Vermogenscomponent generaliseert Motorvoertuig"
R5. Association with isDirected=true from E3 to E5 "bevat"
R6. Association with isDirected=true from E9 to E7 "bezit"
