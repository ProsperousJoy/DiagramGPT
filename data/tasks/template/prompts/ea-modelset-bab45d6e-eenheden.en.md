Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 32 elements and 17 relationships.
Title: Eenheden

Elements:
E1. DataObject "WRV: Eenheden"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. DataObject "Eenheid" (inside E1)
E5. DataObject "Adres" (inside E1)
E6. Label "Financiën" (inside E2)
E7. DataObject "Cluster" (inside E1)
E8. Label "Projectontwikkeling" (inside E2)
E9. Label "Relaties" (inside E2)
E10. Label "Overeenkomsten" (inside E2)
E11. DataObject "Eenheidadres" (inside E1)
E12. DataObject "Woonplaats" (inside E1)
E13. DataObject "Eenheidcriterium" (inside E1)
E14. Label "Vastgoed" (inside E2)
E15. DataObject "Relatie" (inside E1)
E16. Label "Dossier" (inside E2)
E17. Label "Onderhoud" (inside E2)
E18. DataObject "Buurt" (inside E1)
E19. DataObject "Energieprestatie" (inside E1)
E20. Label "Woonruimteverdeling" (inside E2)
E21. Label "Energie" (inside E2)
E22. DataObject "Relatierol" (inside E1)
E23. Label "Kwaliteit" (inside E2)
E24. DataObject "Wijk" (inside E1)
E25. DataObject "Renovatie" (inside E1)
E26. Label "Algemeen" (inside E2)
E27. DataObject "Prijscomponent" (inside E1)
E28. DataObject "Gemeente" (inside E1)
E29. DataObject "Ruimte" (inside E1)
E30. DataObject "Geometrie" (inside E1)
E31. DataObject "Pand" (inside E1)
E32. DataObject "Punt" (inside E1)

Relationships:
R1. Association with isDirected=true from E4 to E7 "clusters"
R2. Association with isDirected=true from E4 to E13 "criteria"
R3. Association with isDirected=true from E4 to E5 "adres"
R4. Association with isDirected=true from E4 to E19 "energieprestaties"
R5. Association with isDirected=true from E4 to E25 "renovatie"
R6. Association with isDirected=true from E4 to E15 "relaties"
R7. Association with isDirected=true from E4 to E31 "panden"
R8. Association with isDirected=true from E4 to E27 "prijscomponenten"
R9. Association with isDirected=true from E4 to E29 "ruimten"
R10. Specialization from E32 to E30
R11. Association with isDirected=true from E15 to E22 "rollen"
R12. Specialization from E11 to E5
R13. Association with isDirected=true from E11 to E12 "woonplaats"
R14. Association with isDirected=true from E11 to E18 "buurt"
R15. Association with isDirected=true from E11 to E24 "wijk"
R16. Association with isDirected=true from E11 to E28 "gemeente"
R17. Association with isDirected=true from E11 to E30 "geometrie"
