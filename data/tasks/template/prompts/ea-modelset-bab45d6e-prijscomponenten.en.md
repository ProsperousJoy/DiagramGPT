Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 17 elements and 2 relationships.
Title: Prijscomponenten

Elements:
E1. DataObject "BOG: Prijscomponenten"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. Label "Financiën" (inside E2)
E5. DataObject "Prijscomponent" (inside E1)
E6. Label "Projectontwikkeling" (inside E2)
E7. Label "Relaties" (inside E2)
E8. Label "Overeenkomsten" (inside E2)
E9. Label "Vastgoed" (inside E2)
E10. Label "Dossier" (inside E2)
E11. DataObject "Eenheid" (inside E1)
E12. DataObject "Overeenkomst" (inside E1)
E13. Label "Onderhoud" (inside E2)
E14. Label "Woonruimteverdeling" (inside E2)
E15. Label "Energie" (inside E2)
E16. Label "Kwaliteit" (inside E2)
E17. Label "Algemeen" (inside E2)

Relationships:
R1. Association with isDirected=true from E5 to E11 "eenheid"
R2. Association with isDirected=true from E5 to E12 "overeenkomst"
