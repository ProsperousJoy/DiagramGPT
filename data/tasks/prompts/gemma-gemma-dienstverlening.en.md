Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 26 elements and 27 relationships.
Title: Dienstverlening

Elements:
E1. Grouping "Dienstverlening"
E2. BusinessObject "Artikel" (inside E1)
E3. BusinessObject "Afspraakstatus" (inside E1)
E4. BusinessObject "Onderwerp" (inside E1)
E5. BusinessObject "ProductOfDienst" (inside E1)
E6. BusinessObject "Aanvraagdata" (inside E1)
E7. BusinessObject "Balieafspraak" (inside E1)
E8. BusinessObject "AanvraagOfMelding" (inside E1)
E9. BusinessObject "Telefoononderwerp" (inside E1)
E10. BusinessObject "Telefoontje" (inside E1)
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

Relationships:
R1. Association with isDirected=true from E7 to E11 "locatie"
R2. Association with isDirected=true from E7 to E13 "met"
R3. Association with isDirected=true from E7 to E5 "betreft"
R4. Association with isDirected=true from E7 to E12 "heeft betrekking op"
R5. Association with isDirected=true from E7 to E15 "mondt uit in"
R6. Association with isDirected=true from E7 to E3 "heeft"
R7. Association with isDirected=true from E9 to E10 "heeft"
R8. Association with isDirected=true from E9 to E15 "heeft"
R9. Association with isDirected=true from E10 to E15 "mondt uit in"
R10. Association with isDirected=true from E8 to E6 "heeft data"
R11. Association with isDirected=true from E8 to E17 "ingediend door"
R12. Association with isDirected=true from E8 to E14 "melder"
R13. Association with isDirected=true from E8 to E16 "heeft documenten"
R14. Association with isDirected=true from E8 to E4 "betreft"
R15. Association with isDirected=true from E8 to E12 "kan leiden tot"
R16. Association with isDirected=true from E4 to E4 "hoofdonderwerp"
R17. Association with isDirected=true from E15 to E8 "kan leiden tot"
R18. Association with isDirected=true from E15 to E5 "betreft"
R19. Specialization from E18 to E8
R20. Specialization from E19 to E8
R21. Specialization from E20 to E8
R22. Specialization from E21 to E8
R23. Specialization from E22 to E8
R24. Specialization from E23 to E8
R25. Specialization from E24 to E8
R26. Specialization from E25 to E8
R27. Specialization from E26 to E8
