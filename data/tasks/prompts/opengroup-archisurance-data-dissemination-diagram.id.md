Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 9 hubungan.
Judul: Data Dissemination Diagram

Elemen:
E1. BusinessObject "Customer Record"
E2. BusinessObject "Insurance File"
E3. BusinessObject "Claim"
E4. BusinessObject "Insurance Policy"
E5. ApplicationComponent "Home & Away Policy Administration"
E6. DataObject "Claim Data"
E7. ApplicationFunction "Customer Data Access" (di dalam E5)
E8. ApplicationFunction "Policy Data Management" (di dalam E5)
E9. DataObject "Customer Data"
E10. DataObject "Policy Data"

Hubungan:
R1. Realization dari E10 ke E4
R2. Realization dari E6 ke E3
R3. Composition dari E2 ke E3
R4. Composition dari E2 ke E4
R5. Aggregation dari E1 ke E2
R6. Access dengan accessType=Write dari E7 ke E9
R7. Access dengan accessType=Write dari E8 ke E6
R8. Access dengan accessType=Write dari E8 ke E10
R9. Realization dari E9 ke E1
