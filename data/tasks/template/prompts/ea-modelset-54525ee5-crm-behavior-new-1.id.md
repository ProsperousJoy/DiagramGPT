Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 6 elemen dan 6 hubungan.
Judul: CRM behavior_new_1

Elemen:
E1. ApplicationService "Contract creation service"
E2. ApplicationInteraction "Create customer contract"
E3. ApplicationComponent "Customer data component"
E4. ApplicationComponent "Contracts component"
E5. ApplicationCollaboration "Customer contract"
E6. ApplicationComponent "CRM system"

Hubungan:
R1. Realization dari E2 ke E1
R2. Assignment dari E5 ke E2
R3. Association dari E3 ke E5
R4. Composition dari E6 ke E3
R5. Composition dari E6 ke E4
R6. Association dari E4 ke E5
