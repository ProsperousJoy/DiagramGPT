Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 28 elemen dan 34 hubungan.
Judul: HR

Elemen:
E1. BusinessObject "Opdrachtnemer"
E2. BusinessObject "Opdrachtgever"
E3. Grouping "HR"
E4. BusinessObject "Sollicitant" (di dalam E3)
E5. BusinessObject "Functie" (di dalam E3)
E6. BusinessObject "Functiehuis" (di dalam E3)
E7. BusinessObject "Sollicitatie" (di dalam E3)
E8. BusinessObject "Vacature" (di dalam E3)
E9. BusinessObject "Sollicitatiegesprek" (di dalam E3)
E10. BusinessObject "Formatieplaats" (di dalam E3)
E11. BusinessObject "Dienstverband" (di dalam E3)
E12. BusinessObject "Disciplinaire Maatregel" (di dalam E3)
E13. BusinessObject "Verzuim" (di dalam E3)
E14. BusinessObject "Individueel Keuzebudget" (di dalam E3)
E15. BusinessObject "Verlof" (di dalam E3)
E16. BusinessObject "Werknemer" (di dalam E3)
E17. BusinessObject "Declaratie" (di dalam E3)
E18. BusinessObject "Relatie" (di dalam E3)
E19. BusinessObject "Beoordeling" (di dalam E3)
E20. BusinessObject "Geweldsincident" (di dalam E3)
E21. BusinessObject "Onderwijsinstituut" (di dalam E3)
E22. BusinessObject "Opleiding" (di dalam E3)
E23. BusinessObject "Rol" (di dalam E3)
E24. BusinessObject "NatuurlijkPersoon"
E25. BusinessObject "NietNatuurlijkPersoon"
E26. BusinessObject "OrganisatorischeEenheid"
E27. BusinessObject "Medewerker"
E28. BusinessObject "VestigingVanZaakbehandelendeOrganisatie"

Hubungan:
R1. Association dengan isDirected=true dari E5 ke E6 "onderdeel van"
R2. Association dengan isDirected=true dari E8 ke E5 "vacature bij functie"
R3. Association dengan isDirected=true dari E11 ke E28 "is op vestiging"
R4. Association dengan isDirected=true dari E11 ke E26 "onderdeel van afdeling"
R5. Association dengan isDirected=true dari E11 ke E5 "dienstverband conform functie"
R6. Association dengan isDirected=true dari E10 ke E5 "functie van formatieplaats"
R7. Association dengan isDirected=true dari E10 ke E11 "toegewezen aan"
R8. Association dengan isDirected=true dari E7 ke E8 "op vacature"
R9. Association dengan isDirected=true dari E9 ke E16 "doet sollicitatiegesprek"
R10. Association dengan isDirected=true dari E9 ke E4 "kandidaat"
R11. Association dengan isDirected=true dari E9 ke E7 "in kader van"
R12. Association dengan isDirected=true dari E4 ke E7 "solliciteert op functie"
R13. Specialization dari E4 ke E24
R14. Association dengan isDirected=true dari E16 ke E12 "heeft maatregel"
R15. Specialization dari E16 ke E27
R16. Association dengan isDirected=true dari E16 ke E19 "Beoordeelt door"
R17. Association dengan isDirected=true dari E16 ke E23 "heeft"
R18. Association dengan isDirected=true dari E16 ke E19 "beoordeling van"
R19. Association dengan isDirected=true dari E16 ke E15 "heeft verlof"
R20. Association dengan isDirected=true dari E16 ke E7 "solliciteert"
R21. Association dengan isDirected=true dari E16 ke E22 "heeft genoten"
R22. Association dengan isDirected=true dari E16 ke E20 "heeft ondergaan"
R23. Association dengan isDirected=true dari E16 ke E13 "heeft verzuim"
R24. Association dengan isDirected=true dari E16 ke E11 "medewerker heeft dienstverband"
R25. Association dengan isDirected=true dari E16 ke E17 "dient in"
R26. Association dengan isDirected=true dari E16 ke E18 "is partner van"
R27. Association dengan isDirected=true dari E22 ke E21 "wordt gegeven door"
R28. Association dengan isDirected=true dari E23 ke E26 "hoort bij"
R29. Specialization dari E18 ke E24
R30. Association dengan isDirected=true dari E18 ke E16 "is kind van"
R31. Association dengan isDirected=true dari E14 ke E16 "heeft individueel keuzebudget"
R32. Specialization dari E21 ke E25
R33. Association dengan isDirected=true dari E2 ke E5 "uitgevoerd door"
R34. Association dengan isDirected=true dari E1 ke E5 "uitgevoerd door"
