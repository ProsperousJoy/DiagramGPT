Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 9 relationships.
Title: Generieke Entiteiten Erfgoed

Elements:
E1. BusinessObject "Auteur"
E2. Grouping "Generieke Entiteiten Erfgoed"
E3. BusinessObject "Historische Rol" (inside E2)
E4. BusinessObject "NatuurlijkPersoon"
E5. BusinessObject "Historisch Persoon" (inside E2)
E6. BusinessObject "Museumobject"
E7. BusinessObject "Tentoonstelling"
E8. BusinessObject "Erfgoed Object" (inside E2)
E9. BusinessObject "Archiefstuk"
E10. BusinessObject "Foto"
E11. BusinessObject "Video-opname"

Relationships:
R1. Association with isDirected=true from E5 to E8 "speelt rol in"
R2. Specialization from E5 to E4
R3. Specialization from E6 to E8
R4. Association with isDirected=true from E6 to E5 "heeft verbinding"
R5. Association with isDirected=true from E7 to E5 "is gewijd aan"
R6. Specialization from E1 to E5
R7. Association with isDirected=true from E10 to E8 "betreft"
R8. Association with isDirected=true from E11 to E8 "betreft"
R9. Specialization from E9 to E8
