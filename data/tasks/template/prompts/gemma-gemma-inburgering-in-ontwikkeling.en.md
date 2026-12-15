Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 17 elements and 14 relationships.
Title: Inburgering (In ontwikkeling)

Elements:
E1. Grouping "Inburgering (In ontwikkeling)"
E2. BusinessObject "KNM?" (inside E1)
E3. BusinessObject "Leerroute" (inside E1)
E4. BusinessObject "PIP" (inside E1)
E5. BusinessObject "Brede Intake" (inside E1)
E6. BusinessObject "Gezinsmigrant en Overige migrant" (inside E1)
E7. BusinessObject "Examen" (inside E1)
E8. BusinessObject "Verblijfplaats AZC" (inside E1)
E9. BusinessObject "Inburgeringstraject" (inside E1)
E10. BusinessObject "MAP" (inside E1)
E11. BusinessObject "Inburgeraar" (inside E1)
E12. BusinessObject "Verblijfplaats" (inside E1)
E13. BusinessObject "Asielstatushouder" (inside E1)
E14. BusinessObject "PVT" (inside E1)
E15. BusinessObject "Vreemdeling" (inside E1)
E16. BusinessObject "NatuurlijkPersoon"
E17. BusinessObject "Gemeente"

Relationships:
R1. Specialization from E6 to E11
R2. Specialization from E11 to E15
R3. Association with isDirected=true from E9 to E11 "Heeft"
R4. Association with isDirected=true from E5 to E9 "onderdeel van"
R5. Association with isDirected=true from E7 to E9 "Afgerond met"
R6. Association with isDirected=true from E10 to E9 "Onderdeel van"
R7. Association with isDirected=true from E14 to E9 "Onderdeel van"
R8. Association with isDirected=true from E4 to E5 "Leid tot"
R9. Specialization from E13 to E11
R10. Association with isDirected=true from E13 to E17 "is gekoppeld aan"
R11. Association with isDirected=true from E13 to E8 "verblijft"
R12. Association with isDirected=true from E3 to E4 "afgesproken in"
R13. Association with isDirected=true from E2 to E3 "Onderdeel van"
R14. Specialization from E15 to E16
