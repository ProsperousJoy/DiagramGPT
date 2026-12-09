Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 15 hubungan.
Judul: Sales Capability Diagram

Elemen:
E1. Capability "Sales"
E2. Capability "Direct Sales Channel & Shopping"
E3. Capability "Reservation Ticketing"
E4. Capability "Sales Channel Management"
E5. Capability "Sales Agent Channels"
E6. Capability "Inventory Management"
E7. BusinessProcess "Sales Process"
E8. BusinessProcess "Define Sales Channel Strategy" (di dalam E7)
E9. BusinessProcess "Inventory Management" (di dalam E7)
E10. BusinessProcess "Sales Channel Management" (di dalam E7)
E11. BusinessProcess "Sales" (di dalam E7)
E12. BusinessProcess "Reservation of Tickets" (di dalam E7)

Hubungan:
R1. Realization dari E7 ke E1
R2. Triggering dari E8 ke E9
R3. Realization dari E8 ke E5
R4. Triggering dari E9 ke E10
R5. Realization dari E9 ke E6
R6. Triggering dari E10 ke E11
R7. Realization dari E10 ke E4
R8. Triggering dari E11 ke E12
R9. Realization dari E11 ke E2
R10. Realization dari E12 ke E3
R11. Composition dari E1 ke E3
R12. Composition dari E1 ke E6
R13. Composition dari E1 ke E2
R14. Composition dari E1 ke E4
R15. Composition dari E1 ke E5
