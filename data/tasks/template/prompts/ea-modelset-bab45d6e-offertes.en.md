Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 20 elements and 8 relationships.
Title: Offertes

Elements:
E1. DataObject "OHD: Offertes"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. DataObject "Relatie" (inside E1)
E5. DataObject "Offerte" (inside E1)
E6. Label "Financiën" (inside E2)
E7. Label "Projectontwikkeling" (inside E2)
E8. DataObject "Prijsaanpassing" (inside E1)
E9. Label "Relaties" (inside E2)
E10. Label "Overeenkomsten" (inside E2)
E11. DataObject "Relatierol" (inside E1)
E12. DataObject "Offerteregel" (inside E1)
E13. Label "Vastgoed" (inside E2)
E14. Label "Dossier" (inside E2)
E15. Label "Onderhoud" (inside E2)
E16. Label "Woonruimteverdeling" (inside E2)
E17. DataObject "BtwTarief" (inside E1)
E18. Label "Energie" (inside E2)
E19. Label "Kwaliteit" (inside E2)
E20. Label "Algemeen" (inside E2)

Relationships:
R1. Association with isDirected=true from E5 to E12 "regels"
R2. Association with isDirected=true from E5 to E4 "relaties"
R3. Association with isDirected=true from E5 to E8 "korting"
R4. Association with isDirected=true from E5 to E8 "toeslag"
R5. Association with isDirected=true from E4 to E11 "rollen"
R6. Association with isDirected=true from E12 to E8 "toeslag"
R7. Association with isDirected=true from E12 to E8 "korting"
R8. Association with isDirected=true from E12 to E17 "btwTarief"
