Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 12 elemen dan 12 hubungan.
Judul: UseCase_AirportCheckIn

Elemen:
E1. Actor "Minor Passenger"
E2. Actor "Passenger With Special Needs"
E3. Actor "Tour Guide"
E4. Actor "Passenger"
E5. Component "Airport"
E6. UseCase "Group Check-In" (di dalam E5)
E7. UseCase "Individual Check-In" (di dalam E5)
E8. UseCase "Baggage Check-In" (di dalam E5)
E9. UseCase "Security Screening" (di dalam E5)
E10. UseCase "Kiosk Check-In" (di dalam E5)
E11. UseCase "Counter Check-In" (di dalam E5)
E12. UseCase "Bandage handling" (di dalam E5)

Hubungan:
R1. Generalization dari E1 ke E4
R2. Generalization dari E2 ke E4
R3. Generalization dari E3 ke E4
R4. Association dari E6 ke E3
R5. Association dari E7 ke E4
R6. Association dari E9 ke E4
R7. Include dari E6 ke E7
R8. Extend dari E8 ke E7
R9. Extend dari E12 ke E11
R10. Extend dari E12 ke E10
R11. Generalization dari E11 ke E7
R12. Generalization dari E10 ke E7
