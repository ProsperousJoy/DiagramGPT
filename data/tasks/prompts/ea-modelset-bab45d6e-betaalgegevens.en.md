Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 18 elements and 3 relationships.
Title: Betaalgegevens

Elements:
E1. DataObject "BRG: Betaalgegevens"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. DataObject "Betaalgegeven" (inside E1)
E5. DataObject "Woonplaats" (inside E1)
E6. Label "Financiën" (inside E2)
E7. Label "Projectontwikkeling" (inside E2)
E8. Label "Relaties" (inside E2)
E9. Label "Overeenkomsten" (inside E2)
E10. DataObject "Relatie" (inside E1)
E11. Label "Vastgoed" (inside E2)
E12. Label "Dossier" (inside E2)
E13. Label "Onderhoud" (inside E2)
E14. Label "Woonruimteverdeling" (inside E2)
E15. DataObject "Relatierol" (inside E1)
E16. Label "Energie" (inside E2)
E17. Label "Kwaliteit" (inside E2)
E18. Label "Algemeen" (inside E2)

Relationships:
R1. Association with isDirected=true from E10 to E15 "rollen"
R2. Association with isDirected=true from E4 to E10 "relatie"
R3. Association with isDirected=true from E4 to E5 "rekeningPlaats"
