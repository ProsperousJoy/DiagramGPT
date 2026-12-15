Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 29 elements and 29 relationships.
Title: Component Model: Cloud Native Applications Layers with Mobile, Workflow, Rules

Elements:
E1. Container "Traditional Web Application"
E2. Container "CaaS Application"
E3. ApplicationComponent "Presentation" (inside E1)
E4. ApplicationComponent "Presentation Web Application"
E5. ApplicationComponent "Presentation Mobile Application" (inside E2)
E6. ApplicationComponent "3rd Party Application" (inside E2)
E7. ApplicationComponent "Process Managers" (inside E1)
E8. Label "Web, Mobile and 3rd Party uses similar connectivity." (inside E2)
E9. ApplicationComponent "Asynchronous Business Logic" (inside E2)
E10. ApplicationComponent "Application Services" (inside E2)
E11. ApplicationComponent "Application Services" (inside E1)
E12. ApplicationComponent "Queue Manager"
E13. ApplicationComponent "Big Data Processing" (inside E2)
E14. ApplicationComponent "Persistence Schema" (inside E2)
E15. ApplicationComponent "Application Integration Manager" (inside E2)
E16. ApplicationComponent "Session Manager" (inside E2)
E17. ApplicationComponent "Caching Manager" (inside E2)
E18. ApplicationComponent "Technical Managers" (inside E1)
E19. ApplicationComponent "Business Rules Engine" (inside E2)
E20. ApplicationComponent "Workflow" (inside E2)
E21. TechnologyFunction "Middleware" (inside E1)
E22. TechnologyFunction "Queue Manager"
E23. TechnologyFunction "NoSQL DB" (inside E2)
E24. TechnologyFunction "SQL DB" (inside E2)
E25. TechnologyFunction "Application Server" (inside E2)
E26. TechnologyFunction "Data Grid" (inside E2)
E27. TechnologyFunction "Business Rules Engine" (inside E2)
E28. TechnologyFunction "Integration Bus" (inside E2)
E29. TechnologyFunction "Business Process Manager" (inside E2)

Relationships:
R1. Serving from E18 to E11
R2. Serving from E21 to E18
R3. Serving from E11 to E7
R4. Serving from E7 to E3
R5. Line from E5 to E8
R6. Line from E6 to E8
R7. Serving from E20 to E4
R8. Serving from E28 to E15
R9. Serving from E23 to E14
R10. Serving from E29 to E20
R11. Serving from E27 to E19
R12. Serving from E14 to E9
R13. Serving from E14 to E10
R14. Serving from E16 to E4
R15. Serving from E19 to E4
R16. Serving from E15 to E10
R17. Serving from E15 to E4
R18. Serving from E26 to E17
R19. Serving from E25 to E16
R20. Serving from E17 to E4
R21. Serving from E24 to E14
R22. Serving from E13 to E9
R23. Serving from E13 to E10
R24. Serving from E10 to E4
R25. Serving from E9 to E10
R26. Serving from E9 to E4
R27. Line from E4 to E8
R28. Serving from E12 to E9
R29. Serving from E22 to E12
