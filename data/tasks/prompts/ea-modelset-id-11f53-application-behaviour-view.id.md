Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 7 hubungan.
Judul: Application Behaviour View

Elemen:
E1. ApplicationService "Policy Creation Service"
E2. ApplicationComponent "Home & Away Policy Administration"
E3. ApplicationFunction "Policy Creation" (di dalam E2)
E4. ApplicationFunction "Calculate Risk" (di dalam E3)
E5. ApplicationFunction "Calculate Premium" (di dalam E3)
E6. ApplicationFunction "Create Policy" (di dalam E3)
E7. ApplicationFunction "Store Policy" (di dalam E3)
E8. DataObject "Insurance Request Data"
E9. DataObject "Insurance Policy Data"
E10. DataObject "Customer File Data"

Hubungan:
R1. Realization dari E2 ke E1
R2. Access dengan accessType=Write dari E7 ke E10
R3. Triggering dari E4 ke E5
R4. Access dengan accessType=Read dari E4 ke E8
R5. Triggering dari E5 ke E6
R6. Triggering dari E6 ke E7
R7. Access dengan accessType=Write dari E6 ke E9
