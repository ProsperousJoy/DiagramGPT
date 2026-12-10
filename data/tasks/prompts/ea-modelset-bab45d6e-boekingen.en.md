Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 21 elements and 6 relationships.
Title: Boekingen

Elements:
E1. DataObject "BFG: Boekingen"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. DataObject "Betaalgegeven" (inside E1)
E5. DataObject "Boeking" (inside E1)
E6. DataObject "Debiteur" (inside E1)
E7. Label "Financiën" (inside E2)
E8. Label "Projectontwikkeling" (inside E2)
E9. Label "Relaties" (inside E2)
E10. Label "Overeenkomsten" (inside E2)
E11. Label "Vastgoed" (inside E2)
E12. DataObject "Aflettering" (inside E1)
E13. DataObject "IncassoOpdracht" (inside E1)
E14. DataObject "Boekingdetail" (inside E1)
E15. Label "Dossier" (inside E2)
E16. Label "Onderhoud" (inside E2)
E17. Label "Woonruimteverdeling" (inside E2)
E18. Label "Energie" (inside E2)
E19. DataObject "BtwTarief" (inside E1)
E20. Label "Kwaliteit" (inside E2)
E21. Label "Algemeen" (inside E2)

Relationships:
R1. Association with isDirected=true from E5 to E6 "debiteur"
R2. Association with isDirected=true from E5 to E12 "afletteringen"
R3. Association with isDirected=true from E5 to E14 "boekingdetails"
R4. Association with isDirected=true from E5 to E13 "incassoOpdracht"
R5. Association with isDirected=true from E5 to E4 "betaalgegeven"
R6. Association with isDirected=true from E14 to E19 "btwTarief"
