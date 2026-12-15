Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 15 hubungan.
Judul: Policy Based Access Control details

Elemen:
E1. ApplicationComponent "Identity Provider"
E2. ApplicationService "Identity service" (di dalam E1)
E3. ApplicationComponent "Informatiesysteem A"
E4. ApplicationComponent "API Gateway"
E5. ApplicationComponent "Informatiesysteem B"
E6. BusinessActor "Gebruiker"
E7. DataObject "Registratie A"
E8. ApplicationInterface "API" (di dalam E5)
E9. ApplicationService "Policy Enforcement service" (di dalam E4)
E10. ApplicationComponent "Policy Engine"
E11. ApplicationService "Policy Access service" (di dalam E10)
E12. ApplicationService "Policy Decision service" (di dalam E10)
E13. ApplicationComponent "Informatiesysteem C"
E14. DataObject "Access Policies"
E15. DataObject "Registratie B"
E16. ApplicationService "Policy Information service" (di dalam E13)

Hubungan:
R1. Flow dari E6 ke E3 "1"
R2. Flow dari E3 ke E6 "10"
R3. Flow dari E3 ke E4 "2"
R4. Flow dari E5 ke E4 "8"
R5. Access dengan accessType=Read dari E5 ke E7
R6. Flow dari E4 ke E3 "9"
R7. Flow dari E4 ke E1 "3"
R8. Flow dari E4 ke E10 "5"
R9. Flow dari E4 ke E8 "7"
R10. Flow dari E10 ke E4 "6"
R11. Access dengan accessType=Read dari E12 ke E14 "B"
R12. Access dengan accessType=Write dari E11 ke E14 "A"
R13. Flow dari E1 ke E4 "4"
R14. Access dengan accessType=Read dari E13 ke E15
R15. Flow dari E16 ke E12 "C"
