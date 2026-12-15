Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 15 relationships.
Title: Participatie

Elements:
E1. Grouping "Participatie"
E2. BusinessObject "Doelgroep" (inside E1)
E3. BusinessObject "Tegenprestatie" (inside E1)
E4. BusinessObject "Fraudegegevens" (inside E1)
E5. BusinessObject "IngeschrevenPersoon"
E6. BusinessObject "Regeling" (inside E1)
E7. BusinessObject "Client"
E8. BusinessObject "Inkomensvoorziening" (inside E1)
E9. BusinessObject "Traject" (inside E1)
E10. BusinessObject "Participatiedossier" (inside E1)
E11. BusinessObject "Clientbegeleider"

Relationships:
R1. Association with isDirected=true from E10 to E11
R2. Association with isDirected=true from E7 to E10 "heeft"
R3. Association with isDirected=true from E7 to E3 "levert tegenprestatie"
R4. Association with isDirected=true from E7 to E8 "heeft voorziening"
R5. Association with isDirected=true from E7 to E4 "heeft fraudegegevens"
R6. Association with isDirected=true from E7 to E8 "Voorziening Bijstandspartij"
R7. Association with isDirected=true from E7 to E9 "heeft participatietraject"
R8. Association with isDirected=true from E7 to E2 "valt binnen doelgroep"
R9. Association with isDirected=true from E7 to E6 "heeft regeling"
R10. Association with isDirected=true from E7 to E8 "is partner van"
R11. Association with isDirected=true from E5 to E8 "heeft uitkering"
R12. Association with isDirected=true from E5 to E6
R13. Association with isDirected=true from E5 to E4 "heeft financiele situatie"
R14. Association with isDirected=true from E11 to E9 "begeleidt"
R15. Association with isDirected=true from E11 to E8
