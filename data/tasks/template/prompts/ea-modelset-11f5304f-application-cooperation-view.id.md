Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 11 elemen dan 9 hubungan.
Judul: Application Cooperation View

Elemen:
E1. Container "Front office Applications"
E2. ApplicationComponent "Web portal" (di dalam E1)
E3. ApplicationComponent "Risk Assessment" (di dalam E1)
E4. ApplicationComponent "Call center application" (di dalam E1)
E5. ApplicationComponent "CRM System" (di dalam E1)
E6. Container (tanpa label)
E7. ApplicationComponent "Customer Data Access" (di dalam E6)
E8. ApplicationComponent "Financial Application" (di dalam E6)
E9. ApplicationComponent "Home & Away Policy Administration" (di dalam E6)
E10. ApplicationComponent "Policy Data Management" (di dalam E6)
E11. ApplicationComponent "Bank System"

Hubungan:
R1. Serving dari E11 ke E8
R2. Composition dari E9 ke E7
R3. Composition dari E9 ke E10
R4. Serving dari E8 ke E9
R5. Serving dari E7 ke E4
R6. Serving dari E7 ke E3
R7. Serving dari E4 ke E2
R8. Serving dari E5 ke E2
R9. Serving dari E3 ke E2
