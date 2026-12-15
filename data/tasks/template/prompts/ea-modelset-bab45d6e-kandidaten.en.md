Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 35 elements and 26 relationships.
Title: Kandidaten

Elements:
E1. DataObject "WRV: Kandidaten"
E2. Grouping "Legenda informatiedomeinen"
E3. DataObject "Kandidaat" (inside E1)
E4. Label "Organisatie" (inside E2)
E5. DataObject "Contactgegeven" (inside E1)
E6. DataObject "Postadres" (inside E1)
E7. Label "Financiën" (inside E2)
E8. Label "Projectontwikkeling" (inside E2)
E9. Label "Relaties" (inside E2)
E10. DataObject "Relatierol" (inside E1)
E11. DataObject "Relatie" (inside E1)
E12. DataObject "RelatieAdres" (inside E1)
E13. DataObject "Adres" (inside E1)
E14. DataObject "Eenheidadres" (inside E1)
E15. DataObject "Woonplaats" (inside E1)
E16. Label "Overeenkomsten" (inside E2)
E17. Label "Vastgoed" (inside E2)
E18. Label "Dossier" (inside E2)
E19. DataObject "BuitenlandsAdres" (inside E1)
E20. Label "Onderhoud" (inside E2)
E21. DataObject "Overeenkomst" (inside E1)
E22. DataObject "Relatiegroep" (inside E1)
E23. DataObject "NatuurlijkPersoon" (inside E1)
E24. Label "Woonruimteverdeling" (inside E2)
E25. Label "Energie" (inside E2)
E26. Label "Kwaliteit" (inside E2)
E27. Label "Algemeen" (inside E2)
E28. DataObject "Inschrijving" (inside E1)
E29. DataObject "Inkomen" (inside E1)
E30. DataObject "Opleiding" (inside E1)
E31. DataObject "Woonsituatie" (inside E1)
E32. DataObject "Signalering" (inside E1)
E33. DataObject "Voorrangsregeling" (inside E1)
E34. DataObject "VoorrangsregelingProfiel" (inside E1)
E35. DataObject "AuthentiekGegeven" (inside E1)

Relationships:
R1. Association with isDirected=true from E23 to E32 "signaleringen"
R2. Association with isDirected=true from E23 to E30 "opleidingen"
R3. Association with isDirected=true from E23 to E29 "inkomens"
R4. Specialization from E23 to E11
R5. Association with isDirected=true from E23 to E31 "woonsituatie"
R6. Association with isDirected=true from E23 to E33 "voorrangsregelingen"
R7. Association with isDirected=true from E3 to E11 "relatie"
R8. Association with isDirected=true from E30 to E35 "authentiekGegeven"
R9. Association with isDirected=true from E29 to E35 "authentiekGegeven"
R10. Association with isDirected=true from E11 to E5 "contactgegevens"
R11. Association with isDirected=true from E11 to E10 "rollen"
R12. Association with isDirected=true from E11 to E21 "overeenkomsten"
R13. Association with isDirected=true from E11 to E12 "adressen"
R14. Association from E11 to E35 "authentiekGegeven"
R15. Specialization from E22 to E11
R16. Association with isDirected=true from E22 to E11 "relaties"
R17. Association with isDirected=true from E12 to E13 "adres"
R18. Association with isDirected=true from E6 to E15 "woonplaats"
R19. Specialization from E6 to E13
R20. Association with isDirected=true from E14 to E15 "woonplaats"
R21. Specialization from E14 to E13
R22. Specialization from E19 to E13
R23. Association with isDirected=true from E31 to E35 "authentiekGegeven"
R24. Specialization from E28 to E21
R25. Association with isDirected=true from E33 to E34 "profiel"
R26. Association with isDirected=true from E33 to E35 "authentiekgegeven"
