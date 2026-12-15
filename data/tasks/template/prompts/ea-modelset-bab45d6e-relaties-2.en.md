Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 28 elements and 19 relationships.
Title: Relaties

Elements:
E1. DataObject "BRG: Relaties"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. DataObject "Contactgegeven" (inside E1)
E5. DataObject "Relatie" (inside E1)
E6. DataObject "Relatiegroep" (inside E1)
E7. Label "Financiën" (inside E2)
E8. Label "Projectontwikkeling" (inside E2)
E9. Label "Relaties" (inside E2)
E10. DataObject "Rechtspersoon" (inside E1)
E11. Label "Overeenkomsten" (inside E2)
E12. Label "Vastgoed" (inside E2)
E13. Label "Dossier" (inside E2)
E14. DataObject "RelatieAdres" (inside E1)
E15. DataObject "Relatierol" (inside E1)
E16. Label "Onderhoud" (inside E2)
E17. DataObject "NatuurlijkPersoon" (inside E1)
E18. Label "Woonruimteverdeling" (inside E2)
E19. Label "Energie" (inside E2)
E20. Label "Kwaliteit" (inside E2)
E21. DataObject "Adres" (inside E1)
E22. DataObject "Woonplaats" (inside E1)
E23. Label "Algemeen" (inside E2)
E24. DataObject "Opleiding" (inside E1)
E25. DataObject "Account" (inside E1)
E26. DataObject "BuitenlandsAdres" (inside E1)
E27. DataObject "Eenheidadres" (inside E1)
E28. DataObject "Postadres" (inside E1)

Relationships:
R1. Association with isDirected=true from E17 to E24 "opleidingen"
R2. Association with isDirected=true from E17 to E25 "Account"
R3. Specialization from E17 to E5
R4. Association with isDirected=true from E5 to E14 "adressen"
R5. Association with isDirected=true from E5 to E6 "groepen"
R6. Association with isDirected=true from E5 to E4 "contactgegevens"
R7. Association with isDirected=true from E5 to E15 "rollen"
R8. Association with isDirected=true from E14 to E21 "adres"
R9. Specialization from E6 to E5
R10. Association with isDirected=true from E6 to E5 "relaties"
R11. Association with isDirected=true from E15 to E4 "contactgegevens"
R12. Association with isDirected=true from E15 to E14 "relatieadressen"
R13. Specialization from E10 to E5
R14. Association with isDirected=true from E10 to E5 "relaties"
R15. Specialization from E26 to E21
R16. Association with isDirected=true from E28 to E22 "woonplaats"
R17. Specialization from E28 to E21
R18. Specialization from E27 to E21
R19. Association with isDirected=true from E27 to E22 "woonplaats"
