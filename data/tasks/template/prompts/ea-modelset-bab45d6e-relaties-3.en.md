Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 33 elements and 22 relationships.
Title: Relaties

Elements:
E1. DataObject "WRV: Relaties"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. DataObject "Contactgegeven" (inside E1)
E5. DataObject "Relatie" (inside E1)
E6. DataObject "Relatiegroep" (inside E1)
E7. DataObject "Regeling" (inside E1)
E8. Label "Financiën" (inside E2)
E9. Label "Projectontwikkeling" (inside E2)
E10. Label "Relaties" (inside E2)
E11. DataObject "Rechtspersoon" (inside E1)
E12. DataObject "Voorrangsregeling" (inside E1)
E13. Label "Overeenkomsten" (inside E2)
E14. Label "Vastgoed" (inside E2)
E15. Label "Dossier" (inside E2)
E16. DataObject "RelatieAdres" (inside E1)
E17. DataObject "Relatierol" (inside E1)
E18. DataObject "NatuurlijkPersoon" (inside E1)
E19. DataObject "VoorrangsregelingProfiel" (inside E1)
E20. Label "Onderhoud" (inside E2)
E21. Label "Woonruimteverdeling" (inside E2)
E22. Label "Energie" (inside E2)
E23. DataObject "Adres" (inside E1)
E24. DataObject "Woonplaats" (inside E1)
E25. Label "Kwaliteit" (inside E2)
E26. Label "Algemeen" (inside E2)
E27. DataObject "Opleiding" (inside E1)
E28. DataObject "Account" (inside E1)
E29. DataObject "Inkomen" (inside E1)
E30. DataObject "Woonsituatie" (inside E1)
E31. DataObject "BuitenlandsAdres" (inside E1)
E32. DataObject "Eenheidadres" (inside E1)
E33. DataObject "Postadres" (inside E1)

Relationships:
R1. Association with isDirected=true from E5 to E17 "rollen"
R2. Association with isDirected=true from E5 to E4 "contactgegevens"
R3. Association with isDirected=true from E5 to E16 "adressen"
R4. Specialization from E6 to E5
R5. Association with isDirected=true from E6 to E5 "relaties"
R6. Specialization from E11 to E5
R7. Association with isDirected=true from E17 to E16 "relatieadressen"
R8. Association with isDirected=true from E17 to E4 "contactgegevens"
R9. Association with isDirected=true from E16 to E23 "adres"
R10. Association with isDirected=true from E18 to E29 "inkomens"
R11. Association with isDirected=true from E18 to E28 "Account"
R12. Association with isDirected=true from E18 to E27 "opleidingen"
R13. Specialization from E18 to E5
R14. Association with isDirected=true from E18 to E7 "regelingen"
R15. Association with isDirected=true from E18 to E12 "voorrangsregelingen"
R16. Association with isDirected=true from E18 to E30 "woonsituatie"
R17. Specialization from E33 to E23
R18. Association with isDirected=true from E33 to E24 "woonplaats"
R19. Association with isDirected=true from E32 to E24 "woonplaats"
R20. Specialization from E32 to E23
R21. Specialization from E31 to E23
R22. Association with isDirected=true from E12 to E19 "profiel"
