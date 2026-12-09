Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 23 elements and 8 relationships.
Title: Overeenkomstkoppelingen

Elements:
E1. DataObject "WRV: Overeenkomstkoppelingen"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. DataObject "Overeenkomstkoppeling" (inside E1)
E5. DataObject "Account" (inside E1)
E6. Label "Financiën" (inside E2)
E7. Label "Projectontwikkeling" (inside E2)
E8. Label "Relaties" (inside E2)
E9. Label "Overeenkomsten" (inside E2)
E10. DataObject "Overeenkomst" (inside E1)
E11. DataObject "Relatie" (inside E1)
E12. DataObject "NatuurlijkPersoon" (inside E1)
E13. Label "Vastgoed" (inside E2)
E14. Label "Dossier" (inside E2)
E15. Label "Onderhoud" (inside E2)
E16. Label "Woonruimteverdeling" (inside E2)
E17. Label "Energie" (inside E2)
E18. DataObject "Inschrijving" (inside E1)
E19. DataObject "RelatieAdres" (inside E1)
E20. DataObject "Relatierol" (inside E1)
E21. Label "Kwaliteit" (inside E2)
E22. Label "Algemeen" (inside E2)
E23. DataObject "Adres" (inside E1)

Relationships:
R1. Association with isDirected=true from E10 to E11 "relaties"
R2. Association with isDirected=true from E11 to E19 "adressen"
R3. Association with isDirected=true from E11 to E20 "rollen"
R4. Specialization from E12 to E11
R5. Association with isDirected=true from E12 to E5 "Account"
R6. Association with isDirected=true from E19 to E23 "adres"
R7. Association with isDirected=true from E4 to E10 "overeenkomsten"
R8. Specialization from E18 to E10
