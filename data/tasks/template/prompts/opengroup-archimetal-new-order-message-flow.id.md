Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 18 elemen dan 18 hubungan.
Judul: New Order Message Flow

Elemen:
E1. Label "Scenario: Large, urgent customer order triggers production schedule change"
E2. DataObject "Verb: CONFIRM"
E3. DataObject "Production schedule revision confirmation" (di dalam E2)
E4. BusinessObject "Order Status"
E5. BusinessObject "Schedule Confirmation (Global)"
E6. BusinessObject "Schedule Confirmation (Local)"
E7. BusinessObject "Production Confirmation"
E8. BusinessFunction "Enterprise: Marketing & Sales"
E9. BusinessFunction "Enterprise: Order Processing"
E10. BusinessFunction "Enterprise: Production Scheduling (Global)"
E11. BusinessFunction "Control: Production Scheduling (Local)"
E12. BusinessFunction "Control: Production Control"
E13. BusinessObject "Order"
E14. BusinessObject "Production Requirement"
E15. BusinessObject "Production Schedule Update (Site/Area-Specific)"
E16. BusinessObject "Production Schedule (Cell/Unit/Line-Specific)"
E17. DataObject "Verb: SYNC CHANGE"
E18. DataObject "Production schedule revision" (di dalam E17)

Hubungan:
R1. Access dengan accessType=Read dari E12 ke E16
R2. Access dengan accessType=Write dari E12 ke E7
R3. Access dengan accessType=Write dari E11 ke E16
R4. Access dengan accessType=Read dari E11 ke E15
R5. Access dengan accessType=Write dari E11 ke E6
R6. Access dengan accessType=Read dari E11 ke E7
R7. Access dengan accessType=Write dari E8 ke E13
R8. Access dengan accessType=Read dari E8 ke E4
R9. Access dengan accessType=Read dari E9 ke E13
R10. Access dengan accessType=Write dari E9 ke E14
R11. Access dengan accessType=Write dari E9 ke E4
R12. Access dengan accessType=Read dari E9 ke E5
R13. Access dengan accessType=Access dari E10 ke E15
R14. Access dengan accessType=Read dari E10 ke E14
R15. Access dengan accessType=Write dari E10 ke E5
R16. Access dengan accessType=Read dari E10 ke E6
R17. Realization dari E17 ke E15
R18. Realization dari E2 ke E6
