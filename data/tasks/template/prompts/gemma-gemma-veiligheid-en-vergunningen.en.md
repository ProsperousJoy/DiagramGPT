Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 26 elements and 20 relationships.
Title: Veiligheid en Vergunningen

Elements:
E1. BusinessObject "Rechtspersoon"
E2. BusinessObject "AanvraagOfMelding"
E3. Grouping "Veiligheid en Vergunningen"
E4. BusinessObject "Kosten" (inside E3)
E5. BusinessObject "Vordering" (inside E3)
E6. BusinessObject "Leges_Grondslag" (inside E3)
E7. BusinessObject "VTHzaak" (inside E3)
E8. BusinessObject "Indiener" (inside E3)
E9. BusinessObject "Inspectie" (inside E3)
E10. BusinessObject "WoonoverlastAanvraagOfMelding" (inside E3)
E11. BusinessObject "Ligplaatsontheffing" (inside E3)
E12. BusinessObject "Heffingsverordening" (inside E3)
E13. BusinessObject "VOMAanvraagOfMelding" (inside E3)
E14. BusinessObject "Heffinggrondslag" (inside E3)
E15. BusinessObject "VTH-Melding" (inside E3)
E16. BusinessObject "Vaartuig" (inside E3)
E17. BusinessObject "BOA" (inside E3)
E18. BusinessObject "WoonfraudeAanvraagOfMelding" (inside E3)
E19. BusinessObject "Precario" (inside E3)
E20. BusinessObject "MORAanvraagOfMelding" (inside E3)
E21. BusinessObject "OpenbareActiviteit" (inside E3)
E22. BusinessObject "Document"
E23. BusinessObject "Foto"
E24. BusinessObject "Zaak"
E25. BusinessObject "Heffing"
E26. BusinessObject "Object"

Relationships:
R1. Association with isDirected=true from E4 to E7 "heeft"
R2. Specialization from E7 to E24 "kan leiden tot"
R3. Association with isDirected=true from E5 to E7 "heeft"
R4. Association with isDirected=true from E5 to E4 "betreft"
R5. Specialization from E8 to E1
R6. Specialization from E12 to E22
R7. Association with isDirected=true from E12 to E14 "vermeld in"
R8. Specialization from E10 to E2
R9. Specialization from E13 to E2
R10. Specialization from E15 to E2
R11. Association with isDirected=true from E15 to E23 "heeft"
R12. Association with isDirected=true from E15 to E26 "betreft"
R13. Association with isDirected=true from E17 to E15 "verbalisant"
R14. Specialization from E18 to E2
R15. Association with isDirected=true from E6 to E7 "is van"
R16. Association with isDirected=true from E9 to E7 "heeft"
R17. Specialization from E20 to E2
R18. Association with isDirected=true from E2 to E8 "ingediend door"
R19. Association with isDirected=true from E25 to E14 "heeft grondslag"
R20. Association with isDirected=true from E26 to E16 "is"
