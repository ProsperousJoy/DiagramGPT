Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 31 elemen dan 39 hubungan.
Judul: Schuldhulpverlening

Elemen:
E1. BusinessObject "Client"
E2. BusinessObject "Rechtspersoon"
E3. BusinessObject "Gemeente"
E4. BusinessObject "NatuurlijkPersoon"
E5. Grouping "Schuldhulpverlening"
E6. BusinessObject "PlanVanAanpak" (di dalam E5)
E7. BusinessObject "Woningbezit" (di dalam E5)
E8. BusinessObject "WSNP-verklaring" (di dalam E5)
E9. BusinessObject "Moratorium" (di dalam E5)
E10. BusinessObject "Ondernemer" (di dalam E5)
E11. BusinessObject "VoorlopigeVoorziening" (di dalam E5)
E12. BusinessObject "InformatieEnAdvies" (di dalam E5)
E13. BusinessObject "WSNP-traject" (di dalam E5)
E14. BusinessObject "Leefsituatie" (di dalam E5)
E15. BusinessObject "Uitstroom" (di dalam E5)
E16. BusinessObject "Partner" (di dalam E5)
E17. BusinessObject "Schuldhulptraject" (di dalam E5)
E18. BusinessObject "Schuld" (di dalam E5)
E19. BusinessObject "NietNatuurlijkPersoon"
E20. BusinessObject "Schuldeiser" (di dalam E5)
E21. BusinessObject "Schuldhulporganisatie" (di dalam E5)
E22. BusinessObject "Crisisinterventie" (di dalam E5)
E23. BusinessObject "Intake" (di dalam E5)
E24. BusinessObject "Aanmelding" (di dalam E5)
E25. BusinessObject "Inkomen" (di dalam E5)
E26. BusinessObject "Begeleiding" (di dalam E5)
E27. BusinessObject "Stabilisatie" (di dalam E5)
E28. BusinessObject "Schuldregeling" (di dalam E5)
E29. BusinessObject "Nazorg" (di dalam E5)
E30. BusinessObject "Contactpersoon" (di dalam E5)
E31. BusinessObject "Oplossing" (di dalam E5)

Hubungan:
R1. Association dengan isDirected=true dari E17 ke E28 "bevat"
R2. Association dengan isDirected=true dari E17 ke E23 "bevat"
R3. Association dengan isDirected=true dari E17 ke E1 "heeft traject"
R4. Association dengan isDirected=true dari E17 ke E11 "heeft"
R5. Association dengan isDirected=true dari E17 ke E22 "kan hebben"
R6. Association dengan isDirected=true dari E17 ke E3 "onder verantwoordelijkheid van"
R7. Association dengan isDirected=true dari E17 ke E29 "bevat"
R8. Association dengan isDirected=true dari E17 ke E12 "bevat"
R9. Association dengan isDirected=true dari E17 ke E31 "bevat"
R10. Association dengan isDirected=true dari E17 ke E6 "heeft"
R11. Association dengan isDirected=true dari E17 ke E24 "bevat"
R12. Association dengan isDirected=true dari E17 ke E18 "heeft"
R13. Association dengan isDirected=true dari E17 ke E27 "bevat"
R14. Association dengan isDirected=true dari E17 ke E26 "bevat"
R15. Association dengan isDirected=true dari E17 ke E9 "kan hebben"
R16. Association dengan isDirected=true dari E14 ke E16 "heeft"
R17. Association dengan isDirected=true dari E14 ke E7 "heeft"
R18. Association dengan isDirected=true dari E14 ke E10 "is"
R19. Association dengan isDirected=true dari E14 ke E25 "heeft"
R20. Association dengan isDirected=true dari E23 ke E27 "resulteert in"
R21. Association dengan isDirected=true dari E23 ke E12 "resulteert in"
R22. Association dengan isDirected=true dari E23 ke E26 "resulteert in"
R23. Association dengan isDirected=true dari E26 ke E29 "resulteert in"
R24. Association dengan isDirected=true dari E28 ke E26 "resulteert in"
R25. Association dengan isDirected=true dari E28 ke E31 "resulteert in"
R26. Association dengan isDirected=true dari E27 ke E28 "resulteert in"
R27. Association dengan isDirected=true dari E27 ke E26 "resulteert in"
R28. Association dengan isDirected=true dari E21 ke E17 "voert traject uit"
R29. Association dengan isDirected=true dari E21 ke E30 "heeft"
R30. Specialization dari E21 ke E19
R31. Association dengan isDirected=true dari E24 ke E23 "resulteert in"
R32. Specialization dari E16 ke E4 "is een"
R33. Association dengan isDirected=true dari E13 ke E14 "heeft"
R34. Association dengan isDirected=true dari E18 ke E20 "schuld bij"
R35. Association dengan isDirected=true dari E31 ke E29 "resulteert in"
R36. Specialization dari E20 ke E2
R37. Association dengan isDirected=true dari E1 ke E15 "heeft uitstroomreden"
R38. Association dengan isDirected=true dari E1 ke E17 "heeft traject"
R39. Association dengan isDirected=true dari E1 ke E14 "heeft financiele situatie"
