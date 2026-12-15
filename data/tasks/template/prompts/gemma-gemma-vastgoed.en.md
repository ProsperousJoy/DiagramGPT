Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 28 elements and 33 relationships.
Title: Vastgoed

Elements:
E1. BusinessObject "KadastraleOnroerendeZaak"
E2. BusinessObject "Leverancier"
E3. BusinessObject "KadastraalPerceel"
E4. BusinessObject "Pand"
E5. BusinessObject "Inkooporder"
E6. BusinessObject "Rechtspersoon"
E7. Grouping "Vastgoed"
E8. BusinessObject "CultuurOnbebouwd" (inside E7)
E9. BusinessObject "Verblijfsobject"
E10. BusinessObject "Verhuurbaar Eenheid" (inside E7)
E11. BusinessObject "Vastgoedobject" (inside E7)
E12. BusinessObject "Vastgoed Contract" (inside E7)
E13. BusinessObject "Eigenaar" (inside E7)
E14. BusinessObject "Werkbon" (inside E7)
E15. BusinessObject "Huurder" (inside E7)
E16. BusinessObject "Aanbesteding Vastgoed" (inside E7)
E17. BusinessObject "Pachter" (inside E7)
E18. BusinessObject "Zakelijk Recht" (inside E7)
E19. BusinessObject "WOZ-object"
E20. BusinessObject "MJOP" (inside E7)
E21. BusinessObject "LocatieaanduidingWozObject" (inside E7)
E22. BusinessObject "Inspectie" (inside E7)
E23. BusinessObject "Gebruiksdoel" (inside E7)
E24. BusinessObject "Aanbesteding"
E25. BusinessObject "ZakelijkRecht"
E26. BusinessObject "Nummeraanduiding"
E27. BusinessObject "Kostenplaats"
E28. BusinessObject "GebouwdObject"

Relationships:
R1. Association with isDirected=true from E11 to E12 "heeft"
R2. Association with isDirected=true from E11 to E1 "betreft"
R3. Association with isDirected=true from E11 to E3 "betreft"
R4. Association with isDirected=true from E11 to E18 "betreft"
R5. Association with isDirected=true from E11 to E10 "heeft"
R6. Association with isDirected=true from E11 to E4 "betreft"
R7. Association with isDirected=true from E11 to E22 "betreft"
R8. Association with isDirected=true from E12 to E6 "heeft"
R9. Association with isDirected=true from E22 to E20 "leidt tot"
R10. Association with isDirected=true from E10 to E12 "heeft"
R11. Association with isDirected=true from E18 to E17 "pacht"
R12. Specialization from E18 to E25
R13. Association with isDirected=true from E18 to E27 "heeft"
R14. Association with isDirected=true from E18 to E13 "heeft eigenaar"
R15. Association with isDirected=true from E14 to E11 "betreft"
R16. Association with isDirected=true from E20 to E11 "betreft"
R17. Association with isDirected=true from E20 to E14 "gerealiseerd door"
R18. Specialization from E13 to E6
R19. Specialization from E17 to E6
R20. Association with isDirected=true from E15 to E18 "heeft huurrecht"
R21. Specialization from E15 to E6
R22. Association with isDirected=true from E21 to E19 "heeft"
R23. Specialization from E16 to E24
R24. Association with isDirected=true from E16 to E14 "uitvoering van"
R25. Association with isDirected=true from E1 to E8 "heeft"
R26. Association with isDirected=true from E4 to E11 "heeft"
R27. Association with isDirected=true from E27 to E11 "heeft"
R28. Association with isDirected=true from E9 to E11 "heeft"
R29. Association with isDirected=true from E26 to E21 "verwijst naar"
R30. Association with isDirected=true from E28 to E23 "heeft"
R31. Association with isDirected=true from E2 to E14 "voert werk uit conform"
R32. Association with isDirected=true from E2 to E16 "heeft gekwalificeerd"
R33. Association with isDirected=true from E5 to E14 "hoort bij"
