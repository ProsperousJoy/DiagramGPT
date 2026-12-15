Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 46 elements and 29 relationships.
Title: FledgePower Realization

Elements:
E1. BusinessFunction "secure remote device communication"
E2. BusinessFunction "secure remote processing"
E3. BusinessFunction "inter control center (interaction and) monitoring" (inside E1)
E4. BusinessFunction "Grid management"
E5. BusinessFunction "Anomaly detection system / substation configurations" (inside E2)
E6. BusinessFunction "substation automation interaction and monitoring" (inside E1)
E7. BusinessFunction "renewable energy resources interaction and monitoring" (inside E1)
E8. BusinessFunction "Distributed energy resource management"
E9. BusinessFunction "Validation measuring values and tagging" (inside E2)
E10. BusinessFunction "electrival vehicle (EV) interaction and monitoring" (inside E1)
E11. BusinessFunction "Demand Control"
E12. BusinessFunction "Dynamic Safety Assessment" (inside E2)
E13. BusinessFunction "Edge device management"
E14. BusinessFunction "Edge to (virtual) control center communication" (inside E1)
E15. ApplicationFunction "Industrial process execution"
E16. ApplicationFunction "Industrial protocol translation" (inside E15)
E17. ApplicationFunction "Real-time measurement scaling" (inside E15)
E18. ApplicationFunction "Monitoring (general)" (inside E15)
E19. ApplicationService "IEC 61158 (Modbus)"
E20. ApplicationService "IEC 62541 (OPC UA)"
E21. ApplicationService "IEC 60870-5-104"
E22. ApplicationService "IEC 61850-6 (SCL)"
E23. ApplicationService "IEC 60870-6 (ICCP/TASE.2)"
E24. ApplicationService "IEC 60870-5-103"
E25. ApplicationService "IEC 61850-8-1 (MMS)"
E26. ApplicationFunction "Data Lineage"
E27. ApplicationFunction "Device configuration data lineage" (inside E26)
E28. DataObject "(Edge) System Configuration"
E29. ApplicationFunction "Edge configuration management"
E30. DataObject "Edge process data"
E31. DataObject "Real-time measuring values" (inside E30)
E32. DataObject "Real-time command" (inside E30)
E33. DataObject "Real-time event" (inside E30)
E34. ApplicationService "IEC 62379 (SNMPv3)"
E35. DataObject "Real-time device monitoring" (inside E30)
E36. DataObject "Aggregated measuring values" (inside E30)
E37. DataObject "Real-time setpoints" (inside E30)
E38. TechnologyCollaboration "CoMPAS"
E39. TechnologyCollaboration "GXF"
E40. TechnologyCollaboration "SCADA"
E41. TechnologyCollaboration "OperatorFabric"
E42. TechnologyCollaboration "61850 Scheduler"
E43. TechnologyCollaboration "Generic IT monitoring solution"
E44. ApplicationComponent "FledgePower"
E45. ApplicationComponent "Fledge" (inside E44)
E46. ApplicationComponent "PowerConf" (inside E44)

Relationships:
R1. Realization from E45 to E15
R2. Serving from E6 to E4
R3. Serving from E7 to E8
R4. Serving from E10 to E11
R5. Serving from E3 to E4
R6. Serving from E2 to E4
R7. Serving from E2 to E8
R8. Serving from E2 to E11
R9. Association from E21 to E30
R10. Association from E24 to E30
R11. Association from E20 to E30
R12. Association from E23 to E30
R13. Association from E25 to E30
R14. Serving from E29 to E13
R15. Access with accessType=Read from E29 to E28
R16. Association from E22 to E28
R17. Access with accessType=ReadWrite from E38 to E28
R18. Serving from E26 to E13
R19. Access with accessType=ReadWrite from E39 to E30
R20. Access with accessType=ReadWrite from E40 to E30
R21. Access with accessType=Read from E41 to E30
R22. Association from E19 to E30
R23. Access with accessType=ReadWrite from E42 to E30
R24. Realization from E15 to E2
R25. Access with accessType=ReadWrite from E16 to E30
R26. Serving from E16 to E1
R27. Access with accessType=Write from E18 to E35
R28. Access with accessType=ReadWrite from E43 to E35
R29. Association from E34 to E35
