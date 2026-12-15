Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 19 elements and 4 relationships.
Title: WoningwaarderingResultaten

Elements:
E1. DataObject "BVG: WoningwaarderingResultaten"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. DataObject "WoningwaarderingResultaat" (inside E1)
E5. Label "Financiën" (inside E2)
E6. Label "Projectontwikkeling" (inside E2)
E7. Label "Relaties" (inside E2)
E8. Label "Overeenkomsten" (inside E2)
E9. Label "Vastgoed" (inside E2)
E10. DataObject "WoningwaarderingCriteriumGroep" (inside E1)
E11. DataObject "WoningwaarderingGroep" (inside E1)
E12. Label "Dossier" (inside E2)
E13. Label "Onderhoud" (inside E2)
E14. Label "Woonruimteverdeling" (inside E2)
E15. Label "Energie" (inside E2)
E16. Label "Kwaliteit" (inside E2)
E17. Label "Algemeen" (inside E2)
E18. DataObject "WoningwaarderingCriterium" (inside E1)
E19. DataObject "Woningwaardering" (inside E1)

Relationships:
R1. Association with isDirected=true from E19 to E18 "criterium"
R2. Association with isDirected=true from E11 to E19 "woningwaarderingen"
R3. Association with isDirected=true from E11 to E10 "criteriumGroep"
R4. Association with isDirected=true from E4 to E11 "groepen"
