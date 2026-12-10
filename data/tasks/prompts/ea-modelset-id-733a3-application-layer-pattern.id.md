Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 8 elemen dan 7 hubungan.
Judul: Application_Layer_Pattern

Elemen:
E1. Label (tanpa label)
E2. ApplicationService "Application Service"
E3. Label "Updated: 2021-04-28"
E4. DataObject "Data Object"
E5. ApplicationFunction "Application Function"
E6. ApplicationInterface "Application Interface"
E7. Label "Phase 1: Application Component, Application Function, Application Interface Phase 2: add Data Object Phase 3: add Application Service Phase 4: more other Application Layer notation"
E8. ApplicationComponent "Application Component 1"

Hubungan:
R1. Assignment dari E8 ke E5
R2. Composition dari E8 ke E6
R3. Realization dari E5 ke E2
R4. Access dengan accessType=Write dari E5 ke E4
R5. Serving dari E6 ke E8
R6. Serving dari E2 ke E5
R7. Access dengan accessType=Write dari E2 ke E4
