Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 17 elemen dan 17 hubungan.
Judul: application layer

Elemen:
E1. ApplicationComponent "an app"
E2. ApplicationInterface "an interface"
E3. ApplicationInterface "another interface"
E4. ApplicationService "A service"
E5. ApplicationInteraction "expose transactions"
E6. Grouping "group"
E7. ApplicationFunction "A function"
E8. ApplicationCollaboration "Administration transactions (composition API)" (di dalam E6)
E9. ApplicationComponent "an app" (di dalam E6)
E10. ApplicationComponent "an otther app" (di dalam E6)
E11. DataObject "a Data Object read / write"
E12. DataObject "a Data Object read"
E13. DataObject "a Data Object written"
E14. ApplicationProcess "a Process"
E15. ApplicationEvent "an Event"
E16. Label "my note"
E17. ApplicationProcess "another process"

Hubungan:
R1. Realization dari E7 ke E4 "realizes"
R2. Access dengan accessType=Write dari E7 ke E13 "write"
R3. Access dengan accessType=Read dari E7 ke E12 "read"
R4. Access dengan accessType=ReadWrite dari E7 ke E11 "read/write"
R5. Line dari E16 ke E9
R6. Assignment dari E2 ke E4 "assigned to"
R7. Serving dari E2 ke E1 "serves"
R8. Triggering dari E14 ke E15 "trigger"
R9. Flow dari E14 ke E17 "flows to"
R10. Assignment dari E9 ke E7 "assigned to"
R11. Composition dari E9 ke E2 "composed of"
R12. Assignment dari E9 ke E14 "assigned to"
R13. Aggregation dari E8 ke E10
R14. Aggregation dari E8 ke E9 "aggregates"
R15. Composition dari E8 ke E3
R16. Assignment dari E8 ke E5 "assigned to"
R17. Association dari E10 ke E9 "those apps are associated"
