Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 17 elemen dan 19 hubungan.
Judul: Brokered trust through gateways

Elemen:
E1. BusinessRole "Data Consumer"
E2. ApplicationComponent "Data Consumer System"
E3. DataObject "TOOP Data Request"
E4. ApplicationComponent "Data Provider System"
E5. BusinessRole "Data Provider"
E6. ApplicationProcess "Deliver message"
E7. BusinessRole "Access Point Provider (DP)"
E8. BusinessRole "Access Point Provider (DC)"
E9. ApplicationProcess "Send message"
E10. ApplicationProcess "Verify Data Provider" (di dalam E6)
E11. ApplicationProcess "Verify Data Consumer" (di dalam E9)
E12. ApplicationComponent "TOOP eDelivery Access Point (DC)"
E13. DataObject "AS4 Message"
E14. ApplicationComponent "TOOP eDelivery Access Point (DP)"
E15. ApplicationProcess "Seal the AS4 message"
E16. DataObject "Access Point Provider's Certificate"
E17. ApplicationProcess "Verify the seal of the AS4 message"

Hubungan:
R1. Serving dari E2 ke E1
R2. Access dengan accessType=Write dari E2 ke E3
R3. Serving dari E4 ke E5
R4. Access dengan accessType=Read dari E4 ke E3
R5. Association dari E8 ke E16 "has been issued a"
R6. Assignment dari E12 ke E9
R7. Assignment dari E12 ke E15
R8. Access dengan accessType=Write dari E12 ke E13
R9. Serving dari E12 ke E8
R10. Aggregation dari E13 ke E3
R11. Serving dari E9 ke E2
R12. Association dari E16 ke E13 "sealed using"
R13. Access dengan accessType=Read dari E15 ke E16
R14. Assignment dari E14 ke E17
R15. Serving dari E14 ke E7
R16. Access dengan accessType=Read dari E14 ke E13
R17. Assignment dari E14 ke E6
R18. Access dengan accessType=Read dari E17 ke E16
R19. Serving dari E6 ke E4
