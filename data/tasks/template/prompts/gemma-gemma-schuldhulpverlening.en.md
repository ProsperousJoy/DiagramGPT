Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 31 elements and 39 relationships.
Title: Schuldhulpverlening

Elements:
E1. BusinessObject "Client"
E2. BusinessObject "Rechtspersoon"
E3. BusinessObject "Gemeente"
E4. BusinessObject "NatuurlijkPersoon"
E5. Grouping "Schuldhulpverlening"
E6. BusinessObject "PlanVanAanpak" (inside E5)
E7. BusinessObject "Woningbezit" (inside E5)
E8. BusinessObject "WSNP-verklaring" (inside E5)
E9. BusinessObject "Moratorium" (inside E5)
E10. BusinessObject "Ondernemer" (inside E5)
E11. BusinessObject "VoorlopigeVoorziening" (inside E5)
E12. BusinessObject "InformatieEnAdvies" (inside E5)
E13. BusinessObject "WSNP-traject" (inside E5)
E14. BusinessObject "Leefsituatie" (inside E5)
E15. BusinessObject "Uitstroom" (inside E5)
E16. BusinessObject "Partner" (inside E5)
E17. BusinessObject "Schuldhulptraject" (inside E5)
E18. BusinessObject "Schuld" (inside E5)
E19. BusinessObject "NietNatuurlijkPersoon"
E20. BusinessObject "Schuldeiser" (inside E5)
E21. BusinessObject "Schuldhulporganisatie" (inside E5)
E22. BusinessObject "Crisisinterventie" (inside E5)
E23. BusinessObject "Intake" (inside E5)
E24. BusinessObject "Aanmelding" (inside E5)
E25. BusinessObject "Inkomen" (inside E5)
E26. BusinessObject "Begeleiding" (inside E5)
E27. BusinessObject "Stabilisatie" (inside E5)
E28. BusinessObject "Schuldregeling" (inside E5)
E29. BusinessObject "Nazorg" (inside E5)
E30. BusinessObject "Contactpersoon" (inside E5)
E31. BusinessObject "Oplossing" (inside E5)

Relationships:
R1. Association with isDirected=true from E17 to E28 "bevat"
R2. Association with isDirected=true from E17 to E23 "bevat"
R3. Association with isDirected=true from E17 to E1 "heeft traject"
R4. Association with isDirected=true from E17 to E11 "heeft"
R5. Association with isDirected=true from E17 to E22 "kan hebben"
R6. Association with isDirected=true from E17 to E3 "onder verantwoordelijkheid van"
R7. Association with isDirected=true from E17 to E29 "bevat"
R8. Association with isDirected=true from E17 to E12 "bevat"
R9. Association with isDirected=true from E17 to E31 "bevat"
R10. Association with isDirected=true from E17 to E6 "heeft"
R11. Association with isDirected=true from E17 to E24 "bevat"
R12. Association with isDirected=true from E17 to E18 "heeft"
R13. Association with isDirected=true from E17 to E27 "bevat"
R14. Association with isDirected=true from E17 to E26 "bevat"
R15. Association with isDirected=true from E17 to E9 "kan hebben"
R16. Association with isDirected=true from E14 to E16 "heeft"
R17. Association with isDirected=true from E14 to E7 "heeft"
R18. Association with isDirected=true from E14 to E10 "is"
R19. Association with isDirected=true from E14 to E25 "heeft"
R20. Association with isDirected=true from E23 to E27 "resulteert in"
R21. Association with isDirected=true from E23 to E12 "resulteert in"
R22. Association with isDirected=true from E23 to E26 "resulteert in"
R23. Association with isDirected=true from E26 to E29 "resulteert in"
R24. Association with isDirected=true from E28 to E26 "resulteert in"
R25. Association with isDirected=true from E28 to E31 "resulteert in"
R26. Association with isDirected=true from E27 to E28 "resulteert in"
R27. Association with isDirected=true from E27 to E26 "resulteert in"
R28. Association with isDirected=true from E21 to E17 "voert traject uit"
R29. Association with isDirected=true from E21 to E30 "heeft"
R30. Specialization from E21 to E19
R31. Association with isDirected=true from E24 to E23 "resulteert in"
R32. Specialization from E16 to E4 "is een"
R33. Association with isDirected=true from E13 to E14 "heeft"
R34. Association with isDirected=true from E18 to E20 "schuld bij"
R35. Association with isDirected=true from E31 to E29 "resulteert in"
R36. Specialization from E20 to E2
R37. Association with isDirected=true from E1 to E15 "heeft uitstroomreden"
R38. Association with isDirected=true from E1 to E17 "heeft traject"
R39. Association with isDirected=true from E1 to E14 "heeft financiele situatie"
