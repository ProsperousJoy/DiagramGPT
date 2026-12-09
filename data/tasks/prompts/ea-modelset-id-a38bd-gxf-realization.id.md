Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 34 elemen dan 33 hubungan.
Judul: GXF Realization

Elemen:
E1. BusinessFunction "Smart Device Monitoring and Control"
E2. Grouping "GXF Web services"
E3. ApplicationFunction "Scheduler" (di dalam E2)
E4. Grouping "GXF Web Services"
E5. ApplicationFunction "Time synchronization"
E6. ApplicationFunction "Firmware management"
E7. Grouping "GXF Web Services"
E8. ApplicationFunction "Device Status Monitoring"
E9. ApplicationFunction "Device installation services"
E10. ApplicationFunction "Domian specific functions"
E11. BusinessFunction "Smart Device Control"
E12. BusinessFunction "Smart Device Monitoring"
E13. ApplicationFunction "Device management"
E14. ApplicationFunction "Workflow Engine"
E15. ApplicationFunction "Configuration Management"
E16. ApplicationFunction "Protocol conversion"
E17. ApplicationFunction "Routing of device commands"
E18. ApplicationComponent "GXF"
E19. ApplicationComponent "Web Services Component" (di dalam E18)
E20. TechnologyCollaboration "Kafka interface (interfacec)"
E21. DataObject "Data"
E22. ApplicationComponent "SOAP interfaces" (di dalam E19)
E23. ApplicationComponent "Domain Component" (di dalam E18)
E24. ApplicationService "IEC 61850-8-1 (MMS)"
E25. ApplicationComponent "Core Services Component" (di dalam E18)
E26. ApplicationService "IEC 62056 (DLSM/COSEM)"
E27. DataObject "Edge process data"
E28. ApplicationComponent "Protocol adapaters" (di dalam E18)
E29. ApplicationComponent "Protocol Layer Component" (di dalam E18)
E30. ApplicationService "OSLP"
E31. ApplicationService "IEC 20922 (MQTT)"
E32. TechnologyCollaboration "Smart Device"
E33. TechnologyCollaboration "FledgePower"
E34. ApplicationService "IEC 60870-5-104"

Hubungan:
R1. Realization dari E18 ke E2
R2. Realization dari E18 ke E4
R3. Realization dari E18 ke E7
R4. Serving dari E23 ke E19
R5. Access dengan accessType=Write dari E19 ke E21 "write"
R6. Serving dari E29 ke E25
R7. Composition dari E29 ke E28
R8. Serving dari E25 ke E23
R9. Access dengan accessType=ReadWrite dari E28 ke E27
R10. Serving dari E3 ke E11
R11. Composition dari E1 ke E11
R12. Composition dari E1 ke E12
R13. Access dengan accessType=Write dari E20 ke E21 "read"
R14. Serving dari E13 ke E12
R15. Serving dari E10 ke E11
R16. Serving dari E10 ke E12
R17. Serving dari E5 ke E11
R18. Serving dari E9 ke E11
R19. Serving dari E6 ke E11
R20. Serving dari E6 ke E12
R21. Serving dari E14 ke E11
R22. Serving dari E8 ke E12
R23. Serving dari E15 ke E11
R24. Serving dari E15 ke E12
R25. Serving dari E17 ke E11
R26. Serving dari E16 ke E11
R27. Association dari E34 ke E27
R28. Association dari E24 ke E27
R29. Access dengan accessType=ReadWrite dari E32 ke E27
R30. Association dari E27 ke E30
R31. Association dari E27 ke E31
R32. Association dari E27 ke E26
R33. Access dengan accessType=ReadWrite dari E33 ke E27
