Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 34 elements and 33 relationships.
Title: GXF Realization

Elements:
E1. BusinessFunction "Smart Device Monitoring and Control"
E2. Grouping "GXF Web services"
E3. ApplicationFunction "Scheduler" (inside E2)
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
E19. ApplicationComponent "Web Services Component" (inside E18)
E20. TechnologyCollaboration "Kafka interface (interfacec)"
E21. DataObject "Data"
E22. ApplicationComponent "SOAP interfaces" (inside E19)
E23. ApplicationComponent "Domain Component" (inside E18)
E24. ApplicationService "IEC 61850-8-1 (MMS)"
E25. ApplicationComponent "Core Services Component" (inside E18)
E26. ApplicationService "IEC 62056 (DLSM/COSEM)"
E27. DataObject "Edge process data"
E28. ApplicationComponent "Protocol adapaters" (inside E18)
E29. ApplicationComponent "Protocol Layer Component" (inside E18)
E30. ApplicationService "OSLP"
E31. ApplicationService "IEC 20922 (MQTT)"
E32. TechnologyCollaboration "Smart Device"
E33. TechnologyCollaboration "FledgePower"
E34. ApplicationService "IEC 60870-5-104"

Relationships:
R1. Realization from E18 to E2
R2. Realization from E18 to E4
R3. Realization from E18 to E7
R4. Serving from E23 to E19
R5. Access with accessType=Write from E19 to E21 "write"
R6. Serving from E29 to E25
R7. Composition from E29 to E28
R8. Serving from E25 to E23
R9. Access with accessType=ReadWrite from E28 to E27
R10. Serving from E3 to E11
R11. Composition from E1 to E11
R12. Composition from E1 to E12
R13. Access with accessType=Write from E20 to E21 "read"
R14. Serving from E13 to E12
R15. Serving from E10 to E11
R16. Serving from E10 to E12
R17. Serving from E5 to E11
R18. Serving from E9 to E11
R19. Serving from E6 to E11
R20. Serving from E6 to E12
R21. Serving from E14 to E11
R22. Serving from E8 to E12
R23. Serving from E15 to E11
R24. Serving from E15 to E12
R25. Serving from E17 to E11
R26. Serving from E16 to E11
R27. Association from E34 to E27
R28. Association from E24 to E27
R29. Access with accessType=ReadWrite from E32 to E27
R30. Association from E27 to E30
R31. Association from E27 to E31
R32. Association from E27 to E26
R33. Access with accessType=ReadWrite from E33 to E27
