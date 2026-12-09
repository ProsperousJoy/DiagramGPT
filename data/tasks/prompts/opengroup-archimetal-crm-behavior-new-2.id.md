Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 6 elemen dan 5 hubungan.
Judul: CRM behavior_new_2

Elemen:
E1. ApplicationService "Customer credit analysis service"
E2. ApplicationComponent "CRM system"
E3. ApplicationInteraction "Assess customer risk"
E4. ApplicationComponent "Financial application HQ"
E5. ApplicationComponent "Customer data component"
E6. ApplicationCollaboration "Customer risk assessment"

Hubungan:
R1. Realization dari E3 ke E1
R2. Assignment dari E6 ke E3
R3. Association dari E6 ke E4
R4. Association dari E5 ke E6
R5. Composition dari E2 ke E5
