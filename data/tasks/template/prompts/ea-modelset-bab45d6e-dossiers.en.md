Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 21 elements and 7 relationships.
Title: Dossiers

Elements:
E1. DataObject "BDO: Dossiers"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. DataObject "Dossier" (inside E1)
E5. DataObject "Zaak" (inside E1)
E6. Label "Financiën" (inside E2)
E7. Label "Projectontwikkeling" (inside E2)
E8. Label "Relaties" (inside E2)
E9. Label "Overeenkomsten" (inside E2)
E10. Label "Vastgoed" (inside E2)
E11. DataObject "Relatie" (inside E1)
E12. DataObject "Relatierol" (inside E1)
E13. Label "Dossier" (inside E2)
E14. Label "Onderhoud" (inside E2)
E15. Label "Woonruimteverdeling" (inside E2)
E16. Label "Energie" (inside E2)
E17. Label "Kwaliteit" (inside E2)
E18. DataObject "NatuurlijkPersoon" (inside E1)
E19. DataObject "Rechtspersoon" (inside E1)
E20. DataObject "Relatiegroep" (inside E1)
E21. Label "Algemeen" (inside E2)

Relationships:
R1. Association with isDirected=true from E4 to E5 "zaken"
R2. Association with isDirected=true from E4 to E11 "relaties"
R3. Association with isDirected=true from E11 to E12 "rollen"
R4. Specialization from E18 to E11
R5. Specialization from E19 to E11
R6. Specialization from E20 to E11
R7. Association with isDirected=true from E20 to E11 "relaties"
