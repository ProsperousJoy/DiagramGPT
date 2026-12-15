Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 32 elemen dan 32 hubungan.
Judul: Museum

Elemen:
E1. BusinessObject "Kostenplaats"
E2. BusinessObject "Leverancier"
E3. Grouping "Museum"
E4. BusinessObject "Winkelverkoopgroep" (di dalam E3)
E5. BusinessObject "Collectie" (di dalam E3)
E6. BusinessObject "Prijs" (di dalam E3)
E7. BusinessObject "Balieverkoop" (di dalam E3)
E8. BusinessObject "Product" (di dalam E3)
E9. BusinessObject "Doelgroep" (di dalam E3)
E10. BusinessObject "Entreekaart" (di dalam E3)
E11. BusinessObject "Mailing" (di dalam E3)
E12. BusinessObject "Balieverkoop Entreekaart" (di dalam E3)
E13. BusinessObject "Museumrelatie" (di dalam E3)
E14. BusinessObject "Programma" (di dalam E3)
E15. BusinessObject "Rondleiding" (di dalam E3)
E16. BusinessObject "Zaal" (di dalam E3)
E17. BusinessObject "Activiteit" (di dalam E3)
E18. BusinessObject "Reservering" (di dalam E3)
E19. BusinessObject "Standplaats" (di dalam E3)
E20. BusinessObject "Voorziening" (di dalam E3)
E21. BusinessObject "Belanghebbende" (di dalam E3)
E22. BusinessObject "Incident" (di dalam E3)
E23. BusinessObject "Museumobject" (di dalam E3)
E24. BusinessObject "Tentoonstelling" (di dalam E3)
E25. BusinessObject "Bruikleen" (di dalam E3)
E26. BusinessObject "Rol" (di dalam E3)
E27. BusinessObject "Lener" (di dalam E3)
E28. BusinessObject "Samensteller" (di dalam E3)
E29. BusinessObject "Rechtspersoon"
E30. BusinessObject "Medewerker"
E31. BusinessObject "Historisch Persoon"
E32. BusinessObject "Erfgoed Object"

Hubungan:
R1. Association dengan isDirected=true dari E5 ke E23 "bevat"
R2. Association dengan isDirected=true dari E23 ke E21 "heeft"
R3. Association dengan isDirected=true dari E23 ke E31 "heeft verbinding"
R4. Association dengan isDirected=true dari E23 ke E25 "betreft"
R5. Association dengan isDirected=true dari E23 ke E19 "locatie"
R6. Association dengan isDirected=true dari E23 ke E24 "onderdeel"
R7. Specialization dari E23 ke E32
R8. Association dengan isDirected=true dari E7 ke E6 "tegen prijs"
R9. Association dengan isDirected=true dari E7 ke E8 "betreft"
R10. Association dengan isDirected=true dari E8 ke E2 "leverancier"
R11. Association dengan isDirected=true dari E8 ke E6 "heeft prijs"
R12. Specialization dari E12 ke E7
R13. Association dengan isDirected=true dari E15 ke E24 "voor"
R14. Association dengan isDirected=true dari E24 ke E16
R15. Association dengan isDirected=true dari E24 ke E31 "is gewijd aan"
R16. Association dengan isDirected=true dari E17 ke E18 "heeft"
R17. Association dengan isDirected=true dari E17 ke E15 "heeft"
R18. Association dengan isDirected=true dari E13 ke E9 "valt binnen"
R19. Specialization dari E13 ke E29
R20. Association dengan isDirected=true dari E13 ke E14 "voor"
R21. Association dengan isDirected=true dari E14 ke E1 "heeft"
R22. Association dengan isDirected=true dari E11 ke E13 "versturen aan"
R23. Specialization dari E28 ke E30
R24. Association dengan isDirected=true dari E28 ke E24 "stelt samen"
R25. Association dengan isDirected=true dari E22 ke E23 "betreft"
R26. Specialization dari E21 ke E29
R27. Association dengan isDirected=true dari E18 ke E20 "betreft"
R28. Association dengan isDirected=true dari E18 ke E16 "betreft"
R29. Specialization dari E10 ke E8
R30. Association dengan isDirected=true dari E25 ke E24 "is bedoeld voor"
R31. Specialization dari E27 ke E29
R32. Association dengan isDirected=true dari E27 ke E25 "is"
