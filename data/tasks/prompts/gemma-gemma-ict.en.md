Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 32 elements and 27 relationships.
Title: ICT

Elements:
E1. Grouping "ICT"
E2. BusinessObject "Log" (inside E1)
E3. BusinessObject "Toegangsmiddel" (inside E1)
E4. BusinessObject "Externe Bron" (inside E1)
E5. BusinessObject "Software" (inside E1)
E6. BusinessObject "Licentie" (inside E1)
E7. BusinessObject "CMDB-item" (inside E1)
E8. BusinessObject "Gegeven" (inside E1)
E9. BusinessObject "Vervoersmiddel" (inside E1)
E10. BusinessObject "Database" (inside E1)
E11. BusinessObject "Server" (inside E1)
E12. BusinessObject "Linkbaar CMDB-item" (inside E1)
E13. BusinessObject "Package" (inside E1)
E14. BusinessObject "Leverancier"
E15. BusinessObject "Notitie" (inside E1)
E16. BusinessObject "Gebruikerrol" (inside E1)
E17. BusinessObject "Versie" (inside E1)
E18. BusinessObject "Applicatie" (inside E1)
E19. BusinessObject "Medewerker"
E20. BusinessObject "Telefoniegegevens" (inside E1)
E21. BusinessObject "Storing" (inside E1)
E22. BusinessObject "Aanvraag" (inside E1)
E23. BusinessObject "Hardware" (inside E1)
E24. BusinessObject "Wijzigingsverzoek" (inside E1)
E25. BusinessObject "Inventaris" (inside E1)
E26. BusinessObject "Melding" (inside E1)
E27. BusinessObject "Nertwerkcomponent" (inside E1)
E28. BusinessObject "Domein/Taakveld" (inside E1)
E29. BusinessObject "Dienst" (inside E1)
E30. BusinessObject "Product" (inside E1)
E31. BusinessObject "Document"
E32. BusinessObject "Batch"

Relationships:
R1. Association with isDirected=true from E4 to E8 "levert"
R2. Association with isDirected=true from E18 to E31 "heeft documenten"
R3. Association with isDirected=true from E18 to E14 "heeft leverancier"
R4. Association with isDirected=true from E18 to E13 "heeft packages"
R5. Association with isDirected=true from E18 to E17 "heeft versies"
R6. Association with isDirected=true from E18 to E19 "rollen"
R7. Specialization from E18 to E12
R8. Association with isDirected=true from E18 to E8 "bevat"
R9. Association with isDirected=true from E18 to E32 "heeft herkomst"
R10. Association with isDirected=true from E18 to E15 "heeft notities"
R11. Association with isDirected=true from E11 to E14 "heeft leverancier"
R12. Specialization from E11 to E12
R13. Specialization from E12 to E7
R14. Specialization from E10 to E12
R15. Association with isDirected=true from E10 to E11 "server van database"
R16. Association with isDirected=true from E7 to E2 "heeft changelog"
R17. Specialization from E3 to E7
R18. Specialization from E5 to E7
R19. Specialization from E6 to E7
R20. Specialization from E9 to E7
R21. Specialization from E23 to E7
R22. Specialization from E25 to E7
R23. Specialization from E27 to E7
R24. Association with isDirected=true from E15 to E19 "auteur"
R25. Association with isDirected=true from E29 to E28 "valt binnen"
R26. Association with isDirected=true from E29 to E30 "betreft"
R27. Association with isDirected=true from E28 to E30 "valt binnen"
