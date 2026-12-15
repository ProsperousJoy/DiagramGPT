Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 30 elements and 22 relationships.
Title: Highlevel viewpoint

Elements:
E1. Container "Legal view"
E2. Grouping "Legal Functional Content" (inside E1)
E3. BusinessObject "Legal Act" (inside E2)
E4. BusinessObject "Shared Legal Framework" (inside E1)
E5. CourseOfAction "Public Policy" (inside E2)
E6. Container "Organisational view"
E7. Grouping "Organisational Functional Content" (inside E6)
E8. BusinessCollaboration "Digital Public Service Delivery Model" (inside E7)
E9. BusinessObject "Shared Governance Framework" (inside E6)
E10. BusinessInterface "Digital Public Service Delivery" (inside E7)
E11. Capability "Digital Business Capability" (inside E7)
E12. BusinessObject "Information" (inside E7)
E13. BusinessService "Digital Public Service" (inside E7)
E14. Container "Technical view - application"
E15. Container "Semantic view"
E16. Grouping "Semantic Functional Component content" (inside E15)
E17. Grouping "Technical Application Functional content" (inside E14)
E18. Representation "Representation" (inside E16)
E19. DataObject "Ontology" (inside E16)
E20. ApplicationComponent "Interoperable Digital Solution" (inside E17)
E21. DataObject "Data" (inside E18)
E22. Grouping "Application Presentation and Access Enablers" (inside E20)
E23. ApplicationInterface "Human Interface" (inside E22)
E24. ApplicationInterface "Machine to Machine Interface" (inside E22)
E25. ApplicationService "Digital Solution Service" (inside E20)
E26. DataObject "Shared Knowledge Base" (inside E15)
E27. ApplicationComponent "Shared Platform" (inside E17)
E28. ApplicationComponent "Digital Solution Component" (inside E20)
E29. Container "Technical view - infrastructure"
E30. TechnologyService "Computing Hosting, Networking, and Data Hosting Infrastructure" (inside E29)

Relationships:
R1. Composition from E20 to E27
R2. Aggregation from E20 to E20
R3. Assignment from E23 to E25
R4. Assignment from E24 to E25
R5. Access with accessType=Write from E25 to E26
R6. Realization from E28 to E25
R7. Aggregation from E26 to E16
R8. Association from E16 to E12
R9. Serving from E30 to E28
R10. Aggregation from E9 to E7
R11. Serving from E10 to E8
R12. Assignment from E10 to E13
R13. Realization from E13 to E11
R14. Access with accessType=Write from E13 to E12
R15. Aggregation from E13 to E13
R16. Realization from E13 to E5
R17. Aggregation from E12 to E12
R18. Realization from E3 to E5
R19. Aggregation from E4 to E2
R20. Influence from E4 to E7
R21. Influence from E4 to E16
R22. Influence from E4 to E17
