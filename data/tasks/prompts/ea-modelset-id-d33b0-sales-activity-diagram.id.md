Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 17 hubungan.
Judul: Sales Activity Diagram

Elemen:
E1. Artifact "Seat Inventory"
E2. Artifact "Sales Channel Strategy Documentation"
E3. Artifact "Ticket/Booking Status"
E4. BusinessProcess "Sales Process"
E5. BusinessProcess "Define Sales Channel Strategy" (di dalam E4)
E6. BusinessProcess "Inventory Management" (di dalam E4)
E7. BusinessProcess "Sales Channel Management" (di dalam E4)
E8. BusinessProcess "Sales" (di dalam E4)
E9. BusinessProcess "Reservation of Tickets" (di dalam E4)
E10. Artifact "Waiting List"
E11. Artifact "Sales KPIs"
E12. Artifact "Sales Report"
E13. Artifact "Booking Status"
E14. Artifact "Accounts Responsibilities"
E15. Artifact "Coordination Document"
E16. Artifact "Fare Information"

Hubungan:
R1. Triggering dari E5 ke E6
R2. Access dengan accessType=Read dari E5 ke E2
R3. Access dengan accessType=Write dari E5 ke E14
R4. Access dengan accessType=Write dari E5 ke E16
R5. Triggering dari E6 ke E7
R6. Access dengan accessType=Read dari E6 ke E1
R7. Access dengan accessType=Read dari E6 ke E3
R8. Access dengan accessType=Write dari E6 ke E10
R9. Access dengan accessType=Write dari E6 ke E11
R10. Triggering dari E7 ke E8
R11. Access dengan accessType=Read dari E7 ke E11
R12. Access dengan accessType=Write dari E7 ke E15
R13. Access dengan accessType=Write dari E7 ke E12
R14. Triggering dari E8 ke E9
R15. Access dengan accessType=Read dari E8 ke E12
R16. Access dengan accessType=Write dari E8 ke E13
R17. Access dengan accessType=Read dari E9 ke E13
