Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 28 elements and 34 relationships.
Title: HR

Elements:
E1. BusinessObject "Opdrachtnemer"
E2. BusinessObject "Opdrachtgever"
E3. Grouping "HR"
E4. BusinessObject "Sollicitant" (inside E3)
E5. BusinessObject "Functie" (inside E3)
E6. BusinessObject "Functiehuis" (inside E3)
E7. BusinessObject "Sollicitatie" (inside E3)
E8. BusinessObject "Vacature" (inside E3)
E9. BusinessObject "Sollicitatiegesprek" (inside E3)
E10. BusinessObject "Formatieplaats" (inside E3)
E11. BusinessObject "Dienstverband" (inside E3)
E12. BusinessObject "Disciplinaire Maatregel" (inside E3)
E13. BusinessObject "Verzuim" (inside E3)
E14. BusinessObject "Individueel Keuzebudget" (inside E3)
E15. BusinessObject "Verlof" (inside E3)
E16. BusinessObject "Werknemer" (inside E3)
E17. BusinessObject "Declaratie" (inside E3)
E18. BusinessObject "Relatie" (inside E3)
E19. BusinessObject "Beoordeling" (inside E3)
E20. BusinessObject "Geweldsincident" (inside E3)
E21. BusinessObject "Onderwijsinstituut" (inside E3)
E22. BusinessObject "Opleiding" (inside E3)
E23. BusinessObject "Rol" (inside E3)
E24. BusinessObject "NatuurlijkPersoon"
E25. BusinessObject "NietNatuurlijkPersoon"
E26. BusinessObject "OrganisatorischeEenheid"
E27. BusinessObject "Medewerker"
E28. BusinessObject "VestigingVanZaakbehandelendeOrganisatie"

Relationships:
R1. Association with isDirected=true from E5 to E6 "onderdeel van"
R2. Association with isDirected=true from E8 to E5 "vacature bij functie"
R3. Association with isDirected=true from E11 to E28 "is op vestiging"
R4. Association with isDirected=true from E11 to E26 "onderdeel van afdeling"
R5. Association with isDirected=true from E11 to E5 "dienstverband conform functie"
R6. Association with isDirected=true from E10 to E5 "functie van formatieplaats"
R7. Association with isDirected=true from E10 to E11 "toegewezen aan"
R8. Association with isDirected=true from E7 to E8 "op vacature"
R9. Association with isDirected=true from E9 to E16 "doet sollicitatiegesprek"
R10. Association with isDirected=true from E9 to E4 "kandidaat"
R11. Association with isDirected=true from E9 to E7 "in kader van"
R12. Association with isDirected=true from E4 to E7 "solliciteert op functie"
R13. Specialization from E4 to E24
R14. Association with isDirected=true from E16 to E12 "heeft maatregel"
R15. Specialization from E16 to E27
R16. Association with isDirected=true from E16 to E19 "Beoordeelt door"
R17. Association with isDirected=true from E16 to E23 "heeft"
R18. Association with isDirected=true from E16 to E19 "beoordeling van"
R19. Association with isDirected=true from E16 to E15 "heeft verlof"
R20. Association with isDirected=true from E16 to E7 "solliciteert"
R21. Association with isDirected=true from E16 to E22 "heeft genoten"
R22. Association with isDirected=true from E16 to E20 "heeft ondergaan"
R23. Association with isDirected=true from E16 to E13 "heeft verzuim"
R24. Association with isDirected=true from E16 to E11 "medewerker heeft dienstverband"
R25. Association with isDirected=true from E16 to E17 "dient in"
R26. Association with isDirected=true from E16 to E18 "is partner van"
R27. Association with isDirected=true from E22 to E21 "wordt gegeven door"
R28. Association with isDirected=true from E23 to E26 "hoort bij"
R29. Specialization from E18 to E24
R30. Association with isDirected=true from E18 to E16 "is kind van"
R31. Association with isDirected=true from E14 to E16 "heeft individueel keuzebudget"
R32. Specialization from E21 to E25
R33. Association with isDirected=true from E2 to E5 "uitgevoerd door"
R34. Association with isDirected=true from E1 to E5 "uitgevoerd door"
