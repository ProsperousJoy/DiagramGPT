Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 29 elements and 4 relationships.
Title: Procesbouwstenencatalogus

Elements:
E1. BusinessProcess "Bedrijfsproces Behandelen vergunningaanvraag"
E2. BusinessProcess "Inhoudelijk behandelen vergunningaanvraag" (inside E1)
E3. BusinessProcess "Besluiten vergunningaanvraag" (inside E1)
E4. BusinessProcess "Bekendmaken besluit vergunningaanvraag" (inside E1)
E5. BusinessProcess "Intake vergunningaanvraag" (inside E1)
E6. BusinessProcess "Toetsen indieningsvereisten vergunningaanvraag" (inside E1)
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

Relationships:
R1. Triggering from E5 to E6
R2. Triggering from E6 to E2
R3. Triggering from E2 to E3
R4. Triggering from E3 to E4
