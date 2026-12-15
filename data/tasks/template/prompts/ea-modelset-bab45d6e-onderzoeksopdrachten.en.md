Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 22 elements and 7 relationships.
Title: Onderzoeksopdrachten

Elements:
E1. DataObject "KMT: Onderzoeksopdrachten"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. DataObject "Onderzoeksopdracht" (inside E1)
E5. Label "Financiën" (inside E2)
E6. Label "Projectontwikkeling" (inside E2)
E7. Label "Relaties" (inside E2)
E8. DataObject "Adres" (inside E1)
E9. Label "Overeenkomsten" (inside E2)
E10. Label "Vastgoed" (inside E2)
E11. Label "Dossier" (inside E2)
E12. DataObject "Relatie" (inside E1)
E13. DataObject "Contactgegeven" (inside E1)
E14. DataObject "Postadres" (inside E1)
E15. DataObject "Vragenlijst" (inside E1)
E16. Label "Onderhoud" (inside E2)
E17. Label "Woonruimteverdeling" (inside E2)
E18. Label "Energie" (inside E2)
E19. Label "Kwaliteit" (inside E2)
E20. DataObject "Woonplaats" (inside E1)
E21. DataObject "VragenlijstRegel" (inside E1)
E22. Label "Algemeen" (inside E2)

Relationships:
R1. Association with isDirected=true from E4 to E12 "relatie"
R2. Association with isDirected=true from E4 to E13 "contactgegeven"
R3. Association with isDirected=true from E4 to E15 "vragenlijst"
R4. Association with isDirected=true from E4 to E8 "postadres"
R5. Association with isDirected=true from E15 to E21 "vragen"
R6. Association with isDirected=true from E14 to E20 "woonplaats"
R7. Specialization from E14 to E8
