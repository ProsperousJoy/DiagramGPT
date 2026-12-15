Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 13 elemen dan 13 hubungan.
Judul: 2.3.6. Device relinking - Business Entities

Elemen:
E1. BusinessObject "User"
E2. BusinessProcess "Device relinking"
E3. BusinessProcess "Device enrollment" (di dalam E2)
E4. BusinessEvent "Ready for donations"
E5. BusinessProcess "Device information submission" (di dalam E2)
E6. BusinessEvent "Device information changed" (di dalam E2)
E7. BusinessEvent "Device relinking option accepted"
E8. AndJunction "AND" (di dalam E2)
E9. BusinessProcess "Device registration" (di dalam E2)
E10. BusinessEvent "Device changed" (di dalam E2)
E11. OrJunction "OR"
E12. BusinessEvent "Ready for interactions"
E13. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Main business entities and the access relations with the process components affecting them"

Hubungan:
R1. Flow dari E3 ke E9 "redirect to mobile"
R2. Access dengan accessType=ReadWrite dari E3 ke E1 "R/W"
R3. Triggering dari E9 ke E10
R4. Access dengan accessType=ReadWrite dari E9 ke E1 "R/W"
R5. Triggering dari E5 ke E6
R6. Access dengan accessType=ReadWrite dari E5 ke E1 "R/W"
R7. Flow dari E8 ke E9
R8. Flow dari E8 ke E3
R9. Triggering dari E10 ke E11
R10. Flow dari E6 ke E8
R11. Flow dari E7 ke E5
R12. Triggering dari E11 ke E4
R13. Triggering dari E11 ke E12
