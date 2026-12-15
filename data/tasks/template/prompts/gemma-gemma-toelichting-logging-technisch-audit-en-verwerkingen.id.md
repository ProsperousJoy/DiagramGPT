Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 20 elemen dan 20 hubungan.
Judul: Toelichting logging - technisch, audit en verwerkingen

Elemen:
E1. ApplicationService "Logging en ontsluiting van verwerkingen"
E2. ApplicationInterface "Verwerkingenlogging API"
E3. Grouping "Privacy en informatiebeveiliging"
E4. Grouping "Gedeelde generieke applicatieservices"
E5. Grouping "Infrastructurele applicatieservices (eerste aanzet)"
E6. Constraint "Verwerkingenlogging API-standaard"
E7. ApplicationComponent "Verwerkingenloggingcomponent"
E8. ApplicationService "Privacy"
E9. ApplicationService "Monitoring en logging"
E10. ApplicationComponent "Technische logging component"
E11. ApplicationService "Registreren en delen van AVG logging"
E12. ApplicationService "Registreren en delen van auditlogging"
E13. ApplicationService "Registreren en delen technische logging"
E14. ApplicationService "Loggen verwerkingenlogging"
E15. ApplicationService "Opvragen verwerkingenlogging"
E16. ApplicationService "Wijzigen verwerkingenlogging"
E17. ApplicationService "Verwijderen verwerkingenlogging"
E18. ApplicationService "Registreren loggegevens"
E19. ApplicationService "Configureren van loggingbronnen"
E20. ApplicationService "Delen loggegevens"

Hubungan:
R1. Composition dari E7 ke E2 "Verplicht"
R2. Realization dari E7 ke E1
R3. Realization dari E7 ke E6 "Verplicht"
R4. Realization dari E7 ke E11
R5. Aggregation dari E11 ke E14
R6. Aggregation dari E11 ke E15
R7. Aggregation dari E11 ke E16
R8. Aggregation dari E11 ke E17
R9. Assignment dari E2 ke E1
R10. Realization dari E2 ke E6
R11. Aggregation dari E4 ke E12
R12. Aggregation dari E4 ke E11
R13. Aggregation dari E8 ke E11
R14. Aggregation dari E9 ke E13
R15. Aggregation dari E5 ke E9
R16. Realization dari E10 ke E13
R17. Aggregation dari E12 ke E19
R18. Aggregation dari E12 ke E18
R19. Aggregation dari E12 ke E20
R20. Aggregation dari E3 ke E8
