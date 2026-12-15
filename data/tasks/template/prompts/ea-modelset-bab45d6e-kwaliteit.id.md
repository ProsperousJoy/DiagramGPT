Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 30 elemen dan 23 hubungan.
Judul: Kwaliteit

Elemen:
E1. Grouping "Legenda informatiedomeinen"
E2. Grouping "Informatiedomeinmodel Kwaliteit"
E3. Label "Organisatie" (di dalam E1)
E4. Label "Financiën" (di dalam E1)
E5. DataObject "Overeenkomst" (di dalam E2)
E6. DataObject "Kwaliteitsmetingsverzoek" (di dalam E2)
E7. DataObject "Kwaliteitsmetingsresultaat" (di dalam E2)
E8. Label "Projectontwikkeling" (di dalam E1)
E9. Label "Relaties" (di dalam E1)
E10. DataObject "Contactmoment" (di dalam E2)
E11. Label "Overeenkomsten" (di dalam E1)
E12. Label "Vastgoed" (di dalam E1)
E13. Label "Dossier" (di dalam E1)
E14. DataObject "Onderhoudsverzoek" (di dalam E2)
E15. DataObject "Vragenlijst" (di dalam E2)
E16. Label "Onderhoud" (di dalam E1)
E17. Label "Woonruimteverdeling" (di dalam E1)
E18. Label "Energie" (di dalam E1)
E19. DataObject "Onderzoeksopdracht" (di dalam E2)
E20. DataObject "Zaak" (di dalam E2)
E21. Label "Kwaliteit" (di dalam E1)
E22. DataObject "VragenlijstRegel" (di dalam E2)
E23. Label "Algemeen" (di dalam E1)
E24. DataObject "Eenheid" (di dalam E2)
E25. DataObject "VragenlijstAntwoord" (di dalam E2)
E26. DataObject "Relatie" (di dalam E2)
E27. DataObject "Contactgegeven" (di dalam E2)
E28. DataObject "Adres" (di dalam E2)
E29. DataObject "Relatierol" (di dalam E2)
E30. DataObject "Onderzoeksresultaat" (di dalam E2)

Hubungan:
R1. Association dengan isDirected=true dari E6 ke E19 "onderzoeksopdracht"
R2. Association dengan isDirected=true dari E6 ke E26 "teEnqueterenRelatie"
R3. Association dengan isDirected=true dari E6 ke E10 "contactmoment"
R4. Association dengan isDirected=true dari E6 ke E14 "onderhoudsverzoek"
R5. Association dengan isDirected=true dari E6 ke E5 "overeenkomst"
R6. Association dengan isDirected=true dari E6 ke E24 "eenheid"
R7. Association dengan isDirected=true dari E6 ke E20 "afgerondeZaak"
R8. Association dengan isDirected=true dari E6 ke E7 "kwaliteitsmetingResultaat"
R9. Association dengan isDirected=true dari E6 ke E26 "relaties"
R10. Association dengan isDirected=true dari E7 ke E6 "verzoek"
R11. Association dengan isDirected=true dari E7 ke E19 "onderzoeksopdracht"
R12. Association dengan isDirected=true dari E26 ke E29 "rollen"
R13. Association dengan isDirected=true dari E25 ke E22 "vraag"
R14. Association dengan isDirected=true dari E22 ke E15 "vragenlijsten"
R15. Association dengan isDirected=true dari E15 ke E22 "vragen"
R16. Association dengan isDirected=true dari E19 ke E26 "relatie"
R17. Association dengan isDirected=true dari E19 ke E27 "contactgegeven"
R18. Association dengan isDirected=true dari E19 ke E28 "adres"
R19. Association dengan isDirected=true dari E19 ke E15 "vragenlijst"
R20. Association dengan isDirected=true dari E19 ke E6 "kwaliteitsmetingVerzoek"
R21. Association dengan isDirected=true dari E19 ke E25 "antwoorden"
R22. Association dengan isDirected=true dari E19 ke E30 "resultaten"
R23. Association dengan isDirected=true dari E30 ke E25 "antwoorden"
