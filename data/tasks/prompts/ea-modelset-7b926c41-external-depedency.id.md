Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 9 hubungan.
Judul: External Depedency

Elemen:
E1. ApplicationFunction "Register New Subscription"
E2. ApplicationComponent "Frontend"
E3. ApplicationComponent "Account Service"
E4. ApplicationFunction "Renew Credits"
E5. ApplicationService "Subscription Management"
E6. Node "Paypal Infrastructure"
E7. Node "SaaS Tool Infrastructure"
E8. Node "Frontend Node" (di dalam E7)
E9. Node "Account Node" (di dalam E7)
E10. CommunicationNetwork "Internet"

Hubungan:
R1. Realization dari E8 ke E2
R2. Realization dari E9 ke E3
R3. Assignment dari E2 ke E1
R4. Assignment dari E3 ke E4
R5. Serving dari E5 ke E1
R6. Serving dari E5 ke E4
R7. Realization dari E6 ke E5
R8. Association dari E10 ke E7
R9. Association dari E10 ke E6
