Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 21 elements and 8 relationships.
Title: BouwkundigElementen

Elements:
E1. DataObject "OHD: BouwkundigElementen"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. DataObject "Bouwdeel" (inside E1)
E5. DataObject "BouwkundigElement" (inside E1)
E6. DataObject "Garantie" (inside E1)
E7. Label "Financiën" (inside E2)
E8. Label "Projectontwikkeling" (inside E2)
E9. Label "Relaties" (inside E2)
E10. Label "Overeenkomsten" (inside E2)
E11. Label "Vastgoed" (inside E2)
E12. Label "Dossier" (inside E2)
E13. DataObject "Relatie" (inside E1)
E14. DataObject "Relatierol" (inside E1)
E15. Label "Onderhoud" (inside E2)
E16. Label "Woonruimteverdeling" (inside E2)
E17. Label "Energie" (inside E2)
E18. Label "Kwaliteit" (inside E2)
E19. DataObject "Rechtspersoon" (inside E1)
E20. DataObject "Onderhoudsleverancier" (inside E1)
E21. Label "Algemeen" (inside E2)

Relationships:
R1. Association with isDirected=true from E5 to E6 "garanties"
R2. Association with isDirected=true from E5 to E13 "relaties"
R3. Association with isDirected=true from E5 to E4 "bouwdeel"
R4. Association with isDirected=true from E6 to E13 "relatie"
R5. Specialization from E19 to E13
R6. Association with isDirected=true from E19 to E13 "relaties"
R7. Association with isDirected=true from E13 to E14 "rollen"
R8. Specialization from E20 to E19
