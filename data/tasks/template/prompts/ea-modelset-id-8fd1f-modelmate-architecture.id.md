Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 15 elemen dan 12 hubungan.
Judul: ModelMate Architecture

Elemen:
E1. Container "ModelMate API"
E2. ApplicationService "ModelMate .NET Entity Discovery"
E3. ApplicationInterface "ModelMate API" (di dalam E1)
E4. ApplicationInterface "ModelMate EEF Exporter API" (di dalam E1)
E5. ApplicationService "ModelMate Entity Manager" (di dalam E1)
E6. ApplicationService "ModelMate EFF Exporter" (di dalam E1)
E7. DataObject "ArchiMate Model Exchange File Format (EFF) File"
E8. Artifact ".NET Application"
E9. Container "ModelMate DAL"
E10. Container "ModelMate Repository"
E11. ApplicationComponent "ModelMate Library"
E12. DataObject "ModelMate SQL Server Repository" (di dalam E10)
E13. DataObject "ModelMate Entity Model" (di dalam E9)
E14. TechnologyFunction "SQL Server Database Engine" (di dalam E10)
E15. SystemSoftware "SQL Server" (di dalam E10)

Hubungan:
R1. Serving dari E5 ke E3
R2. Serving dari E6 ke E4
R3. Access dengan accessType=Write dari E6 ke E7 "AMEFF"
R4. Serving dari E3 ke E2
R5. Serving dari E3 ke E6
R6. Aggregation dari E12 ke E13
R7. Access dengan accessType=Write dari E14 ke E12
R8. Serving dari E14 ke E11
R9. Serving dari E15 ke E14
R10. Association dari E13 ke E11
R11. Serving dari E11 ke E5
R12. Association dari E2 ke E8 "Scans"
