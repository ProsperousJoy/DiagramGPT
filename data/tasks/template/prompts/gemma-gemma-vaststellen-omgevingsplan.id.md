Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 44 elemen dan 51 hubungan.
Judul: Vaststellen omgevingsplan

Elemen:
E1. BusinessActor "Waterschap Rivier & Delta"
E2. BusinessActor "Bedrijfsactor Gemeenteraad"
E3. BusinessActor "Bedrijfsactor Afdeling Ruimtelijke leefomgeving"
E4. BusinessActor "Bedrijfsactor College B&W"
E5. BusinessActor "Bedrijfsactor Afdeling Communicatie"
E6. BusinessActor "Bedrijfsactor Team Ruimtelijk beleid" (di dalam E3)
E7. BusinessActor "Bedrijfsactor Team Ruimtelijk advies & recht" (di dalam E3)
E8. BusinessActor "Bedrijfsactor Team bekendmakingen" (di dalam E5)
E9. BusinessRole "Bedrijfsrol Beleidsmedewerker"
E10. BusinessRole "Bedrijfsrol Ruimtelijk adviseur"
E11. BusinessRole "Bedrijfsrol adviseur"
E12. BusinessRole "Bedrijfsrol Communicatieadviseur"
E13. BusinessProcess "Bedrijfsproces Vaststellen omgevingsplan"
E14. BusinessProcess "Deelproces Voorbereiden Vaststellen Omgevingsplan" (di dalam E13)
E15. BusinessProcess "Deelproces Ontwerpen" (di dalam E13)
E16. BusinessProcess "Deelproces Vaststellen" (di dalam E13)
E17. BusinessProcess "Deelproces Bekendmaken" (di dalam E13)
E18. BusinessProcess "Deelproces Intake" (di dalam E14)
E19. BusinessProcess "Deelproces Vaststellen opdracht" (di dalam E14)
E20. BusinessProcess "Deelproces Uitvoeren participatie" (di dalam E14)
E21. BusinessProcess "Deelproces Vaststellen nota van uitgangspunten" (di dalam E14)
E22. BusinessProcess "Deelproces Vaststellen voorontwerp" (di dalam E15)
E23. BusinessProcess "Deelproces Uitvoeren inspraakprocedure" (di dalam E15)
E24. BusinessProcess "Deelproces Vaststellen ontwerp" (di dalam E15)
E25. BusinessProcess "Deelproces uitvoeren UVP" (di dalam E16)
E26. BusinessProcess "Deelproces Opstellen voorstel omgevingsplan" (di dalam E16)
E27. BusinessProcess "Deelproces Vaststellen omgevingsplan" (di dalam E16)
E28. BusinessProcess "Deelproces Publiceren omgevingsplan" (di dalam E17)
E29. BusinessProcess "Deelproces Informeren belanghebbenden" (di dalam E17)
E30. Container "Procesbouwsteen Participatie"
E31. Container "Procesbouwsteen Inspraakprocedure"
E32. Container "Procesbouwsteen UVP"
E33. Container "Procesbouwsteen Publiceren"
E34. BusinessService "Deelservice Participatie" (di dalam E30)
E35. BusinessService "Deelservice Inspraakprocedure" (di dalam E31)
E36. BusinessService "Deelservice Uniforme Voorbereidingsprocedure" (di dalam E32)
E37. BusinessService "Deelservice Publiceren" (di dalam E33)
E38. BusinessProcess "Generiek deelproces Uitvoeren participatie" (di dalam E30)
E39. BusinessProcess "Generiek deelproces Uitvoeren inspraakprocedure" (di dalam E31)
E40. BusinessProcess "Generiek deelproces Uitvoeren Uniforme Voorbereidingsprocedure" (di dalam E32)
E41. BusinessProcess "Generiek deelproces Publiceren" (di dalam E33)
E42. BusinessProcess "Processtap Aanleveren aan DSO" (di dalam E41)
E43. BusinessProcess "Processtap Publiceren gemeentelijke website" (di dalam E41)
E44. BusinessProcess "Processtap Aanleveren aan (lokale) media" (di dalam E41)

Hubungan:
R1. Triggering dari E18 ke E19
R2. Triggering dari E19 ke E20
R3. Triggering dari E20 ke E21
R4. Triggering dari E21 ke E22
R5. Triggering dari E22 ke E23
R6. Triggering dari E23 ke E24
R7. Triggering dari E24 ke E25
R8. Triggering dari E25 ke E26
R9. Triggering dari E26 ke E27
R10. Triggering dari E27 ke E28
R11. Triggering dari E28 ke E29
R12. Serving dari E37 ke E28
R13. Realization dari E41 ke E37
R14. Triggering dari E42 ke E43
R15. Triggering dari E43 ke E44
R16. Serving dari E36 ke E25
R17. Realization dari E40 ke E36
R18. Serving dari E34 ke E20
R19. Realization dari E38 ke E34
R20. Serving dari E35 ke E23
R21. Realization dari E39 ke E35
R22. Assignment dari E9 ke E18
R23. Assignment dari E9 ke E20
R24. Assignment dari E9 ke E21
R25. Assignment dari E9 ke E25
R26. Assignment dari E9 ke E26
R27. Assignment dari E9 ke E24
R28. Assignment dari E9 ke E23
R29. Assignment dari E9 ke E22
R30. Assignment dari E8 ke E12
R31. Assignment dari E6 ke E9
R32. Assignment dari E7 ke E10
R33. Assignment dari E10 ke E18
R34. Assignment dari E10 ke E21
R35. Assignment dari E10 ke E26
R36. Assignment dari E12 ke E28
R37. Assignment dari E12 ke E25
R38. Assignment dari E12 ke E23
R39. Assignment dari E12 ke E20
R40. Assignment dari E12 ke E29
R41. Assignment dari E2 ke E19
R42. Assignment dari E2 ke E21
R43. Assignment dari E2 ke E27
R44. Assignment dari E4 ke E19
R45. Assignment dari E4 ke E21
R46. Assignment dari E4 ke E22
R47. Assignment dari E4 ke E24
R48. Assignment dari E4 ke E27
R49. Assignment dari E1 ke E11
R50. Assignment dari E11 ke E22
R51. Assignment dari E11 ke E24
