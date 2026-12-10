Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 26 elements and 11 relationships.
Title: Overeenkomsten

Elements:
E1. DataObject "BOG: Overeenkomsten"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. Label "Financiën" (inside E2)
E5. DataObject "Prijscomponent" (inside E1)
E6. DataObject "Overeenkomst" (inside E1)
E7. DataObject "Betaalwijze" (inside E1)
E8. DataObject "Betaalgegeven" (inside E1)
E9. Label "Projectontwikkeling" (inside E2)
E10. Label "Relaties" (inside E2)
E11. Label "Overeenkomsten" (inside E2)
E12. DataObject "Incassomachtiging" (inside E1)
E13. Label "Vastgoed" (inside E2)
E14. Label "Dossier" (inside E2)
E15. Label "Onderhoud" (inside E2)
E16. Label "Woonruimteverdeling" (inside E2)
E17. Label "Energie" (inside E2)
E18. DataObject "Relatie" (inside E1)
E19. Label "Kwaliteit" (inside E2)
E20. Label "Algemeen" (inside E2)
E21. DataObject "Huurovereenkomst" (inside E1)
E22. DataObject "Serviceovereenkomst" (inside E1)
E23. DataObject "Onderhoudsovereenkomst" (inside E1)
E24. DataObject "Koopovereenkomst" (inside E1)
E25. DataObject "Inschrijving" (inside E1)
E26. DataObject "Relatierol" (inside E1)

Relationships:
R1. Specialization from E21 to E6
R2. Association with isDirected=true from E6 to E5 "prijscomponenten"
R3. Association with isDirected=true from E6 to E18 "relaties"
R4. Association with isDirected=true from E6 to E7 "betaalwijzen"
R5. Specialization from E22 to E6
R6. Specialization from E23 to E6
R7. Specialization from E24 to E6
R8. Association with isDirected=true from E18 to E26 "rollen"
R9. Association with isDirected=true from E7 to E8 "betaalgegeven"
R10. Association with isDirected=true from E7 to E12 "incassomachtiging"
R11. Specialization from E25 to E6
