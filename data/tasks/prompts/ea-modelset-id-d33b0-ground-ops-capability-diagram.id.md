Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 20 elemen dan 20 hubungan.
Judul: Ground Ops Capability Diagram

Elemen:
E1. Capability "Ground Operations"
E2. Capability "Station Management"
E3. Capability "Airport Infrastructure"
E4. Capability "Ground Staff Management"
E5. Capability "Passenger Services"
E6. Capability "Baggage Services"
E7. Capability "Load Planning"
E8. BusinessProcess "Ground Ops Process"
E9. BusinessProcess "Aircraft Departure Operations" (di dalam E8)
E10. BusinessProcess "Aircraft Servicing Operations" (di dalam E8)
E11. BusinessProcess "Pre-Checkin" (di dalam E8)
E12. BusinessProcess "Accept Baggage" (di dalam E8)
E13. BusinessProcess "Plan On Load" (di dalam E8)
E14. BusinessProcess "Redirect Baggage" (di dalam E8)
E15. BusinessProcess "Control On Load" (di dalam E8)
E16. BusinessProcess "Check-in Passenger" (di dalam E8)
E17. BusinessProcess "Reconcile Baggage" (di dalam E8)
E18. BusinessProcess "Provide Load Information" (di dalam E8)
E19. BusinessProcess "Boarding" (di dalam E8)
E20. BusinessProcess "Post Check-in" (di dalam E8)

Hubungan:
R1. Composition dari E1 ke E4
R2. Composition dari E1 ke E3
R3. Composition dari E1 ke E7
R4. Composition dari E1 ke E2
R5. Composition dari E1 ke E6
R6. Composition dari E1 ke E5
R7. Realization dari E13 ke E7
R8. Realization dari E15 ke E7
R9. Realization dari E18 ke E7
R10. Realization dari E11 ke E5
R11. Realization dari E10 ke E3
R12. Realization dari E10 ke E2
R13. Realization dari E20 ke E5
R14. Realization dari E16 ke E5
R15. Realization dari E19 ke E5
R16. Realization dari E12 ke E6
R17. Realization dari E17 ke E6
R18. Realization dari E14 ke E6
R19. Realization dari E9 ke E2
R20. Realization dari E9 ke E3
