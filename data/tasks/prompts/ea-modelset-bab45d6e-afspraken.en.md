Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 26 elements and 11 relationships.
Title: Afspraken

Elements:
E1. DataObject "OHD: Afspraken"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. DataObject "Defect" (inside E1)
E5. DataObject "Afspraak" (inside E1)
E6. DataObject "Adres" (inside E1)
E7. Label "Financiën" (inside E2)
E8. Label "Projectontwikkeling" (inside E2)
E9. Label "Relaties" (inside E2)
E10. Label "Overeenkomsten" (inside E2)
E11. DataObject "Contactgegeven" (inside E1)
E12. DataObject "Relatie" (inside E1)
E13. DataObject "Eenheidadres" (inside E1)
E14. DataObject "Geometrie" (inside E1)
E15. Label "Vastgoed" (inside E2)
E16. Label "Dossier" (inside E2)
E17. Label "Onderhoud" (inside E2)
E18. Label "Woonruimteverdeling" (inside E2)
E19. DataObject "Telefoonnummer" (inside E1)
E20. DataObject "NatuurlijkPersoon" (inside E1)
E21. DataObject "Woonplaats" (inside E1)
E22. DataObject "Punt" (inside E1)
E23. Label "Energie" (inside E2)
E24. Label "Kwaliteit" (inside E2)
E25. Label "Algemeen" (inside E2)
E26. DataObject "Relatierol" (inside E1)

Relationships:
R1. Association with isDirected=true from E5 to E12 "relaties"
R2. Association with isDirected=true from E5 to E6 "adres"
R3. Association with isDirected=true from E5 to E4 "defecten"
R4. Association with isDirected=true from E12 to E11 "contactgegevens"
R5. Association with isDirected=true from E12 to E26 "rollen"
R6. Specialization from E22 to E14
R7. Specialization from E20 to E12
R8. Specialization from E19 to E11
R9. Specialization from E13 to E6
R10. Association with isDirected=true from E13 to E21 "woonplaats"
R11. Association with isDirected=true from E13 to E14 "geometrie"
