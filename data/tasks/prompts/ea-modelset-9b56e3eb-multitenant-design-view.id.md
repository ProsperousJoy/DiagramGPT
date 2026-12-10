Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 7 elemen dan 6 hubungan.
Judul: MultiTenant Design View

Elemen:
E1. DataObject "tenant"
E2. DataObject "boolean_gate"
E3. DataObject "subscription"
E4. DataObject "configuration"
E5. DataObject "gate"
E6. DataObject "group_gate"
E7. DataObject "feature"

Hubungan:
R1. Composition dari E3 ke E1
R2. Composition dari E3 ke E7
R3. Composition dari E3 ke E5
R4. Composition dari E4 ke E3
R5. Specialization dari E6 ke E5
R6. Specialization dari E2 ke E5
