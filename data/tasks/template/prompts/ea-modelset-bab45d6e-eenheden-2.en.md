Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 30 elements and 15 relationships.
Title: Eenheden

Elements:
E1. DataObject "VHE: Eenheden"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. Label "Financiën" (inside E2)
E5. DataObject "Prijscomponent" (inside E1)
E6. DataObject "Eenheid" (inside E1)
E7. Label "Projectontwikkeling" (inside E2)
E8. DataObject "Eenheidcriterium" (inside E1)
E9. Label "Relaties" (inside E2)
E10. Label "Overeenkomsten" (inside E2)
E11. DataObject "Relatie" (inside E1)
E12. Label "Vastgoed" (inside E2)
E13. DataObject "Energieprestatie" (inside E1)
E14. Label "Dossier" (inside E2)
E15. Label "Onderhoud" (inside E2)
E16. DataObject "Relatierol" (inside E1)
E17. Label "Woonruimteverdeling" (inside E2)
E18. DataObject "Ruimte" (inside E1)
E19. Label "Energie" (inside E2)
E20. Label "Kwaliteit" (inside E2)
E21. Label "Algemeen" (inside E2)
E22. DataObject "Pand" (inside E1)
E23. DataObject "Adres" (inside E1)
E24. DataObject "Cluster" (inside E1)
E25. DataObject "Eenheidadres" (inside E1)
E26. DataObject "Buurt" (inside E1)
E27. DataObject "Wijk" (inside E1)
E28. DataObject "Woonplaats" (inside E1)
E29. DataObject "Gemeente" (inside E1)
E30. DataObject "Stadsdeel" (inside E1)

Relationships:
R1. Association with isDirected=true from E6 to E23 "adres"
R2. Association with isDirected=true from E6 to E5 "prijscomponenten"
R3. Association with isDirected=true from E6 to E8 "criteria"
R4. Association with isDirected=true from E6 to E13 "energieprestaties"
R5. Association with isDirected=true from E6 to E22 "panden"
R6. Association with isDirected=true from E6 to E24 "clusters"
R7. Association with isDirected=true from E6 to E11 "relaties"
R8. Association with isDirected=true from E6 to E18 "ruimten"
R9. Association with isDirected=true from E27 to E30 "stadsdeel"
R10. Specialization from E25 to E23
R11. Association with isDirected=true from E25 to E27 "wijk"
R12. Association with isDirected=true from E25 to E28 "woonplaats"
R13. Association with isDirected=true from E25 to E26 "buurt"
R14. Association with isDirected=true from E25 to E29 "gemeente"
R15. Association with isDirected=true from E11 to E16 "rollen"
