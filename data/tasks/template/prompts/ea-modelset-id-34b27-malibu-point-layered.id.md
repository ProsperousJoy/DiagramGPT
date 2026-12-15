Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 13 elemen dan 13 hubungan.
Judul: Malibu Point Layered

Elemen:
E1. BusinessActor "MEEEEEE"
E2. BusinessService "IoT Dashboard"
E3. BusinessService "Virtual Assistant"
E4. BusinessService "Home Automation"
E5. BusinessProcess "Interaction journey" (di dalam E2)
E6. BusinessProcess "Automation journey" (di dalam E2)
E7. ApplicationService "Mobile App"
E8. ApplicationService "Website"
E9. ApplicationService "IoT Hub"
E10. ApplicationService "Voice Assistant"
E11. ApplicationComponent "Google Assistant" (di dalam E10)
E12. ApplicationComponent "Home Assistant"
E13. ApplicationComponent "Apache"

Hubungan:
R1. Assignment dari E1 ke E2
R2. Assignment dari E1 ke E4
R3. Assignment dari E1 ke E3
R4. Serving dari E7 ke E2
R5. Serving dari E9 ke E2
R6. Serving dari E9 ke E3
R7. Serving dari E9 ke E4
R8. Serving dari E10 ke E3
R9. Realization dari E12 ke E7
R10. Realization dari E12 ke E9
R11. Realization dari E12 ke E8
R12. Realization dari E13 ke E7
R13. Realization dari E13 ke E8
