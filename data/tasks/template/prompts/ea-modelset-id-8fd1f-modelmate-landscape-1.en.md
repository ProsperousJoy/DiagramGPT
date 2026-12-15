Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 27 elements and 4 relationships.
Title: ModelMate Landscape 1

Elements:
E1. Container "Ingestion"
E2. Container "Pure Modeling & Layout"
E3. Container "Program & Project Mgmt"
E4. Container "Operations Management"
E5. Container "Modeling, Layout & Visualization"
E6. Container "Custom Mobile & Web Apps"
E7. Container "Data Science"
E8. Container "Continuous Transformation Framework"
E9. BusinessProcess "1. Listen & Learn" (inside E8)
E10. BusinessProcess "2. Knowledge > New Designs" (inside E8)
E11. BusinessProcess "3. Plan & Act" (inside E8)
E12. BusinessProcess "4. Transformative Change > New Outcomes" (inside E8)
E13. BusinessProcess "..." (inside E8)
E14. Container "ModelMate Open Hybrid Repository (MOHR)"
E15. Artifact "ArchiMate Exchange File Format" (inside E14)
E16. TechnologyInterface "OData/XML" (inside E14)
E17. SystemSoftware "C#" (inside E14)
E18. TechnologyInterface "SQL SPROC" (inside E14)
E19. SystemSoftware "Python" (inside E14)
E20. SystemSoftware "R for Statistical Analysis" (inside E14)
E21. SystemSoftware "Cypher Graph Language" (inside E14)
E22. TechnologyInterface "ModelMate API" (inside E14)
E23. TechnologyInterface "Neo4j API" (inside E14)
E24. TechnologyFunction "ModelMate Entity Manager" (inside E14)
E25. TechnologyFunction "Neo4j Graph Model" (inside E14)
E26. SystemSoftware "Microsoft SQL Server" (inside E14)
E27. SystemSoftware "Neo4j Graph Database Server" (inside E14)

Relationships:
R1. Flow from E10 to E11
R2. Flow from E9 to E10
R3. Flow from E12 to E13
R4. Flow from E11 to E12
