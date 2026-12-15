Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 19 elemen dan 10 hubungan.
Judul: Technology

Elemen:
E1. Device "LB Host"
E2. Device "LB Host"
E3. SystemSoftware "HA-Proxy ACTIVE" (di dalam E1)
E4. SystemSoftware "Ha-Proxy PASSIVE" (di dalam E2)
E5. CommunicationNetwork "VLAN"
E6. Device "Web Host A"
E7. Device "Web Host B"
E8. Device "Web Host C"
E9. SystemSoftware "Onix UI" (di dalam E6)
E10. SystemSoftware "Onix UI" (di dalam E7)
E11. SystemSoftware "Onix UI" (di dalam E8)
E12. SystemSoftware "Onix HTTP Service" (di dalam E6)
E13. SystemSoftware "Onix HTTP Service" (di dalam E7)
E14. SystemSoftware "Onix HTTP Service" (di dalam E8)
E15. CommunicationNetwork "VLAN"
E16. Device "DB Host"
E17. Device "DB Host"
E18. SystemSoftware "Onix DB Server (HOT STANDBY)" (di dalam E16)
E19. SystemSoftware "Onix DB Server (WARM STANDBY)" (di dalam E17)

Hubungan:
R1. Association dari E6 ke E15
R2. Association dari E7 ke E15
R3. Association dari E8 ke E15
R4. Association dari E15 ke E16
R5. Association dari E15 ke E17
R6. Association dari E1 ke E5
R7. Association dari E2 ke E5
R8. Association dari E5 ke E7
R9. Association dari E5 ke E6
R10. Association dari E5 ke E8
