Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 8 elemen dan 3 hubungan.
Judul: Application Structure View

Elemen:
E1. ApplicationComponent "Home & Away Policy Administration"
E2. ApplicationComponent "Customer Data Access" (di dalam E1)
E3. DataObject "Customer File Data"
E4. ApplicationComponent "Risk Assessment" (di dalam E1)
E5. ApplicationComponent "Claim Data Management" (di dalam E1)
E6. DataObject "Damage Claim Data"
E7. ApplicationComponent "Policy Data Management" (di dalam E1)
E8. DataObject "Insurance Policy Data"

Hubungan:
R1. Access dengan accessType=Write dari E5 ke E6
R2. Access dengan accessType=Write dari E7 ke E8
R3. Access dengan accessType=Write dari E2 ke E3
