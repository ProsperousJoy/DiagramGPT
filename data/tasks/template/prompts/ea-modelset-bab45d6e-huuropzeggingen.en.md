Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 22 elements and 10 relationships.
Title: Huuropzeggingen

Elements:
E1. DataObject "VHE: Huuropzeggingen"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. DataObject "Huuropzegging" (inside E1)
E5. DataObject "Relatie" (inside E1)
E6. DataObject "Relatierol" (inside E1)
E7. Label "Financiën" (inside E2)
E8. Label "Projectontwikkeling" (inside E2)
E9. Label "Relaties" (inside E2)
E10. Label "Overeenkomsten" (inside E2)
E11. Label "Vastgoed" (inside E2)
E12. DataObject "RelatieAdres" (inside E1)
E13. Label "Dossier" (inside E2)
E14. Label "Onderhoud" (inside E2)
E15. Label "Woonruimteverdeling" (inside E2)
E16. Label "Energie" (inside E2)
E17. DataObject "Adres" (inside E1)
E18. DataObject "Afspraak" (inside E1)
E19. Label "Kwaliteit" (inside E2)
E20. Label "Algemeen" (inside E2)
E21. DataObject "Eenheidadres" (inside E1)
E22. DataObject "Woonplaats" (inside E1)

Relationships:
R1. Association with isDirected=true from E4 to E18 "inspectieafspraken"
R2. Association with isDirected=true from E4 to E12 "nieuweAdressen"
R3. Association with isDirected=true from E4 to E5 "relaties"
R4. Association with isDirected=true from E18 to E17 "adres"
R5. Association with isDirected=true from E18 to E5 "relaties"
R6. Association with isDirected=true from E5 to E12 "adressen"
R7. Association with isDirected=true from E5 to E6 "rollen"
R8. Association with isDirected=true from E12 to E17 "adres"
R9. Specialization from E21 to E17
R10. Association with isDirected=true from E21 to E22 "woonplaats"
