Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 20 elements and 20 relationships.
Title: Toelichting logging - technisch, audit en verwerkingen

Elements:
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

Relationships:
R1. Composition from E7 to E2 "Verplicht"
R2. Realization from E7 to E1
R3. Realization from E7 to E6 "Verplicht"
R4. Realization from E7 to E11
R5. Aggregation from E11 to E14
R6. Aggregation from E11 to E15
R7. Aggregation from E11 to E16
R8. Aggregation from E11 to E17
R9. Assignment from E2 to E1
R10. Realization from E2 to E6
R11. Aggregation from E4 to E12
R12. Aggregation from E4 to E11
R13. Aggregation from E8 to E11
R14. Aggregation from E9 to E13
R15. Aggregation from E5 to E9
R16. Realization from E10 to E13
R17. Aggregation from E12 to E19
R18. Aggregation from E12 to E18
R19. Aggregation from E12 to E20
R20. Aggregation from E3 to E8
