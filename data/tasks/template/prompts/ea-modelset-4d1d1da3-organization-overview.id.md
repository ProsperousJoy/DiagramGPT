Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 11 elemen dan 10 hubungan.
Judul: Organization Overview

Elemen:
E1. BusinessActor "Wild River Control Department"
E2. BusinessRole "Monitoring"
E3. BusinessService "Hazard Monitoring"
E4. BusinessRole "Population"
E5. Location "Headquarter"
E6. Location "Main Office" (di dalam E5)
E7. BusinessRole "Management"
E8. BusinessService "Protective Structures Management"
E9. Location "Secondary Offices" (di dalam E5)
E10. BusinessRole "Recovery"
E11. BusinessService "Damage Management"

Hubungan:
R1. Serving dari E3 ke E4
R2. Serving dari E8 ke E4
R3. Serving dari E11 ke E4
R4. Assignment dari E2 ke E3
R5. Assignment dari E7 ke E8
R6. Assignment dari E10 ke E11
R7. Association dari E1 ke E2
R8. Association dari E1 ke E7
R9. Association dari E1 ke E10
R10. Association dari E1 ke E5
