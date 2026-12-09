Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 26 elemen dan 27 hubungan.
Judul: Dienstverlening

Elemen:
E1. Grouping "Dienstverlening"
E2. BusinessObject "Artikel" (di dalam E1)
E3. BusinessObject "Afspraakstatus" (di dalam E1)
E4. BusinessObject "Onderwerp" (di dalam E1)
E5. BusinessObject "ProductOfDienst" (di dalam E1)
E6. BusinessObject "Aanvraagdata" (di dalam E1)
E7. BusinessObject "Balieafspraak" (di dalam E1)
E8. BusinessObject "AanvraagOfMelding" (di dalam E1)
E9. BusinessObject "Telefoononderwerp" (di dalam E1)
E10. BusinessObject "Telefoontje" (di dalam E1)
E11. BusinessObject "VestigingVanZaakbehandelendeOrganisatie"
E12. BusinessObject "Zaak"
E13. BusinessObject "Medewerker"
E14. BusinessObject "Rechtspersoon"
E15. BusinessObject "Klantcontact"
E16. BusinessObject "Document"
E17. BusinessObject "Indiener"
E18. BusinessObject "Zorgmelding"
E19. BusinessObject "AOM_AanvraagWmoJeugd"
E20. BusinessObject "AanvraagOfMelding"
E21. BusinessObject "Melding"
E22. BusinessObject "WoonoverlastAanvraagOfMelding"
E23. BusinessObject "VOMAanvraagOfMelding"
E24. BusinessObject "VTH-Melding"
E25. BusinessObject "WoonfraudeAanvraagOfMelding"
E26. BusinessObject "MORAanvraagOfMelding"

Hubungan:
R1. Association dengan isDirected=true dari E7 ke E11 "locatie"
R2. Association dengan isDirected=true dari E7 ke E13 "met"
R3. Association dengan isDirected=true dari E7 ke E5 "betreft"
R4. Association dengan isDirected=true dari E7 ke E12 "heeft betrekking op"
R5. Association dengan isDirected=true dari E7 ke E15 "mondt uit in"
R6. Association dengan isDirected=true dari E7 ke E3 "heeft"
R7. Association dengan isDirected=true dari E9 ke E10 "heeft"
R8. Association dengan isDirected=true dari E9 ke E15 "heeft"
R9. Association dengan isDirected=true dari E10 ke E15 "mondt uit in"
R10. Association dengan isDirected=true dari E8 ke E6 "heeft data"
R11. Association dengan isDirected=true dari E8 ke E17 "ingediend door"
R12. Association dengan isDirected=true dari E8 ke E14 "melder"
R13. Association dengan isDirected=true dari E8 ke E16 "heeft documenten"
R14. Association dengan isDirected=true dari E8 ke E4 "betreft"
R15. Association dengan isDirected=true dari E8 ke E12 "kan leiden tot"
R16. Association dengan isDirected=true dari E4 ke E4 "hoofdonderwerp"
R17. Association dengan isDirected=true dari E15 ke E8 "kan leiden tot"
R18. Association dengan isDirected=true dari E15 ke E5 "betreft"
R19. Specialization dari E18 ke E8
R20. Specialization dari E19 ke E8
R21. Specialization dari E20 ke E8
R22. Specialization dari E21 ke E8
R23. Specialization dari E22 ke E8
R24. Specialization dari E23 ke E8
R25. Specialization dari E24 ke E8
R26. Specialization dari E25 ke E8
R27. Specialization dari E26 ke E8
