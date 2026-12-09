Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 29 elements and 46 relationships.
Title: Omgevingswet

Elements:
E1. Grouping "Omgevingswet"
E2. BusinessObject "Gebiedsaanwijzing" (inside E1)
E3. BusinessObject "Omgevingswaarderegel" (inside E1)
E4. BusinessObject "Omgevingsnorm" (inside E1)
E5. BusinessObject "Instructieregel" (inside E1)
E6. BusinessObject "Omgevingswaarde" (inside E1)
E7. BusinessObject "RegelVoorIedereen" (inside E1)
E8. BusinessObject "Normwaarde" (inside E1)
E9. BusinessObject "Norm" (inside E1)
E10. BusinessObject "Activiteit" (inside E1)
E11. BusinessObject "Locatie"
E12. BusinessObject "Juridische Regel" (inside E1)
E13. BusinessObject "Maatregelen" (inside E1)
E14. BusinessObject "Toepasbare Regel" (inside E1)
E15. BusinessObject "Idealisatie" (inside E1)
E16. BusinessObject "Omgevingsdocument" (inside E1)
E17. BusinessObject "Conclusie" (inside E1)
E18. BusinessObject "Indieningsvereisten" (inside E1)
E19. BusinessObject "Uitvoeringsregel" (inside E1)
E20. BusinessObject "Rechtspersoon"
E21. BusinessObject "Initiatiefnemer" (inside E1)
E22. BusinessObject "Bevoegd Gezag" (inside E1)
E23. BusinessObject "Gemachtigde" (inside E1)
E24. BusinessObject "Verzoek" (inside E1)
E25. BusinessObject "Uitvoerende instantie" (inside E1)
E26. BusinessObject "Projectlocatie" (inside E1)
E27. BusinessObject "Project" (inside E1)
E28. BusinessObject "Medewerker"
E29. BusinessObject "Zaak"

Relationships:
R1. Association with isDirected=true from E14 to E12 "komt voort uit"
R2. Association with isDirected=true from E14 to E10 "betreft"
R3. Association with isDirected=true from E14 to E19 "heeft"
R4. Association with isDirected=true from E14 to E11 "betreft"
R5. Specialization from E18 to E14
R6. Specialization from E17 to E14
R7. Specialization from E13 to E14
R8. Association with isDirected=true from E27 to E26 "heeft"
R9. Association with isDirected=true from E26 to E11 "betreft"
R10. Association with isDirected=true from E24 to E27 "betreft"
R11. Association with isDirected=true from E24 to E22 "verantwoordelijke"
R12. Association with isDirected=true from E24 to E26 "betreft"
R13. Association with isDirected=true from E24 to E10 "betreft"
R14. Association with isDirected=true from E24 to E11 "betreft"
R15. Association with isDirected=true from E24 to E24 "betreft eerder verzoek"
R16. Association with isDirected=true from E24 to E29 "leidt tot"
R17. Association with isDirected=true from E24 to E25 "behandelaar"
R18. Association with isDirected=true from E23 to E24 "dient in"
R19. Association with isDirected=true from E23 to E21 "is gemachtigd door"
R20. Specialization from E23 to E20
R21. Association with isDirected=true from E21 to E24 "heeft als verantwoordelijke"
R22. Specialization from E21 to E20
R23. Association with isDirected=true from E16 to E15 "heeft idealisatie"
R24. Association with isDirected=true from E12 to E11 "werkingsgebied"
R25. Association with isDirected=true from E12 to E10 "geldt voor"
R26. Association with isDirected=true from E12 to E15 "heeft idealisatie"
R27. Association with isDirected=true from E10 to E11 "is verbonden met"
R28. Association with isDirected=true from E10 to E10 "gerelateerde activiteit"
R29. Association with isDirected=true from E10 to E10 "bovenliggende activiteit"
R30. Specialization from E22 to E20
R31. Association with isDirected=true from E7 to E4 "beschrijft norm"
R32. Specialization from E7 to E12
R33. Association with isDirected=true from E7 to E10 "beschrijft activiteit"
R34. Association with isDirected=true from E7 to E2 "beschrijft gebiedsaanwijzing"
R35. Association with isDirected=true from E5 to E2 "beschrijft gebiedsaanwijzing"
R36. Specialization from E5 to E12
R37. Specialization from E3 to E12
R38. Association with isDirected=true from E3 to E6 "beschrijft"
R39. Association with isDirected=true from E3 to E4 "beschrijft"
R40. Specialization from E6 to E9
R41. Association with isDirected=true from E9 to E8 "bevat"
R42. Association with isDirected=true from E2 to E11 "verwijst naar"
R43. Specialization from E4 to E9
R44. Association with isDirected=true from E8 to E11 "geldt voor"
R45. Association with isDirected=true from E29 to E27 "betreft"
R46. Association with isDirected=true from E28 to E25 "werkt bij"
