Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 18 relationships.
Title: Subsidies

Elements:
E1. Grouping "Subsidies"
E2. BusinessObject "Subsidiebeschikking" (inside E1)
E3. BusinessObject "Rapportagemoment" (inside E1)
E4. BusinessObject "Document"
E5. BusinessObject "Sector" (inside E1)
E6. BusinessObject "Subsidieprogramma" (inside E1)
E7. BusinessObject "Taak" (inside E1)
E8. BusinessObject "Subsidieaanvraag" (inside E1)
E9. BusinessObject "Subsidie" (inside E1)
E10. BusinessObject "OrganisatorischeEenheid"
E11. BusinessObject "Zaak"
E12. BusinessObject "Rechtspersoon"
E13. BusinessObject "Medewerker"
E14. BusinessObject "Kostenplaats"

Relationships:
R1. Association with isDirected=true from E3 to E4 "heeft"
R2. Association with isDirected=true from E9 to E14 "heeft"
R3. Association with isDirected=true from E9 to E11 "heeft"
R4. Association with isDirected=true from E9 to E7 "heeft"
R5. Association with isDirected=true from E9 to E3 "heeft"
R6. Association with isDirected=true from E9 to E13 "behandelaar"
R7. Association with isDirected=true from E9 to E12 "verstrekker"
R8. Association with isDirected=true from E9 to E5 "valt binnen"
R9. Association with isDirected=true from E9 to E4 "heeft"
R10. Association with isDirected=true from E2 to E9 "betreft"
R11. Association with isDirected=true from E8 to E9 "betreft"
R12. Association with isDirected=true from E8 to E2 "mondt uit"
R13. Association with isDirected=true from E6 to E10 "verantwoordelijk voor"
R14. Association with isDirected=true from E6 to E9 "gaat over"
R15. Association with isDirected=true from E7 to E12 "projectleider"
R16. Association with isDirected=true from E12 to E9 "aanvrager"
R17. Association with isDirected=true from E12 to E3 "projectleider"
R18. Association with isDirected=true from E13 to E9 "aanvrager"
