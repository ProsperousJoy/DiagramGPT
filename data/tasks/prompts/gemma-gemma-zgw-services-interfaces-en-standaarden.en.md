Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 26 elements and 35 relationships.
Title: ZGW services, interfaces en standaarden

Elements:
E1. ApplicationInterface "Documenten API"
E2. ApplicationService "Zaakgericht werken"
E3. ApplicationService "Toegangsbeveiliging"
E4. ApplicationInterface "Autorisaties API"
E5. Constraint "Documenten API-standaard"
E6. Constraint "Autorisaties API-standaard"
E7. ApplicationInterface "Catalogi API"
E8. Constraint "Catalogi API-standaard"
E9. ApplicationService "Notificering"
E10. ApplicationInterface "Notificaties API (aanbieden, routeren, abonneren)"
E11. Constraint "Notificaties API-standaard (aanbieden, routeren, abonneren)"
E12. ApplicationInterface "Besluiten API"
E13. Constraint "Besluiten API-standaard"
E14. ApplicationInterface "Notificaties API (ontvangen)"
E15. Constraint "Notificaties API-standaard (ontvangen)"
E16. ApplicationInterface "Zaken API"
E17. Constraint "Zaken API-standaard"
E18. Grouping "Zaakgericht werken API-standaarden - standaardversies in ontwikkeling"
E19. ApplicationInterface "Contactmomenten API"
E20. ApplicationInterface "Verzoeken API" (inside E18)
E21. Constraint "Contactmomenten API-standaard"
E22. Constraint "Verzoeken API-standaard" (inside E18)
E23. ApplicationInterface "Selectielijst API"
E24. ApplicationInterface "Klanten API" (inside E18)
E25. Constraint "Selectielijst API-standaard"
E26. Constraint "Klanten API-standaard" (inside E18)

Relationships:
R1. Realization from E20 to E22
R2. Assignment from E20 to E2
R3. Realization from E24 to E26
R4. Assignment from E24 to E2
R5. Realization from E2 to E26
R6. Realization from E2 to E22
R7. Realization from E2 to E25
R8. Realization from E2 to E13
R9. Realization from E2 to E17
R10. Realization from E2 to E21
R11. Realization from E2 to E8
R12. Realization from E2 to E5
R13. Realization from E7 to E8
R14. Assignment from E7 to E2
R15. Realization from E23 to E25
R16. Assignment from E23 to E2
R17. Realization from E10 to E11
R18. Assignment from E10 to E9
R19. Realization from E12 to E13
R20. Assignment from E12 to E2
R21. Realization from E1 to E5
R22. Assignment from E1 to E2
R23. Realization from E14 to E15
R24. Assignment from E14 to E9
R25. Realization from E16 to E17
R26. Assignment from E16 to E2
R27. Realization from E19 to E21
R28. Assignment from E19 to E2
R29. Realization from E4 to E6
R30. Assignment from E4 to E3
R31. Serving from E3 to E2
R32. Realization from E3 to E6
R33. Serving from E9 to E2
R34. Realization from E9 to E15
R35. Realization from E9 to E11
