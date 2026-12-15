Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 21 elements and 9 relationships.
Title: Inkoopfacturen

Elements:
E1. DataObject "OHD: Inkoopfacturen"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. DataObject "Betaalgegeven" (inside E1)
E5. DataObject "Inkoopfactuur" (inside E1)
E6. Label "Financiën" (inside E2)
E7. Label "Projectontwikkeling" (inside E2)
E8. Label "Relaties" (inside E2)
E9. DataObject "Factuur" (inside E1)
E10. DataObject "Prijsaanpassing" (inside E1)
E11. Label "Overeenkomsten" (inside E2)
E12. Label "Vastgoed" (inside E2)
E13. Label "Dossier" (inside E2)
E14. DataObject "Woonplaats" (inside E1)
E15. Label "Onderhoud" (inside E2)
E16. DataObject "Factuurregel" (inside E1)
E17. Label "Woonruimteverdeling" (inside E2)
E18. Label "Energie" (inside E2)
E19. Label "Kwaliteit" (inside E2)
E20. Label "Algemeen" (inside E2)
E21. DataObject "BtwTarief" (inside E1)

Relationships:
R1. Association with isDirected=true from E4 to E14 "rekeningPlaats"
R2. Association with isDirected=true from E5 to E4 "betaalgegevens"
R3. Specialization from E5 to E9
R4. Association with isDirected=true from E9 to E10 "toeslag"
R5. Association with isDirected=true from E9 to E10 "korting"
R6. Association with isDirected=true from E9 to E16 "regels"
R7. Association with isDirected=true from E16 to E21 "BtwTarief"
R8. Association with isDirected=true from E16 to E10 "korting"
R9. Association with isDirected=true from E16 to E10 "toeslag"
