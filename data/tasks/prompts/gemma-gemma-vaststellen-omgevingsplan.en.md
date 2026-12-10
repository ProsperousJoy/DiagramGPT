Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 44 elements and 51 relationships.
Title: Vaststellen omgevingsplan

Elements:
E1. BusinessActor "Waterschap Rivier & Delta"
E2. BusinessActor "Bedrijfsactor Gemeenteraad"
E3. BusinessActor "Bedrijfsactor Afdeling Ruimtelijke leefomgeving"
E4. BusinessActor "Bedrijfsactor College B&W"
E5. BusinessActor "Bedrijfsactor Afdeling Communicatie"
E6. BusinessActor "Bedrijfsactor Team Ruimtelijk beleid" (inside E3)
E7. BusinessActor "Bedrijfsactor Team Ruimtelijk advies & recht" (inside E3)
E8. BusinessActor "Bedrijfsactor Team bekendmakingen" (inside E5)
E9. BusinessRole "Bedrijfsrol Beleidsmedewerker"
E10. BusinessRole "Bedrijfsrol Ruimtelijk adviseur"
E11. BusinessRole "Bedrijfsrol adviseur"
E12. BusinessRole "Bedrijfsrol Communicatieadviseur"
E13. BusinessProcess "Bedrijfsproces Vaststellen omgevingsplan"
E14. BusinessProcess "Deelproces Voorbereiden Vaststellen Omgevingsplan" (inside E13)
E15. BusinessProcess "Deelproces Ontwerpen" (inside E13)
E16. BusinessProcess "Deelproces Vaststellen" (inside E13)
E17. BusinessProcess "Deelproces Bekendmaken" (inside E13)
E18. BusinessProcess "Deelproces Intake" (inside E14)
E19. BusinessProcess "Deelproces Vaststellen opdracht" (inside E14)
E20. BusinessProcess "Deelproces Uitvoeren participatie" (inside E14)
E21. BusinessProcess "Deelproces Vaststellen nota van uitgangspunten" (inside E14)
E22. BusinessProcess "Deelproces Vaststellen voorontwerp" (inside E15)
E23. BusinessProcess "Deelproces Uitvoeren inspraakprocedure" (inside E15)
E24. BusinessProcess "Deelproces Vaststellen ontwerp" (inside E15)
E25. BusinessProcess "Deelproces uitvoeren UVP" (inside E16)
E26. BusinessProcess "Deelproces Opstellen voorstel omgevingsplan" (inside E16)
E27. BusinessProcess "Deelproces Vaststellen omgevingsplan" (inside E16)
E28. BusinessProcess "Deelproces Publiceren omgevingsplan" (inside E17)
E29. BusinessProcess "Deelproces Informeren belanghebbenden" (inside E17)
E30. Container "Procesbouwsteen Participatie"
E31. Container "Procesbouwsteen Inspraakprocedure"
E32. Container "Procesbouwsteen UVP"
E33. Container "Procesbouwsteen Publiceren"
E34. BusinessService "Deelservice Participatie" (inside E30)
E35. BusinessService "Deelservice Inspraakprocedure" (inside E31)
E36. BusinessService "Deelservice Uniforme Voorbereidingsprocedure" (inside E32)
E37. BusinessService "Deelservice Publiceren" (inside E33)
E38. BusinessProcess "Generiek deelproces Uitvoeren participatie" (inside E30)
E39. BusinessProcess "Generiek deelproces Uitvoeren inspraakprocedure" (inside E31)
E40. BusinessProcess "Generiek deelproces Uitvoeren Uniforme Voorbereidingsprocedure" (inside E32)
E41. BusinessProcess "Generiek deelproces Publiceren" (inside E33)
E42. BusinessProcess "Processtap Aanleveren aan DSO" (inside E41)
E43. BusinessProcess "Processtap Publiceren gemeentelijke website" (inside E41)
E44. BusinessProcess "Processtap Aanleveren aan (lokale) media" (inside E41)

Relationships:
R1. Triggering from E18 to E19
R2. Triggering from E19 to E20
R3. Triggering from E20 to E21
R4. Triggering from E21 to E22
R5. Triggering from E22 to E23
R6. Triggering from E23 to E24
R7. Triggering from E24 to E25
R8. Triggering from E25 to E26
R9. Triggering from E26 to E27
R10. Triggering from E27 to E28
R11. Triggering from E28 to E29
R12. Serving from E37 to E28
R13. Realization from E41 to E37
R14. Triggering from E42 to E43
R15. Triggering from E43 to E44
R16. Serving from E36 to E25
R17. Realization from E40 to E36
R18. Serving from E34 to E20
R19. Realization from E38 to E34
R20. Serving from E35 to E23
R21. Realization from E39 to E35
R22. Assignment from E9 to E18
R23. Assignment from E9 to E20
R24. Assignment from E9 to E21
R25. Assignment from E9 to E25
R26. Assignment from E9 to E26
R27. Assignment from E9 to E24
R28. Assignment from E9 to E23
R29. Assignment from E9 to E22
R30. Assignment from E8 to E12
R31. Assignment from E6 to E9
R32. Assignment from E7 to E10
R33. Assignment from E10 to E18
R34. Assignment from E10 to E21
R35. Assignment from E10 to E26
R36. Assignment from E12 to E28
R37. Assignment from E12 to E25
R38. Assignment from E12 to E23
R39. Assignment from E12 to E20
R40. Assignment from E12 to E29
R41. Assignment from E2 to E19
R42. Assignment from E2 to E21
R43. Assignment from E2 to E27
R44. Assignment from E4 to E19
R45. Assignment from E4 to E21
R46. Assignment from E4 to E22
R47. Assignment from E4 to E24
R48. Assignment from E4 to E27
R49. Assignment from E1 to E11
R50. Assignment from E11 to E22
R51. Assignment from E11 to E24
