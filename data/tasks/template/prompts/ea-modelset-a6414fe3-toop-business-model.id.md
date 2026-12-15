Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 17 hubungan.
Judul: toop-business-model

Elemen:
E1. BusinessActor "Administation"
E2. BusinessService "Public Service"
E3. BusinessInterface "Public Service Interface"
E4. BusinessRole "Business Role"
E5. BusinessInteraction "Business Interaction"
E6. BusinessFunction "Capability Level 1"
E7. BusinessFunction "Business Capability"
E8. BusinessObject "Business Object"
E9. ApplicationComponent "Component"
E10. ApplicationFunction "Functionality"
E11. DataObject "Data Object"
E12. ApplicationInterface "DSI Interface"
E13. ApplicationService "DSI Service"
E14. ApplicationFunction "DSI Feature"
E15. ApplicationComponent "DSI Component"
E16. DataObject "DSI Object"

Hubungan:
R1. Assignment dari E3 ke E2
R2. Serving dari E7 ke E5
R3. Access dengan accessType=ReadWrite dari E7 ke E8
R4. Assignment dari E4 ke E6
R5. Serving dari E10 ke E7
R6. Access dengan accessType=ReadWrite dari E10 ke E11
R7. Assignment dari E9 ke E10
R8. Realization dari E5 ke E2
R9. Assignment dari E1 ke E4
R10. Realization dari E11 ke E8
R11. Composition dari E15 ke E12
R12. Realization dari E15 ke E13
R13. Access dengan accessType=Write dari E15 ke E16
R14. Assignment dari E15 ke E14
R15. Assignment dari E12 ke E13
R16. Composition dari E6 ke E7
R17. Serving dari E14 ke E10
