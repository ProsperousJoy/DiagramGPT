Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 6 elements and 4 relationships.
Title: Economie

Elements:
E1. Grouping "Economie"
E2. BusinessObject "Werkgelegenheid" (inside E1)
E3. BusinessObject "Vestiging"
E4. BusinessObject "Hotel" (inside E1)
E5. BusinessObject "Hotelbezoek" (inside E1)
E6. BusinessObject "Verkooppunt" (inside E1)

Relationships:
R1. Specialization from E4 to E3
R2. Association with isDirected=true from E4 to E5 "heeft"
R3. Specialization from E6 to E3
R4. Association with isDirected=true from E3 to E2 "heeft"
