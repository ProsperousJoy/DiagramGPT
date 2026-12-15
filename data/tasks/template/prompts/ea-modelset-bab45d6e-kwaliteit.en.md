Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 30 elements and 23 relationships.
Title: Kwaliteit

Elements:
E1. Grouping "Legenda informatiedomeinen"
E2. Grouping "Informatiedomeinmodel Kwaliteit"
E3. Label "Organisatie" (inside E1)
E4. Label "Financiën" (inside E1)
E5. DataObject "Overeenkomst" (inside E2)
E6. DataObject "Kwaliteitsmetingsverzoek" (inside E2)
E7. DataObject "Kwaliteitsmetingsresultaat" (inside E2)
E8. Label "Projectontwikkeling" (inside E1)
E9. Label "Relaties" (inside E1)
E10. DataObject "Contactmoment" (inside E2)
E11. Label "Overeenkomsten" (inside E1)
E12. Label "Vastgoed" (inside E1)
E13. Label "Dossier" (inside E1)
E14. DataObject "Onderhoudsverzoek" (inside E2)
E15. DataObject "Vragenlijst" (inside E2)
E16. Label "Onderhoud" (inside E1)
E17. Label "Woonruimteverdeling" (inside E1)
E18. Label "Energie" (inside E1)
E19. DataObject "Onderzoeksopdracht" (inside E2)
E20. DataObject "Zaak" (inside E2)
E21. Label "Kwaliteit" (inside E1)
E22. DataObject "VragenlijstRegel" (inside E2)
E23. Label "Algemeen" (inside E1)
E24. DataObject "Eenheid" (inside E2)
E25. DataObject "VragenlijstAntwoord" (inside E2)
E26. DataObject "Relatie" (inside E2)
E27. DataObject "Contactgegeven" (inside E2)
E28. DataObject "Adres" (inside E2)
E29. DataObject "Relatierol" (inside E2)
E30. DataObject "Onderzoeksresultaat" (inside E2)

Relationships:
R1. Association with isDirected=true from E6 to E19 "onderzoeksopdracht"
R2. Association with isDirected=true from E6 to E26 "teEnqueterenRelatie"
R3. Association with isDirected=true from E6 to E10 "contactmoment"
R4. Association with isDirected=true from E6 to E14 "onderhoudsverzoek"
R5. Association with isDirected=true from E6 to E5 "overeenkomst"
R6. Association with isDirected=true from E6 to E24 "eenheid"
R7. Association with isDirected=true from E6 to E20 "afgerondeZaak"
R8. Association with isDirected=true from E6 to E7 "kwaliteitsmetingResultaat"
R9. Association with isDirected=true from E6 to E26 "relaties"
R10. Association with isDirected=true from E7 to E6 "verzoek"
R11. Association with isDirected=true from E7 to E19 "onderzoeksopdracht"
R12. Association with isDirected=true from E26 to E29 "rollen"
R13. Association with isDirected=true from E25 to E22 "vraag"
R14. Association with isDirected=true from E22 to E15 "vragenlijsten"
R15. Association with isDirected=true from E15 to E22 "vragen"
R16. Association with isDirected=true from E19 to E26 "relatie"
R17. Association with isDirected=true from E19 to E27 "contactgegeven"
R18. Association with isDirected=true from E19 to E28 "adres"
R19. Association with isDirected=true from E19 to E15 "vragenlijst"
R20. Association with isDirected=true from E19 to E6 "kwaliteitsmetingVerzoek"
R21. Association with isDirected=true from E19 to E25 "antwoorden"
R22. Association with isDirected=true from E19 to E30 "resultaten"
R23. Association with isDirected=true from E30 to E25 "antwoorden"
