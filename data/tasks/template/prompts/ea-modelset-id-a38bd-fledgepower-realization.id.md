Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 46 elemen dan 29 hubungan.
Judul: FledgePower Realization

Elemen:
E1. BusinessFunction "secure remote device communication"
E2. BusinessFunction "secure remote processing"
E3. BusinessFunction "inter control center (interaction and) monitoring" (di dalam E1)
E4. BusinessFunction "Grid management"
E5. BusinessFunction "Anomaly detection system / substation configurations" (di dalam E2)
E6. BusinessFunction "substation automation interaction and monitoring" (di dalam E1)
E7. BusinessFunction "renewable energy resources interaction and monitoring" (di dalam E1)
E8. BusinessFunction "Distributed energy resource management"
E9. BusinessFunction "Validation measuring values and tagging" (di dalam E2)
E10. BusinessFunction "electrival vehicle (EV) interaction and monitoring" (di dalam E1)
E11. BusinessFunction "Demand Control"
E12. BusinessFunction "Dynamic Safety Assessment" (di dalam E2)
E13. BusinessFunction "Edge device management"
E14. BusinessFunction "Edge to (virtual) control center communication" (di dalam E1)
E15. ApplicationFunction "Industrial process execution"
E16. ApplicationFunction "Industrial protocol translation" (di dalam E15)
E17. ApplicationFunction "Real-time measurement scaling" (di dalam E15)
E18. ApplicationFunction "Monitoring (general)" (di dalam E15)
E19. ApplicationService "IEC 61158 (Modbus)"
E20. ApplicationService "IEC 62541 (OPC UA)"
E21. ApplicationService "IEC 60870-5-104"
E22. ApplicationService "IEC 61850-6 (SCL)"
E23. ApplicationService "IEC 60870-6 (ICCP/TASE.2)"
E24. ApplicationService "IEC 60870-5-103"
E25. ApplicationService "IEC 61850-8-1 (MMS)"
E26. ApplicationFunction "Data Lineage"
E27. ApplicationFunction "Device configuration data lineage" (di dalam E26)
E28. DataObject "(Edge) System Configuration"
E29. ApplicationFunction "Edge configuration management"
E30. DataObject "Edge process data"
E31. DataObject "Real-time measuring values" (di dalam E30)
E32. DataObject "Real-time command" (di dalam E30)
E33. DataObject "Real-time event" (di dalam E30)
E34. ApplicationService "IEC 62379 (SNMPv3)"
E35. DataObject "Real-time device monitoring" (di dalam E30)
E36. DataObject "Aggregated measuring values" (di dalam E30)
E37. DataObject "Real-time setpoints" (di dalam E30)
E38. TechnologyCollaboration "CoMPAS"
E39. TechnologyCollaboration "GXF"
E40. TechnologyCollaboration "SCADA"
E41. TechnologyCollaboration "OperatorFabric"
E42. TechnologyCollaboration "61850 Scheduler"
E43. TechnologyCollaboration "Generic IT monitoring solution"
E44. ApplicationComponent "FledgePower"
E45. ApplicationComponent "Fledge" (di dalam E44)
E46. ApplicationComponent "PowerConf" (di dalam E44)

Hubungan:
R1. Realization dari E45 ke E15
R2. Serving dari E6 ke E4
R3. Serving dari E7 ke E8
R4. Serving dari E10 ke E11
R5. Serving dari E3 ke E4
R6. Serving dari E2 ke E4
R7. Serving dari E2 ke E8
R8. Serving dari E2 ke E11
R9. Association dari E21 ke E30
R10. Association dari E24 ke E30
R11. Association dari E20 ke E30
R12. Association dari E23 ke E30
R13. Association dari E25 ke E30
R14. Serving dari E29 ke E13
R15. Access dengan accessType=Read dari E29 ke E28
R16. Association dari E22 ke E28
R17. Access dengan accessType=ReadWrite dari E38 ke E28
R18. Serving dari E26 ke E13
R19. Access dengan accessType=ReadWrite dari E39 ke E30
R20. Access dengan accessType=ReadWrite dari E40 ke E30
R21. Access dengan accessType=Read dari E41 ke E30
R22. Association dari E19 ke E30
R23. Access dengan accessType=ReadWrite dari E42 ke E30
R24. Realization dari E15 ke E2
R25. Access dengan accessType=ReadWrite dari E16 ke E30
R26. Serving dari E16 ke E1
R27. Access dengan accessType=Write dari E18 ke E35
R28. Access dengan accessType=ReadWrite dari E43 ke E35
R29. Association dari E34 ke E35
