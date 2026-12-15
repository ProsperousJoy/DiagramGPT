Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 15 elemen dan 9 hubungan.
Judul: System Context: Cloud Native Application Patterns

Elemen:
E1. Requirement "Number of Users"
E2. BusinessActor "Application Service User"
E3. Requirement "Response Time"
E4. Container "Cloud Native Application"
E5. Requirement "High Availability"
E6. ApplicationCollaboration "Stateful and Stateless Applications"
E7. BusinessService "External Service"
E8. BusinessService "Event-driven Service"
E9. ApplicationCollaboration "Asynchronous Application"
E10. ApplicationCollaboration "External API"
E11. ApplicationCollaboration "Secure VPN"
E12. Requirement "Reliability of External SLAs"
E13. Requirement "Asynch Response"
E14. BusinessService "Private Cloud Service"
E15. Requirement "Secure Channel"

Hubungan:
R1. Serving dari E6 ke E2
R2. Serving dari E10 ke E7
R3. Serving dari E9 ke E8
R4. Serving dari E11 ke E14
R5. Association dari E13 ke E8
R6. Association dari E3 ke E2
R7. Association dari E1 ke E2
R8. Association dari E15 ke E14
R9. Association dari E12 ke E7
