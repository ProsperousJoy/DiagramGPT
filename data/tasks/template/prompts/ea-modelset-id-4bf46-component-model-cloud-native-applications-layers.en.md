Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 21 elements and 20 relationships.
Title: Component Model: Cloud Native Applications Layers

Elements:
E1. Container "Traditional Web Application"
E2. Container "CaaS Application"
E3. ApplicationComponent "Presentation" (inside E1)
E4. ApplicationComponent "Presentation Web Application"
E5. ApplicationComponent "Process Managers" (inside E1)
E6. ApplicationComponent "Asynchronous Business Logic"
E7. ApplicationComponent "Application Services"
E8. ApplicationComponent "Application Services" (inside E1)
E9. ApplicationComponent "Queue Manager"
E10. ApplicationComponent "Persistence Schema"
E11. ApplicationComponent "Application Integration Manager"
E12. ApplicationComponent "Session Manager"
E13. ApplicationComponent "Caching Manager"
E14. ApplicationComponent "Technical Managers" (inside E1)
E15. TechnologyFunction "Integration Bus" (inside E2)
E16. TechnologyFunction "Middleware" (inside E1)
E17. TechnologyFunction "Queue Manager"
E18. TechnologyFunction "NoSQL DB"
E19. TechnologyFunction "SQL DB"
E20. TechnologyFunction "Application Server"
E21. TechnologyFunction "Data Grid"

Relationships:
R1. Serving from E14 to E8
R2. Serving from E16 to E14
R3. Serving from E8 to E5
R4. Serving from E5 to E3
R5. Serving from E15 to E11
R6. Serving from E6 to E7
R7. Serving from E6 to E4
R8. Serving from E7 to E4
R9. Serving from E9 to E6
R10. Serving from E10 to E6
R11. Serving from E10 to E7
R12. Serving from E11 to E7
R13. Serving from E11 to E4
R14. Serving from E12 to E4
R15. Serving from E13 to E4
R16. Serving from E17 to E9
R17. Serving from E18 to E10
R18. Serving from E19 to E10
R19. Serving from E20 to E12
R20. Serving from E21 to E13
