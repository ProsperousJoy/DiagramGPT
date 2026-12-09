Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 20 elements and 5 relationships.
Title: Aanbiedingen

Elements:
E1. DataObject "WRV: Aanbiedingen"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. Label "Financiën" (inside E2)
E5. DataObject "Aanbieding" (inside E1)
E6. Label "Projectontwikkeling" (inside E2)
E7. Label "Relaties" (inside E2)
E8. Label "Overeenkomsten" (inside E2)
E9. Label "Vastgoed" (inside E2)
E10. DataObject "Contactmoment" (inside E1)
E11. Label "Dossier" (inside E2)
E12. Label "Onderhoud" (inside E2)
E13. Label "Woonruimteverdeling" (inside E2)
E14. Label "Energie" (inside E2)
E15. Label "Kwaliteit" (inside E2)
E16. DataObject "Contactgegeven" (inside E1)
E17. DataObject "Relatie" (inside E1)
E18. DataObject "Relatierol" (inside E1)
E19. Label "Algemeen" (inside E2)
E20. DataObject "NatuurlijkPersoon" (inside E1)

Relationships:
R1. Association with isDirected=true from E5 to E10 "contactmomenten"
R2. Association with isDirected=true from E17 to E18 "rollen"
R3. Association with isDirected=true from E17 to E16 "contactgegevens"
R4. Association with isDirected=true from E10 to E17 "relaties"
R5. Specialization from E20 to E17
