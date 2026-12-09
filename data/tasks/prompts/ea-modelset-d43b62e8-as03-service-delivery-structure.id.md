Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 23 elemen dan 10 hubungan.
Judul: AS03 Service Delivery Structure

Elemen:
E1. Location "Client Locations Nationwide"
E2. Location "ArchiServices London Office"
E3. BusinessFunction "Mobile Engineering" (di dalam E1)
E4. BusinessActor "Service Management" (di dalam E2)
E5. BusinessActor "Customer Services" (di dalam E2)
E6. BusinessActor "Application Services" (di dalam E2)
E7. BusinessFunction "Customer Support" (di dalam E5)
E8. BusinessFunction "Application Support" (di dalam E6)
E9. Device "Local Client Infrastructure" (di dalam E1)
E10. Path "Service Support WAN"
E11. Path "Backup WAN"
E12. ApplicationComponent "Local Client Applications" (di dalam E9)
E13. Device "Local Client Devices" (di dalam E1)
E14. Location "ArchiServices Stevenage Data Center"
E15. Location "Disaster Recovery Warrington"
E16. BusinessActor "Infrastructure Services" (di dalam E14)
E17. Node "Backup System" (di dalam E15)
E18. BusinessFunction "Remote Infrastructure Support" (di dalam E16)
E19. Path "Client WAN"
E20. Device "Client Infrastructure" (di dalam E14)
E21. Device "ArchiServices Infrastructure" (di dalam E14)
E22. ApplicationComponent "Client Applications" (di dalam E20)
E23. ApplicationComponent "Monitoring System" (di dalam E21)

Hubungan:
R1. Association dari E3 ke E9
R2. Association dari E3 ke E13
R3. Association dari E2 ke E10
R4. Association dari E2 ke E11
R5. Association dari E11 ke E15
R6. Association dari E11 ke E10
R7. Association dari E10 ke E14
R8. Association dari E14 ke E19
R9. Association dari E23 ke E22
R10. Association dari E19 ke E1
