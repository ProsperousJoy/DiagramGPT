Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 25 elemen dan 11 hubungan.
Judul: TB05 Target Service Delivery Structure

Elemen:
E1. Location "Client Locations Nationwide"
E2. Location "ArchiServices London Office"
E3. BusinessActor "Service Management" (di dalam E2)
E4. BusinessFunction "Mobile Engineering" (di dalam E1)
E5. BusinessActor "Customer Services" (di dalam E2)
E6. BusinessActor "Application Services" (di dalam E2)
E7. BusinessFunction "Service Desk" (di dalam E5)
E8. BusinessFunction "Customer Support" (di dalam E5)
E9. BusinessFunction "Application Support" (di dalam E6)
E10. Device "Local Client Infrastructure" (di dalam E1)
E11. Path "Service Support WAN"
E12. Path "Backup WAN"
E13. ApplicationComponent "Local Client Applications" (di dalam E10)
E14. Device "Local Client Devices" (di dalam E1)
E15. Location "ArchiServices Stevenage Data Center"
E16. Location "Disaster Recovery Warrington"
E17. BusinessActor "Infrastructure Services" (di dalam E15)
E18. Device "ArchiServices Infrastructure" (di dalam E15)
E19. Node "Backup System" (di dalam E16)
E20. BusinessFunction "Remote Infrastructure Support" (di dalam E17)
E21. ApplicationComponent "Service Desk Application" (di dalam E18)
E22. Path "Client WAN"
E23. Device "Client Infrastructure" (di dalam E15)
E24. ApplicationComponent "Client Applications" (di dalam E23)
E25. ApplicationComponent "Monitoring System" (di dalam E18)

Hubungan:
R1. Association dari E4 ke E14
R2. Association dari E4 ke E10
R3. Association dari E2 ke E12
R4. Association dari E2 ke E11
R5. Association dari E12 ke E16
R6. Association dari E12 ke E11
R7. Association dari E11 ke E15
R8. Association dari E15 ke E22
R9. Association dari E25 ke E24
R10. Association dari E21 ke E25
R11. Association dari E22 ke E1
