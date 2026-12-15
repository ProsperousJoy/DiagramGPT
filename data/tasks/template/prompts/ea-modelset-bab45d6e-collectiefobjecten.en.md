Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 20 elements and 5 relationships.
Title: CollectiefObjecten

Elements:
E1. DataObject "OHD: CollectiefObjecten"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. Label "Financiën" (inside E2)
E5. DataObject "Adres" (inside E1)
E6. DataObject "CollectiefObject" (inside E1)
E7. Label "Projectontwikkeling" (inside E2)
E8. Label "Relaties" (inside E2)
E9. Label "Overeenkomsten" (inside E2)
E10. Label "Vastgoed" (inside E2)
E11. DataObject "Eenheidadres" (inside E1)
E12. DataObject "Cluster" (inside E1)
E13. DataObject "Eenheid" (inside E1)
E14. Label "Dossier" (inside E2)
E15. Label "Onderhoud" (inside E2)
E16. Label "Woonruimteverdeling" (inside E2)
E17. Label "Energie" (inside E2)
E18. DataObject "Woonplaats" (inside E1)
E19. Label "Kwaliteit" (inside E2)
E20. Label "Algemeen" (inside E2)

Relationships:
R1. Association with isDirected=true from E6 to E12 "clusters"
R2. Association with isDirected=true from E6 to E13 "eenheden"
R3. Association with isDirected=true from E6 to E5 "adres"
R4. Specialization from E11 to E5
R5. Association with isDirected=true from E11 to E18 "woonplaats"
