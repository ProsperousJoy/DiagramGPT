Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 20 elements and 5 relationships.
Title: Puntenberekeningen

Elements:
E1. DataObject "WRV: Puntenberekeningen"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. DataObject "Puntenberekening" (inside E1)
E5. DataObject "Overeenkomst" (inside E1)
E6. Label "Financiën" (inside E2)
E7. Label "Projectontwikkeling" (inside E2)
E8. Label "Relaties" (inside E2)
E9. Label "Overeenkomsten" (inside E2)
E10. DataObject "Puntenmutatie" (inside E1)
E11. DataObject "Inschrijving" (inside E1)
E12. Label "Vastgoed" (inside E2)
E13. Label "Dossier" (inside E2)
E14. Label "Onderhoud" (inside E2)
E15. Label "Woonruimteverdeling" (inside E2)
E16. DataObject "Puntengebeurtenis" (inside E1)
E17. DataObject "Adres" (inside E1)
E18. Label "Energie" (inside E2)
E19. Label "Kwaliteit" (inside E2)
E20. Label "Algemeen" (inside E2)

Relationships:
R1. Association with isDirected=true from E4 to E5 "Inschrijving"
R2. Association with isDirected=true from E4 to E10 "puntenmutaties"
R3. Association with isDirected=true from E10 to E16 "gebeurtenissen"
R4. Association with isDirected=true from E16 to E17 "adres"
R5. Specialization from E11 to E5
