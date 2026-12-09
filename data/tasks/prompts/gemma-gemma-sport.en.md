Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 12 relationships.
Title: Sport

Elements:
E1. Grouping "Sport"
E2. BusinessObject "NietNatuurlijkPersoon"
E3. BusinessObject "Sport" (inside E1)
E4. BusinessObject "Sportvereniging" (inside E1)
E5. BusinessObject "Sportpark" (inside E1)
E6. BusinessObject "Veld" (inside E1)
E7. BusinessObject "Belijning" (inside E1)
E8. BusinessObject "Bezetting" (inside E1)
E9. BusinessObject "Sportlocatie" (inside E1)
E10. BusinessObject "Sportmateriaal" (inside E1)
E11. BusinessObject "Binnenlocatie" (inside E1)
E12. BusinessObject "Onderhoudskosten" (inside E1)
E13. BusinessObject "School"
E14. BusinessObject "Wijk"
E15. BusinessObject "Verblijfsobject"

Relationships:
R1. Association with isDirected=true from E6 to E7 "heeft"
R2. Specialization from E11 to E9
R3. Association with isDirected=true from E11 to E15 "is gevestigd in"
R4. Association with isDirected=true from E11 to E10 "heeft"
R5. Association with isDirected=true from E11 to E7 "heeft"
R6. Association with isDirected=true from E11 to E14 "bedient"
R7. Association with isDirected=true from E4 to E9 "gebruikt"
R8. Association with isDirected=true from E4 to E3 "oefent uit"
R9. Specialization from E4 to E2
R10. Specialization from E5 to E9
R11. Association with isDirected=true from E5 to E6 "heeft"
R12. Association with isDirected=true from E13 to E9 "gebruikt"
