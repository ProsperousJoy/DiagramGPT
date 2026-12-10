Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 12 relationships.
Title: ModelMate Architecture

Elements:
E1. Container "ModelMate API"
E2. ApplicationService "ModelMate .NET Entity Discovery"
E3. ApplicationInterface "ModelMate API" (inside E1)
E4. ApplicationInterface "ModelMate EEF Exporter API" (inside E1)
E5. ApplicationService "ModelMate Entity Manager" (inside E1)
E6. ApplicationService "ModelMate EFF Exporter" (inside E1)
E7. DataObject "ArchiMate Model Exchange File Format (EFF) File"
E8. Artifact ".NET Application"
E9. Container "ModelMate DAL"
E10. Container "ModelMate Repository"
E11. ApplicationComponent "ModelMate Library"
E12. DataObject "ModelMate SQL Server Repository" (inside E10)
E13. DataObject "ModelMate Entity Model" (inside E9)
E14. TechnologyFunction "SQL Server Database Engine" (inside E10)
E15. SystemSoftware "SQL Server" (inside E10)

Relationships:
R1. Serving from E5 to E3
R2. Serving from E6 to E4
R3. Access with accessType=Write from E6 to E7 "AMEFF"
R4. Serving from E3 to E2
R5. Serving from E3 to E6
R6. Aggregation from E12 to E13
R7. Access with accessType=Write from E14 to E12
R8. Serving from E14 to E11
R9. Serving from E15 to E14
R10. Association from E13 to E11
R11. Serving from E11 to E5
R12. Association from E2 to E8 "Scans"
