Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 13 elemen dan 16 hubungan.
Judul: 04. Change in production schedule

Elemen:
E1. BusinessObject "Order Status"
E2. BusinessObject "Schedule Confirmation (Global)"
E3. BusinessObject "Schedule Confirmation (Local)"
E4. BusinessObject "Production Confirmation"
E5. BusinessFunction "Enterprise: Production Scheduling (Global)"
E6. BusinessFunction "Control: Production Scheduling (Local)"
E7. BusinessFunction "Control: Production Control"
E8. BusinessFunction "Enterprise: Marketing & Sales"
E9. BusinessFunction "Enterprise: Order Processing"
E10. BusinessObject "Order"
E11. BusinessObject "Production Requirement"
E12. BusinessObject "Production Schedule Update (Site/Area-Specific)"
E13. BusinessObject "Production Schedule (Cell/Unit/Line-Specific)"

Hubungan:
R1. Access dengan accessType=Write dari E7 ke E4
R2. Access dengan accessType=Read dari E7 ke E13
R3. Access dengan accessType=Read dari E6 ke E12
R4. Access dengan accessType=Write dari E6 ke E3
R5. Access dengan accessType=Read dari E6 ke E4
R6. Access dengan accessType=Write dari E6 ke E13
R7. Access dengan accessType=Read dari E8 ke E1
R8. Access dengan accessType=Write dari E8 ke E10
R9. Access dengan accessType=Write dari E9 ke E1
R10. Access dengan accessType=Read dari E9 ke E2
R11. Access dengan accessType=Write dari E9 ke E11
R12. Access dengan accessType=Read dari E9 ke E10
R13. Access dengan accessType=Write dari E5 ke E2
R14. Access dengan accessType=Write dari E5 ke E12
R15. Access dengan accessType=Read dari E5 ke E3
R16. Access dengan accessType=Read dari E5 ke E11
