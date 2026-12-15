Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 28 elemen dan 22 hubungan.
Judul: Continuous Integration and Continuous Deployment (DevSecOps) Detail on OpenShift with Jenkins

Elemen:
E1. Container "Requirements"
E2. Container "Development and Build"
E3. Container "User Acceptance Test Environment"
E4. Container "Staging Environment"
E5. Container "Production Environment"
E6. Label "Static Code Anaysis and Unit Testing JUnit, Sonarqube, Selenium" (di dalam E2)
E7. Label "Issue and Project Tracking JIRA" (di dalam E2)
E8. Label "Software Source Control GOGS" (di dalam E2)
E9. Label "Software Component Management Sonatype Nexus Binary Security Scanning BlackDuck" (di dalam E2)
E10. BusinessActor "Analyst" (di dalam E1)
E11. Requirement "Requirements Documentation" (di dalam E2)
E12. Container "Pipeline Orchestration (Jenkins)"
E13. BusinessActor "Developer" (di dalam E12)
E14. SystemSoftware "Code Repository" (di dalam E12)
E15. TechnologyProcess "Code Build" (di dalam E12)
E16. SystemSoftware "Binary Repository" (di dalam E12)
E17. TechnologyProcess "Application Deploy" (di dalam E12)
E18. TechnologyProcess "Release Workflow" (di dalam E12)
E19. Container "Container LifeCycle (Red Hat OpenShift)"
E20. BusinessActor "Operations" (di dalam E19)
E21. Grouping "Container Image" (di dalam E19)
E22. ApplicationComponent "Source Code or Binary" (di dalam E21)
E23. SystemSoftware "Container Image Repository" (di dalam E19)
E24. Node "Red Hat OpenShift" (di dalam E19)
E25. ApplicationComponent "Runtime and Frameworks" (di dalam E21)
E26. Label "Registry Security Scanning Red Hat Quay" (di dalam E19)
E27. ApplicationComponent "Operating System" (di dalam E21)
E28. Label "Integration and Business Scenario Testing Cucumber" (di dalam E19)

Hubungan:
R1. Influence dari E10 ke E11 "Creates"
R2. Line dari E7 ke E11
R3. Line dari E8 ke E14
R4. Line dari E6 ke E15
R5. Line dari E9 ke E16
R6. Flow dari E23 ke E17
R7. Line dari E23 ke E26
R8. Flow dari E23 ke E21 "Builds"
R9. Flow dari E20 ke E23 "Curates"
R10. Line dari E24 ke E28
R11. Line dari E24 ke E28
R12. Flow dari E21 ke E23 "Pushes"
R13. Flow dari E16 ke E22 "Contributes"
R14. Flow dari E14 ke E15 "Compiles"
R15. Flow dari E14 ke E22 "Contributes"
R16. Flow dari E15 ke E16 "Uploads"
R17. Flow dari E13 ke E14 "Commits"
R18. Flow dari E17 ke E17
R19. Flow dari E17 ke E24
R20. Flow dari E17 ke E18
R21. Flow dari E17 ke E24
R22. Flow dari E18 ke E24
