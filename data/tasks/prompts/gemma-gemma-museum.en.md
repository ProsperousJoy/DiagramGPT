Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 32 elements and 32 relationships.
Title: Museum

Elements:
E1. BusinessObject "Kostenplaats"
E2. BusinessObject "Leverancier"
E3. Grouping "Museum"
E4. BusinessObject "Winkelverkoopgroep" (inside E3)
E5. BusinessObject "Collectie" (inside E3)
E6. BusinessObject "Prijs" (inside E3)
E7. BusinessObject "Balieverkoop" (inside E3)
E8. BusinessObject "Product" (inside E3)
E9. BusinessObject "Doelgroep" (inside E3)
E10. BusinessObject "Entreekaart" (inside E3)
E11. BusinessObject "Mailing" (inside E3)
E12. BusinessObject "Balieverkoop Entreekaart" (inside E3)
E13. BusinessObject "Museumrelatie" (inside E3)
E14. BusinessObject "Programma" (inside E3)
E15. BusinessObject "Rondleiding" (inside E3)
E16. BusinessObject "Zaal" (inside E3)
E17. BusinessObject "Activiteit" (inside E3)
E18. BusinessObject "Reservering" (inside E3)
E19. BusinessObject "Standplaats" (inside E3)
E20. BusinessObject "Voorziening" (inside E3)
E21. BusinessObject "Belanghebbende" (inside E3)
E22. BusinessObject "Incident" (inside E3)
E23. BusinessObject "Museumobject" (inside E3)
E24. BusinessObject "Tentoonstelling" (inside E3)
E25. BusinessObject "Bruikleen" (inside E3)
E26. BusinessObject "Rol" (inside E3)
E27. BusinessObject "Lener" (inside E3)
E28. BusinessObject "Samensteller" (inside E3)
E29. BusinessObject "Rechtspersoon"
E30. BusinessObject "Medewerker"
E31. BusinessObject "Historisch Persoon"
E32. BusinessObject "Erfgoed Object"

Relationships:
R1. Association with isDirected=true from E5 to E23 "bevat"
R2. Association with isDirected=true from E23 to E21 "heeft"
R3. Association with isDirected=true from E23 to E31 "heeft verbinding"
R4. Association with isDirected=true from E23 to E25 "betreft"
R5. Association with isDirected=true from E23 to E19 "locatie"
R6. Association with isDirected=true from E23 to E24 "onderdeel"
R7. Specialization from E23 to E32
R8. Association with isDirected=true from E7 to E6 "tegen prijs"
R9. Association with isDirected=true from E7 to E8 "betreft"
R10. Association with isDirected=true from E8 to E2 "leverancier"
R11. Association with isDirected=true from E8 to E6 "heeft prijs"
R12. Specialization from E12 to E7
R13. Association with isDirected=true from E15 to E24 "voor"
R14. Association with isDirected=true from E24 to E16
R15. Association with isDirected=true from E24 to E31 "is gewijd aan"
R16. Association with isDirected=true from E17 to E18 "heeft"
R17. Association with isDirected=true from E17 to E15 "heeft"
R18. Association with isDirected=true from E13 to E9 "valt binnen"
R19. Specialization from E13 to E29
R20. Association with isDirected=true from E13 to E14 "voor"
R21. Association with isDirected=true from E14 to E1 "heeft"
R22. Association with isDirected=true from E11 to E13 "versturen aan"
R23. Specialization from E28 to E30
R24. Association with isDirected=true from E28 to E24 "stelt samen"
R25. Association with isDirected=true from E22 to E23 "betreft"
R26. Specialization from E21 to E29
R27. Association with isDirected=true from E18 to E20 "betreft"
R28. Association with isDirected=true from E18 to E16 "betreft"
R29. Specialization from E10 to E8
R30. Association with isDirected=true from E25 to E24 "is bedoeld voor"
R31. Specialization from E27 to E29
R32. Association with isDirected=true from E27 to E25 "is"
