Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 26 elemen dan 20 hubungan.
Judul: Veiligheid en Vergunningen

Elemen:
E1. BusinessObject "Rechtspersoon"
E2. BusinessObject "AanvraagOfMelding"
E3. Grouping "Veiligheid en Vergunningen"
E4. BusinessObject "Kosten" (di dalam E3)
E5. BusinessObject "Vordering" (di dalam E3)
E6. BusinessObject "Leges_Grondslag" (di dalam E3)
E7. BusinessObject "VTHzaak" (di dalam E3)
E8. BusinessObject "Indiener" (di dalam E3)
E9. BusinessObject "Inspectie" (di dalam E3)
E10. BusinessObject "WoonoverlastAanvraagOfMelding" (di dalam E3)
E11. BusinessObject "Ligplaatsontheffing" (di dalam E3)
E12. BusinessObject "Heffingsverordening" (di dalam E3)
E13. BusinessObject "VOMAanvraagOfMelding" (di dalam E3)
E14. BusinessObject "Heffinggrondslag" (di dalam E3)
E15. BusinessObject "VTH-Melding" (di dalam E3)
E16. BusinessObject "Vaartuig" (di dalam E3)
E17. BusinessObject "BOA" (di dalam E3)
E18. BusinessObject "WoonfraudeAanvraagOfMelding" (di dalam E3)
E19. BusinessObject "Precario" (di dalam E3)
E20. BusinessObject "MORAanvraagOfMelding" (di dalam E3)
E21. BusinessObject "OpenbareActiviteit" (di dalam E3)
E22. BusinessObject "Document"
E23. BusinessObject "Foto"
E24. BusinessObject "Zaak"
E25. BusinessObject "Heffing"
E26. BusinessObject "Object"

Hubungan:
R1. Association dengan isDirected=true dari E4 ke E7 "heeft"
R2. Specialization dari E7 ke E24 "kan leiden tot"
R3. Association dengan isDirected=true dari E5 ke E7 "heeft"
R4. Association dengan isDirected=true dari E5 ke E4 "betreft"
R5. Specialization dari E8 ke E1
R6. Specialization dari E12 ke E22
R7. Association dengan isDirected=true dari E12 ke E14 "vermeld in"
R8. Specialization dari E10 ke E2
R9. Specialization dari E13 ke E2
R10. Specialization dari E15 ke E2
R11. Association dengan isDirected=true dari E15 ke E23 "heeft"
R12. Association dengan isDirected=true dari E15 ke E26 "betreft"
R13. Association dengan isDirected=true dari E17 ke E15 "verbalisant"
R14. Specialization dari E18 ke E2
R15. Association dengan isDirected=true dari E6 ke E7 "is van"
R16. Association dengan isDirected=true dari E9 ke E7 "heeft"
R17. Specialization dari E20 ke E2
R18. Association dengan isDirected=true dari E2 ke E8 "ingediend door"
R19. Association dengan isDirected=true dari E25 ke E14 "heeft grondslag"
R20. Association dengan isDirected=true dari E26 ke E16 "is"
