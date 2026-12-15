Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 11 hubungan.
Judul: Capability-Process-Application-Actor-Information

Elemen:
E1. Label (tanpa label)
E2. Label (tanpa label)
E3. ValueStream "Customer Journey"
E4. Capability "Business Capability 1"
E5. BusinessActor "People"
E6. BusinessProcess "Business Process"
E7. ApplicationComponent "Application Component 1"
E8. ApplicationService "Application Service"
E9. Product "Product"
E10. DataObject "Information Entity"

Hubungan:
R1. Serving dari E4 ke E3
R2. Realization dari E6 ke E4
R3. Access dengan accessType=Write dari E6 ke E10
R4. Assignment dari E5 ke E6
R5. Realization dari E5 ke E4
R6. Access dengan accessType=Write dari E5 ke E10
R7. Realization dari E7 ke E6
R8. Access dengan accessType=Write dari E7 ke E10
R9. Realization dari E7 ke E4
R10. Realization dari E9 ke E4
R11. Aggregation dari E9 ke E8
