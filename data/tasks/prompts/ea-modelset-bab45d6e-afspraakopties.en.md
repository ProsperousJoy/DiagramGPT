Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 23 elements and 8 relationships.
Title: AfspraakOpties

Elements:
E1. DataObject "OHD: AfspraakOpties"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. DataObject "AfspraakOptie" (inside E1)
E5. DataObject "Relatie" (inside E1)
E6. DataObject "Relatierol" (inside E1)
E7. Label "Financiën" (inside E2)
E8. Label "Projectontwikkeling" (inside E2)
E9. Label "Relaties" (inside E2)
E10. Label "Overeenkomsten" (inside E2)
E11. DataObject "Adres" (inside E1)
E12. DataObject "NatuurlijkPersoon" (inside E1)
E13. Label "Vastgoed" (inside E2)
E14. Label "Dossier" (inside E2)
E15. Label "Onderhoud" (inside E2)
E16. Label "Woonruimteverdeling" (inside E2)
E17. DataObject "Eenheidadres" (inside E1)
E18. DataObject "Geometrie" (inside E1)
E19. Label "Energie" (inside E2)
E20. Label "Kwaliteit" (inside E2)
E21. Label "Algemeen" (inside E2)
E22. DataObject "Woonplaats" (inside E1)
E23. DataObject "Punt" (inside E1)

Relationships:
R1. Association with isDirected=true from E4 to E11 "adres"
R2. Association with isDirected=true from E4 to E5 "relaties"
R3. Specialization from E12 to E5
R4. Specialization from E23 to E18
R5. Association with isDirected=true from E5 to E6 "rollen"
R6. Specialization from E17 to E11
R7. Association with isDirected=true from E17 to E22 "woonplaats"
R8. Association with isDirected=true from E17 to E18 "geometrie"
