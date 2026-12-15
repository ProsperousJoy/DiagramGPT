Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 35 elements and 22 relationships.
Title: Publicaties

Elements:
E1. DataObject "WRV: Publicaties"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. Label "Financiën" (inside E2)
E5. DataObject "Publicatie" (inside E1)
E6. DataObject "HuidigeGebruiker" (inside E1)
E7. DataObject "Contactgegeven" (inside E1)
E8. Label "Projectontwikkeling" (inside E2)
E9. Label "Relaties" (inside E2)
E10. Label "Overeenkomsten" (inside E2)
E11. DataObject "Eenheid" (inside E1)
E12. DataObject "Cluster" (inside E1)
E13. Label "Vastgoed" (inside E2)
E14. Label "Dossier" (inside E2)
E15. Label "Onderhoud" (inside E2)
E16. DataObject "Adres" (inside E1)
E17. DataObject "Eenheidadres" (inside E1)
E18. DataObject "Woonplaats" (inside E1)
E19. Label "Woonruimteverdeling" (inside E2)
E20. Label "Energie" (inside E2)
E21. Label "Kwaliteit" (inside E2)
E22. DataObject "Eenheidcriterium" (inside E1)
E23. DataObject "Buurt" (inside E1)
E24. Label "Algemeen" (inside E2)
E25. DataObject "Relatie" (inside E1)
E26. DataObject "Energieprestatie" (inside E1)
E27. DataObject "Wijk" (inside E1)
E28. DataObject "NatuurlijkPersoon" (inside E1)
E29. DataObject "Renovatie" (inside E1)
E30. DataObject "Gemeente" (inside E1)
E31. DataObject "Prijscomponent" (inside E1)
E32. DataObject "Ruimte" (inside E1)
E33. DataObject "Geometrie" (inside E1)
E34. DataObject "Pand" (inside E1)
E35. DataObject "Punt" (inside E1)

Relationships:
R1. Association with isDirected=true from E5 to E6 "huidigeGebruiker"
R2. Association with isDirected=true from E5 to E11 "eenheden"
R3. Association with isDirected=true from E5 to E12 "clusters"
R4. Specialization from E28 to E25
R5. Specialization from E17 to E16
R6. Association with isDirected=true from E17 to E18 "woonplaats"
R7. Association with isDirected=true from E17 to E23 "buurt"
R8. Association with isDirected=true from E17 to E27 "wijk"
R9. Association with isDirected=true from E17 to E30 "gemeente"
R10. Association with isDirected=true from E17 to E33 "geometrie"
R11. Association with isDirected=true from E6 to E7 "contactgegevens"
R12. Association with isDirected=true from E6 to E25 "relatie"
R13. Association with isDirected=true from E11 to E34 "panden"
R14. Association with isDirected=true from E11 to E25 "relaties"
R15. Association with isDirected=true from E11 to E16 "adres"
R16. Association with isDirected=true from E11 to E22 "criteria"
R17. Association with isDirected=true from E11 to E26 "energieprestaties"
R18. Association with isDirected=true from E11 to E29 "renovatie"
R19. Association with isDirected=true from E11 to E12 "clusters"
R20. Association with isDirected=true from E11 to E31 "prijscomponenten"
R21. Association with isDirected=true from E11 to E32 "ruimten"
R22. Specialization from E35 to E33
