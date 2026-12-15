Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 15 relationships.
Title: Archief

Elements:
E1. BusinessObject "Periode"
E2. Grouping "Archief"
E3. BusinessObject "NatuurlijkPersoon"
E4. BusinessObject "Bezoeker" (inside E2)
E5. BusinessObject "Aanvraag" (inside E2)
E6. BusinessObject "Nadere Toegang" (inside E2)
E7. BusinessObject "Archiefstuk" (inside E2)
E8. BusinessObject "Depot" (inside E2)
E9. BusinessObject "Uitgever" (inside E2)
E10. BusinessObject "Archief" (inside E2)
E11. BusinessObject "Rechthebbende" (inside E2)
E12. BusinessObject "Auteur" (inside E2)
E13. BusinessObject "Erfgoed Object"
E14. BusinessObject "Rechtspersoon"
E15. BusinessObject "Document"
E16. BusinessObject "Historisch Persoon"

Relationships:
R1. Association with isDirected=true from E10 to E1 "stamt uit"
R2. Association with isDirected=true from E10 to E11 "heeft"
R3. Specialization from E11 to E14
R4. Association with isDirected=true from E7 to E6 "heeft"
R5. Specialization from E7 to E15
R6. Association with isDirected=true from E7 to E8 "is te vinden in"
R7. Association with isDirected=true from E7 to E1 "stamt uit"
R8. Association with isDirected=true from E7 to E10 "is onderdeel van"
R9. Association with isDirected=true from E7 to E9 "heeft"
R10. Specialization from E7 to E13
R11. Specialization from E12 to E16
R12. Association with isDirected=true from E5 to E7 "voor"
R13. Specialization from E4 to E3
R14. Association with isDirected=true from E4 to E5 "doet"
R15. Specialization from E9 to E14
