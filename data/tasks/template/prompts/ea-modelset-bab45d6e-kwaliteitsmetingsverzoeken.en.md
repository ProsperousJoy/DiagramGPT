Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 32 elements and 18 relationships.
Title: Kwaliteitsmetingsverzoeken

Elements:
E1. DataObject "KMT: Kwaliteitsmetingsverzoeken"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. DataObject "Kwaliteitsmetingsverzoek" (inside E1)
E5. DataObject "Relatierol" (inside E1)
E6. Label "Financiën" (inside E2)
E7. Label "Projectontwikkeling" (inside E2)
E8. Label "Relaties" (inside E2)
E9. DataObject "Relatie" (inside E1)
E10. DataObject "Contactgegeven" (inside E1)
E11. Label "Overeenkomsten" (inside E2)
E12. Label "Vastgoed" (inside E2)
E13. DataObject "Contactmoment" (inside E1)
E14. DataObject "Zaak" (inside E1)
E15. DataObject "Eenheid" (inside E1)
E16. DataObject "Onderhoudsverzoek" (inside E1)
E17. Label "Dossier" (inside E2)
E18. Label "Onderhoud" (inside E2)
E19. Label "Woonruimteverdeling" (inside E2)
E20. Label "Energie" (inside E2)
E21. DataObject "Overeenkomst" (inside E1)
E22. DataObject "Zaaktype" (inside E1)
E23. DataObject "Adres" (inside E1)
E24. DataObject "NatuurlijkPersoon" (inside E1)
E25. DataObject "Rechtspersoon" (inside E1)
E26. Label "Kwaliteit" (inside E2)
E27. Label "Algemeen" (inside E2)
E28. DataObject "Eenheidadres" (inside E1)
E29. DataObject "Huurovereenkomst" (inside E1)
E30. DataObject "Woonplaats" (inside E1)
E31. DataObject "Gemeente" (inside E1)
E32. DataObject "Wijk" (inside E1)

Relationships:
R1. Association with isDirected=true from E4 to E15 "eenheid"
R2. Association with isDirected=true from E4 to E21 "overeenkomst"
R3. Association with isDirected=true from E4 to E13 "contactmoment"
R4. Association with isDirected=true from E4 to E16 "onderhoudsverzoek"
R5. Association with isDirected=true from E4 to E14 "afgerondeZaak"
R6. Association with isDirected=true from E4 to E9 "teEnqueterenRelatie"
R7. Association with isDirected=true from E4 to E9 "relaties"
R8. Association with isDirected=true from E9 to E10 "contactgegevens"
R9. Association with isDirected=true from E9 to E5 "rollen"
R10. Association with isDirected=true from E14 to E22 "zaaktype"
R11. Association with isDirected=true from E15 to E23 "adres"
R12. Specialization from E29 to E21
R13. Specialization from E24 to E9
R14. Specialization from E25 to E9
R15. Association with isDirected=true from E28 to E31 "gemeente"
R16. Association with isDirected=true from E28 to E30 "woonplaats"
R17. Association with isDirected=true from E28 to E32 "wijk"
R18. Specialization from E28 to E23
