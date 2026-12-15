Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 29 elemen dan 4 hubungan.
Judul: Procesbouwstenencatalogus

Elemen:
E1. BusinessProcess "Bedrijfsproces Behandelen vergunningaanvraag"
E2. BusinessProcess "Inhoudelijk behandelen vergunningaanvraag" (di dalam E1)
E3. BusinessProcess "Besluiten vergunningaanvraag" (di dalam E1)
E4. BusinessProcess "Bekendmaken besluit vergunningaanvraag" (di dalam E1)
E5. BusinessProcess "Intake vergunningaanvraag" (di dalam E1)
E6. BusinessProcess "Toetsen indieningsvereisten vergunningaanvraag" (di dalam E1)
E7. BusinessService "Bevestiging ontvangst"
E8. BusinessService "Controle vormvereisten"
E9. BusinessService "Toekenning behandelaar"
E10. BusinessService "Verzoek advies met instemming"
E11. BusinessService "Levering beschikking'"
E12. BusinessService "Registratie aanvraag"
E13. BusinessService "Aanvraag advies"
E14. BusinessService "Opvraging stukken"
E15. BusinessService "Agendering"
E16. BusinessService "Levering afschrift beschikking"
E17. BusinessService "Opvraging aanvullende gegevens"
E18. BusinessService "Bericht 'te behandelen' & procedure"
E19. BusinessService "Koppeling aan bestaande zaak"
E20. BusinessService "Ondertekening"
E21. BusinessService "Publicatie beschikking"
E22. BusinessService "Innen"
E23. BusinessService "Bericht afgewezen & buiten behandeling"
E24. BusinessService "Buitenbehandelingstelling"
E25. BusinessService "Controle betaling"
E26. BusinessService "Publicatie buiten behandelingstelling"
E27. BusinessService "Uniforme openbare voorbereidingsprocedure"
E28. BusinessService "Publicatie aanvraag"
E29. BusinessService "Voorlopig beschikken"

Hubungan:
R1. Triggering dari E5 ke E6
R2. Triggering dari E6 ke E2
R3. Triggering dari E2 ke E3
R4. Triggering dari E3 ke E4
