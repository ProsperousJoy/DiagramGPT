Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 10 hubungan.
Judul: 5. Moment of Transition

Elemen:
E1. TechnologyService "Ingress"
E2. ApplicationComponent "existing application"
E3. ApplicationComponent "migration system"
E4. ApplicationComponent "migrated application"
E5. ApplicationService "retrieve schema" (di dalam E4)
E6. ApplicationService "finish" (di dalam E3)
E7. DataObject "existing schema"
E8. DataObject "migration schema"
E9. DataObject "new schema"
E10. DataObject "migration data set"
E11. DataObject "existing data set" (di dalam E10)
E12. DataObject "new data set" (di dalam E10)

Hubungan:
R1. Access dengan accessType=ReadWrite dari E2 ke E11
R2. Access dengan accessType=Read dari E5 ke E7
R3. Access dengan accessType=ReadWrite dari E3 ke E10
R4. Aggregation dari E5 ke E5
R5. Aggregation dari E5 ke E5
R6. Access dengan accessType=Read dari E5 ke E8
R7. Access dengan accessType=Write dari E6 ke E10
R8. Access dengan accessType=ReadWrite dari E4 ke E12
R9. Access dengan accessType=Read dari E5 ke E9
R10. Flow dari E1 ke E3
