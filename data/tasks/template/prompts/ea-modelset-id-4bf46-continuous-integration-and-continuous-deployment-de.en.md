Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 28 elements and 22 relationships.
Title: Continuous Integration and Continuous Deployment (DevSecOps) Detail on OpenShift with Jenkins

Elements:
E1. Container "Requirements"
E2. Container "Development and Build"
E3. Container "User Acceptance Test Environment"
E4. Container "Staging Environment"
E5. Container "Production Environment"
E6. Label "Static Code Anaysis and Unit Testing JUnit, Sonarqube, Selenium" (inside E2)
E7. Label "Issue and Project Tracking JIRA" (inside E2)
E8. Label "Software Source Control GOGS" (inside E2)
E9. Label "Software Component Management Sonatype Nexus Binary Security Scanning BlackDuck" (inside E2)
E10. BusinessActor "Analyst" (inside E1)
E11. Requirement "Requirements Documentation" (inside E2)
E12. Container "Pipeline Orchestration (Jenkins)"
E13. BusinessActor "Developer" (inside E12)
E14. SystemSoftware "Code Repository" (inside E12)
E15. TechnologyProcess "Code Build" (inside E12)
E16. SystemSoftware "Binary Repository" (inside E12)
E17. TechnologyProcess "Application Deploy" (inside E12)
E18. TechnologyProcess "Release Workflow" (inside E12)
E19. Container "Container LifeCycle (Red Hat OpenShift)"
E20. BusinessActor "Operations" (inside E19)
E21. Grouping "Container Image" (inside E19)
E22. ApplicationComponent "Source Code or Binary" (inside E21)
E23. SystemSoftware "Container Image Repository" (inside E19)
E24. Node "Red Hat OpenShift" (inside E19)
E25. ApplicationComponent "Runtime and Frameworks" (inside E21)
E26. Label "Registry Security Scanning Red Hat Quay" (inside E19)
E27. ApplicationComponent "Operating System" (inside E21)
E28. Label "Integration and Business Scenario Testing Cucumber" (inside E19)

Relationships:
R1. Influence from E10 to E11 "Creates"
R2. Line from E7 to E11
R3. Line from E8 to E14
R4. Line from E6 to E15
R5. Line from E9 to E16
R6. Flow from E23 to E17
R7. Line from E23 to E26
R8. Flow from E23 to E21 "Builds"
R9. Flow from E20 to E23 "Curates"
R10. Line from E24 to E28
R11. Line from E24 to E28
R12. Flow from E21 to E23 "Pushes"
R13. Flow from E16 to E22 "Contributes"
R14. Flow from E14 to E15 "Compiles"
R15. Flow from E14 to E22 "Contributes"
R16. Flow from E15 to E16 "Uploads"
R17. Flow from E13 to E14 "Commits"
R18. Flow from E17 to E17
R19. Flow from E17 to E24
R20. Flow from E17 to E18
R21. Flow from E17 to E24
R22. Flow from E18 to E24
