Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 25 elements and 12 relationships.
Title: Zaken

Elements:
E1. DataObject "BDO: Zaken"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. Label "Financiën" (inside E2)
E5. DataObject "Zaakrol" (inside E1)
E6. DataObject "Zaak" (inside E1)
E7. DataObject "Dossier" (inside E1)
E8. Label "Projectontwikkeling" (inside E2)
E9. Label "Relaties" (inside E2)
E10. Label "Overeenkomsten" (inside E2)
E11. DataObject "Zaaktype" (inside E1)
E12. Label "Vastgoed" (inside E2)
E13. Label "Dossier" (inside E2)
E14. Label "Onderhoud" (inside E2)
E15. DataObject "Relatierol" (inside E1)
E16. DataObject "Relatie" (inside E1)
E17. DataObject "Zaakstatus" (inside E1)
E18. Label "Woonruimteverdeling" (inside E2)
E19. Label "Energie" (inside E2)
E20. Label "Kwaliteit" (inside E2)
E21. DataObject "Zaakobject" (inside E1)
E22. Label "Algemeen" (inside E2)
E23. DataObject "Rechtspersoon" (inside E1)
E24. DataObject "NatuurlijkPersoon" (inside E1)
E25. DataObject "Relatiegroep" (inside E1)

Relationships:
R1. Association with isDirected=true from E6 to E17 "zaakstatussen"
R2. Association with isDirected=true from E6 to E11 "zaaktype"
R3. Association with isDirected=true from E6 to E5 "rollen"
R4. Association with isDirected=true from E6 to E16 "relaties"
R5. Association with isDirected=true from E6 to E21 "objecten"
R6. Association with isDirected=true from E6 to E7 "dossier"
R7. Association with isDirected=true from E5 to E16 "relatie"
R8. Association with isDirected=true from E16 to E15 "rollen"
R9. Specialization from E23 to E16
R10. Specialization from E24 to E16
R11. Specialization from E25 to E16
R12. Association with isDirected=true from E25 to E16 "relaties"
