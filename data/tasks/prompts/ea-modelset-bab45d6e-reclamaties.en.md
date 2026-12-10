Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 22 elements and 8 relationships.
Title: Reclamaties

Elements:
E1. DataObject "WRV: Reclamaties"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. DataObject "Puntengebeurtenis" (inside E1)
E5. DataObject "Reclamatie" (inside E1)
E6. DataObject "Relatierol" (inside E1)
E7. Label "Financiën" (inside E2)
E8. Label "Projectontwikkeling" (inside E2)
E9. Label "Relaties" (inside E2)
E10. Label "Overeenkomsten" (inside E2)
E11. DataObject "Contactmoment" (inside E1)
E12. DataObject "Relatie" (inside E1)
E13. DataObject "Contactgegeven" (inside E1)
E14. Label "Vastgoed" (inside E2)
E15. Label "Dossier" (inside E2)
E16. Label "Onderhoud" (inside E2)
E17. Label "Woonruimteverdeling" (inside E2)
E18. DataObject "NatuurlijkPersoon" (inside E1)
E19. DataObject "Telefoonnummer" (inside E1)
E20. Label "Energie" (inside E2)
E21. Label "Kwaliteit" (inside E2)
E22. Label "Algemeen" (inside E2)

Relationships:
R1. Association with isDirected=true from E5 to E4 "gebeurtenis"
R2. Association with isDirected=true from E5 to E12 "relatie"
R3. Association with isDirected=true from E5 to E11 "contactmomenten"
R4. Association with isDirected=true from E12 to E13 "contactgegevens"
R5. Association with isDirected=true from E12 to E6 "rollen"
R6. Specialization from E19 to E13
R7. Association with isDirected=true from E11 to E12 "relaties"
R8. Specialization from E18 to E12
