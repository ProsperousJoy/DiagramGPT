Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 19 elements and 4 relationships.
Title: Sancties

Elements:
E1. DataObject "WRV: Sancties"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. Label "Financiën" (inside E2)
E5. DataObject "Sanctie" (inside E1)
E6. DataObject "Overeenkomst" (inside E1)
E7. Label "Projectontwikkeling" (inside E2)
E8. Label "Relaties" (inside E2)
E9. Label "Overeenkomsten" (inside E2)
E10. Label "Vastgoed" (inside E2)
E11. DataObject "Puntengebeurtenis" (inside E1)
E12. DataObject "Inschrijving" (inside E1)
E13. Label "Dossier" (inside E2)
E14. Label "Onderhoud" (inside E2)
E15. Label "Woonruimteverdeling" (inside E2)
E16. Label "Energie" (inside E2)
E17. DataObject "Adres" (inside E1)
E18. Label "Kwaliteit" (inside E2)
E19. Label "Algemeen" (inside E2)

Relationships:
R1. Association with isDirected=true from E5 to E11 "gebeurtenissen"
R2. Association with isDirected=true from E5 to E6 "inschrijving"
R3. Association with isDirected=true from E11 to E17 "adres"
R4. Specialization from E12 to E6
