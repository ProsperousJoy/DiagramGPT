Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 20 elements and 5 relationships.
Title: Clusters

Elements:
E1. DataObject "VHE: Clusters"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. Label "Financiën" (inside E2)
E5. DataObject "Relatie" (inside E1)
E6. DataObject "Cluster" (inside E1)
E7. DataObject "Geometrie" (inside E1)
E8. Label "Projectontwikkeling" (inside E2)
E9. Label "Relaties" (inside E2)
E10. Label "Overeenkomsten" (inside E2)
E11. Label "Vastgoed" (inside E2)
E12. Label "Dossier" (inside E2)
E13. DataObject "Relatierol" (inside E1)
E14. DataObject "Eenheid" (inside E1)
E15. DataObject "Punt" (inside E1)
E16. Label "Onderhoud" (inside E2)
E17. Label "Woonruimteverdeling" (inside E2)
E18. Label "Energie" (inside E2)
E19. Label "Kwaliteit" (inside E2)
E20. Label "Algemeen" (inside E2)

Relationships:
R1. Association with isDirected=true from E6 to E7 "geometrie"
R2. Association with isDirected=true from E6 to E14 "eenheden"
R3. Association with isDirected=true from E6 to E5 "relaties"
R4. Specialization from E15 to E7
R5. Association with isDirected=true from E5 to E13 "rollen"
