Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 20 elements and 5 relationships.
Title: Inspectierapporten

Elements:
E1. DataObject "OHD: Inspectierapporten"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. Label "Financiën" (inside E2)
E5. DataObject "Inspectierapport" (inside E1)
E6. DataObject "Relatie" (inside E1)
E7. Label "Projectontwikkeling" (inside E2)
E8. Label "Relaties" (inside E2)
E9. Label "Overeenkomsten" (inside E2)
E10. DataObject "Relatierol" (inside E1)
E11. Label "Vastgoed" (inside E2)
E12. Label "Dossier" (inside E2)
E13. DataObject "Defect" (inside E1)
E14. DataObject "Onderhoudstaak" (inside E1)
E15. Label "Onderhoud" (inside E2)
E16. Label "Woonruimteverdeling" (inside E2)
E17. Label "Energie" (inside E2)
E18. Label "Kwaliteit" (inside E2)
E19. Label "Algemeen" (inside E2)
E20. DataObject "BouwkundigElement" (inside E1)

Relationships:
R1. Association with isDirected=true from E5 to E13 "geconstateerdeDefecten"
R2. Association with isDirected=true from E5 to E6 "relaties"
R3. Association with isDirected=true from E5 to E14 "voorgesteldeOnderhoudstaken"
R4. Association with isDirected=true from E6 to E10 "rollen"
R5. Association with isDirected=true from E13 to E20 "bouwkundigElement"
