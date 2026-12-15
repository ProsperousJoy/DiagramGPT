Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 17 elements and 2 relationships.
Title: Contactmomenten

Elements:
E1. DataObject "BRG: Contactmomenten"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. DataObject "Contactmoment" (inside E1)
E5. Label "Financiën" (inside E2)
E6. Label "Projectontwikkeling" (inside E2)
E7. Label "Relaties" (inside E2)
E8. Label "Overeenkomsten" (inside E2)
E9. DataObject "Relatie" (inside E1)
E10. Label "Vastgoed" (inside E2)
E11. Label "Dossier" (inside E2)
E12. Label "Onderhoud" (inside E2)
E13. Label "Woonruimteverdeling" (inside E2)
E14. DataObject "Relatierol" (inside E1)
E15. Label "Energie" (inside E2)
E16. Label "Kwaliteit" (inside E2)
E17. Label "Algemeen" (inside E2)

Relationships:
R1. Association with isDirected=true from E4 to E9 "relaties"
R2. Association with isDirected=true from E9 to E14 "rollen"
