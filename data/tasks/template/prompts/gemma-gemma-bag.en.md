Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 11 relationships.
Title: BAG

Elements:
E1. Grouping "BAG"
E2. BusinessObject "Buurt" (inside E1)
E3. BusinessObject "Wijk" (inside E1)
E4. BusinessObject "OpenbareRuimte" (inside E1)
E5. BusinessObject "Nummeraanduiding" (inside E1)
E6. BusinessObject "Woonplaats" (inside E1)
E7. BusinessObject "Gemeente" (inside E1)
E8. BusinessObject "AdresseerbaarObject" (inside E1)
E9. BusinessObject "Pand" (inside E1)

Relationships:
R1. Association with isDirected=true from E2 to E3 "ligt in"
R2. Association with isDirected=true from E3 to E6 "Ligt in"
R3. Association with isDirected=true from E4 to E6 "Ligt in"
R4. Association with isDirected=true from E4 to E2 "Ligt in"
R5. Association with isDirected=true from E6 to E7 "Ligt in"
R6. Association with isDirected=true from E7 to E7 "is overgegaan in"
R7. Association with isDirected=true from E5 to E6 "Ligt in"
R8. Association with isDirected=true from E5 to E4 "Ligt aan"
R9. Association with isDirected=true from E8 to E5 "Heeft als hoofdadres"
R10. Association with isDirected=true from E8 to E9 "Maakt deel uit van"
R11. Association with isDirected=true from E8 to E5 "Heeft als Nevenadres"
