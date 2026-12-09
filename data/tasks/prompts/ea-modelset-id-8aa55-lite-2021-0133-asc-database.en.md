Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 43 elements and 7 relationships.
Title: Lite-2021-0133 ASC Database

Elements:
E1. Label "Lite Project: Lite-2021-0133 ASC Database"
E2. Value "Collect Information Centrally (Value)"
E3. BusinessFunction "Accessibility Standards Canada (ASC) (Business Function)"
E4. BusinessProcess "Communicate With Stakeholders (Process)"
E5. Assessment "Lack of Repository (Assessment)"
E6. Value "Perform Data Analysis (Value)"
E7. Constraint "Solutions Must Be Accessible (Constraint)"
E8. Constraint "High Color Contrast (Constraint)" (inside E7)
E9. Constraint "Web-Based UI (Constraint)" (inside E7)
E10. Value "Share Information With Stakeholders (Value)"
E11. Value "Integrate With Enterprise Solutions (Value)"
E12. Gap "Unmanaged Data (Gap)"
E13. Constraint "Screen Readable (Constraint)" (inside E7)
E14. Constraint "Customizable UI (Constraint)" (inside E7)
E15. Stakeholder "ASC Stakeholders (Stakeholder)"
E16. Gap "Ineffiicient Work Processes (Gap)"
E17. BusinessCollaboration "ASC Partners (Collaboration)"
E18. Principle "Cloud First (SaaS) (Principle)"
E19. Constraint "Speech-To-Text Integration (Constraint)" (inside E7)
E20. Constraint "Text (.txt) Data Export Function (Constraint)" (inside E7)
E21. Gap "Stakeholder Information Provisioning (Gap)"
E22. BusinessRole "Solution Administrator (Business Role)"
E23. BusinessRole "Solution User (Business Role)"
E24. Constraint "Ability To Zoom (Constraint)" (inside E7)
E25. Requirement "Track Unmanaged Data (Requirement)"
E26. Requirement "Create Custom Queries (Requirement)"
E27. ApplicationFunction "Stakeholder Database (Contact Information) and Email Function (Application Function)"
E28. ApplicationFunction "Survey Creation and Responses (Application Function)"
E29. ApplicationFunction "Data Categorization (Application Function)" (inside E27)
E30. ApplicationFunction "Role-Based Access Control (RBAC) (Application Function)" (inside E27)
E31. ApplicationFunction "Survey Management (Application Function)" (inside E28)
E32. Requirement "Multiple User Congruency (Requirement)"
E33. Requirement "Data Import Variation Support (Requirement)"
E34. ApplicationProcess "Solution Processes (Application Process)"
E35. ApplicationProcess "Welcome Screen (Application Process)" (inside E34)
E36. ApplicationProcess "Contact Card Details (Application Process)" (inside E34)
E37. DataObject "Drupal-Sourced Data (Data Object)"
E38. Capability "Stakeholder Management (Capability)"
E39. SystemSoftware "Newsletter Apps (System Software)"
E40. ApplicationProcess "Stakeholder Database Navigation (Application Process)" (inside E34)
E41. ApplicationProcess "Log-In (Application Process)" (inside E34)
E42. ApplicationProcess "Navigation Bar (Application Process)" (inside E34)
E43. SystemSoftware "Microsoft Dynamics 365 (System Software)"

Relationships:
R1. Serving from E4 to E3
R2. Flow from E4 to E17
R3. Association from E15 to E4
R4. Triggering from E41 to E35
R5. Triggering from E35 to E42
R6. Triggering from E42 to E40
R7. Triggering from E40 to E36
