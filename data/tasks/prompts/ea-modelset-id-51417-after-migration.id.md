Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 5 elemen dan 3 hubungan.
Judul: After migration

Elemen:
E1. TechnologyService "Ingress"
E2. ApplicationComponent "migrated application"
E3. ApplicationService "retrieve schema" (di dalam E2)
E4. DataObject "new data set"
E5. DataObject "new schema"

Hubungan:
R1. Access dengan accessType=ReadWrite dari E2 ke E4
R2. Access dengan accessType=Read dari E3 ke E5
R3. Flow dari E1 ke E2
