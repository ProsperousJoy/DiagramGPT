Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 20 elements and 5 relationships.
Title: Betalingsregelingen

Elements:
E1. DataObject "INC: Betalingsregelingen"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. DataObject "Betalingsregeling" (inside E1)
E5. DataObject "Betaalwijze" (inside E1)
E6. DataObject "Betaalgegeven" (inside E1)
E7. Label "Financiën" (inside E2)
E8. Label "Projectontwikkeling" (inside E2)
E9. Label "Relaties" (inside E2)
E10. Label "Overeenkomsten" (inside E2)
E11. Label "Vastgoed" (inside E2)
E12. DataObject "Boeking" (inside E1)
E13. DataObject "BetalingsregelingTermijn" (inside E1)
E14. DataObject "Incassomachtiging" (inside E1)
E15. Label "Dossier" (inside E2)
E16. Label "Onderhoud" (inside E2)
E17. Label "Woonruimteverdeling" (inside E2)
E18. Label "Energie" (inside E2)
E19. Label "Kwaliteit" (inside E2)
E20. Label "Algemeen" (inside E2)

Relationships:
R1. Association with isDirected=true from E4 to E13 "termijnen"
R2. Association with isDirected=true from E4 to E12 "boekingen"
R3. Association with isDirected=true from E4 to E5 "betaalwijze"
R4. Association with isDirected=true from E5 to E6 "betaalgegeven"
R5. Association with isDirected=true from E5 to E14 "incassomachtiging"
