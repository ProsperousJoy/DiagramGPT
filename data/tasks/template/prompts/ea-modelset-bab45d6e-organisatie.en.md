Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 27 elements and 28 relationships.
Title: Organisatie

Elements:
E1. Grouping "Informatiedomeinmodel Organisatie"
E2. Grouping "Legenda informatiedomeinen"
E3. DataObject "Relatierol" (inside E1)
E4. Label "Organisatie" (inside E2)
E5. Label "Financiën" (inside E2)
E6. Label "Projectontwikkeling" (inside E2)
E7. Label "Relaties" (inside E2)
E8. DataObject "Dossier" (inside E1)
E9. Label "Overeenkomsten" (inside E2)
E10. DataObject "Relatie" (inside E1)
E11. Label "Vastgoed" (inside E2)
E12. Label "Dossier" (inside E2)
E13. Label "Onderhoud" (inside E2)
E14. Label "Woonruimteverdeling" (inside E2)
E15. Label "Energie" (inside E2)
E16. Label "Kwaliteit" (inside E2)
E17. DataObject "Account" (inside E1)
E18. DataObject "NatuurlijkPersoon" (inside E1)
E19. DataObject "Overeenkomst" (inside E1)
E20. DataObject "Rechtspersoon" (inside E1)
E21. Label "Algemeen" (inside E2)
E22. DataObject "Arbeidsovereenkomst" (inside E1)
E23. DataObject "Medewerker" (inside E1)
E24. DataObject "Medewerkerrol" (inside E1)
E25. DataObject "PersoneleFunctie" (inside E1)
E26. DataObject "Organisatie" (inside E1)
E27. DataObject "OrganisatorischeEenheid" (inside E1)

Relationships:
R1. Association with isDirected=true from E3 to E10 "relatie"
R2. Association with isDirected=true from E3 to E10 "rolRelatie"
R3. Association with isDirected=true from E10 to E3 "rollen"
R4. Association with isDirected=true from E10 to E8 "dossier"
R5. Association with isDirected=true from E10 to E19 "overeenkomsten"
R6. Association with isDirected=true from E17 to E10 "relatie"
R7. Association with isDirected=true from E18 to E17 "Account"
R8. Specialization from E18 to E10
R9. Association with isDirected=true from E18 to E23 "medewerker"
R10. Association with isDirected=true from E20 to E10 "relaties"
R11. Specialization from E20 to E10
R12. Association with isDirected=true from E20 to E26 "organisatie"
R13. Association with isDirected=true from E25 to E26 "organisatie"
R14. Association with isDirected=true from E25 to E23 "medewerkers"
R15. Association with isDirected=true from E26 to E10 "relatie"
R16. Association with isDirected=true from E26 to E27 "organisatorischeEenheden"
R17. Association with isDirected=true from E27 to E26 "organisatie"
R18. Association with isDirected=true from E27 to E27 "bovenliggendeOrganisatorischeEenheid"
R19. Association with isDirected=true from E27 to E23 "medewerkers"
R20. Association with isDirected=true from E23 to E24 "rollen"
R21. Association with isDirected=true from E23 to E27 "organisatorischeEenheden"
R22. Association with isDirected=true from E23 to E25 "functies"
R23. Association with isDirected=true from E23 to E10 "relatie"
R24. Association with isDirected=true from E24 to E23 "medewerker"
R25. Specialization from E22 to E19
R26. Association with isDirected=true from E22 to E25 "functie"
R27. Association with isDirected=true from E22 to E27 "organisatorischeEenheid"
R28. Association with isDirected=true from E22 to E23 "medewerker"
