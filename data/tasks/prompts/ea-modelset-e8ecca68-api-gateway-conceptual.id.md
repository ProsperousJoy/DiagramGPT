Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 38 elemen dan 34 hubungan.
Judul: API Gateway Conceptual

Elemen:
E1. BusinessFunction "API Lifecycle Management"
E2. BusinessFunction "API Gateway" (di dalam E1)
E3. BusinessFunction "API Store Operations" (di dalam E1)
E4. BusinessRole "ESDC User"
E5. BusinessFunction "API Security"
E6. BusinessFunction "API Monitoring"
E7. BusinessFunction "API Analytics"
E8. BusinessRole "Developer"
E9. BusinessRole "Operator"
E10. ApplicationInterface "<<Human to Machine>> ESDC User Interface"
E11. ApplicationService "ESDC Application Service"
E12. ApplicationFunction "API Gateway"
E13. Grouping "Runtime Plane" (di dalam E12)
E14. ApplicationInterface "<<Machine to Machine Interface>> ESDC API"
E15. Grouping "Management Plane" (di dalam E12)
E16. Node "API Gateway Agent" (di dalam E13)
E17. ApplicationInterface "<<Human to Machine >> Hybrid UI" (di dalam E15)
E18. SystemSoftware "Certified Kubernetes" (di dalam E16)
E19. DataObject "ESDC Data"
E20. ApplicationService "Message Processor" (di dalam E18)
E21. ApplicationService "Syncronizer" (di dalam E18)
E22. ApplicationComponent "ESDC Application Component"
E23. ApplicationService "Universal Data Collection Agent (UDCA)" (di dalam E18)
E24. ApplicationEvent "ESDC Application Event"
E25. ApplicationService "Management API for Runtime Data (MART)" (di dalam E18)
E26. ApplicationService "Cassandra Datastore" (di dalam E18)
E27. ApplicationService "Management Server" (di dalam E15)
E28. ApplicationService "Unified Analytics Platform" (di dalam E15)
E29. ApplicationInterface "<<Machine to Machine Interface>>Partner API"
E30. ApplicationService "Partner Service"
E31. Grouping "Common Services" (di dalam E12)
E32. ApplicationService "Identity Credential Authentication" (di dalam E31)
E33. ApplicationService "Role Access Management" (di dalam E31)
E34. ApplicationService "Resource Hierarchy" (di dalam E31)
E35. ApplicationService "Logging" (di dalam E31)
E36. ApplicationService "Metrics" (di dalam E31)
E37. ApplicationComponent "Partner Application"
E38. ApplicationEvent "Partner Event"

Hubungan:
R1. Realization dari E12 ke E5
R2. Realization dari E12 ke E6
R3. Realization dari E12 ke E7
R4. Realization dari E12 ke E2
R5. Serving dari E13 ke E14
R6. Serving dari E13 ke E29
R7. Serving dari E25 ke E26
R8. Serving dari E20 ke E21
R9. Serving dari E20 ke E23
R10. Serving dari E20 ke E25
R11. Serving dari E20 ke E26
R12. Serving dari E26 ke E25
R13. Serving dari E31 ke E13
R14. Serving dari E31 ke E15
R15. Assignment dari E17 ke E27
R16. Assignment dari E17 ke E28
R17. Serving dari E17 ke E8
R18. Serving dari E17 ke E9
R19. Composition dari E37 ke E29
R20. Serving dari E37 ke E29
R21. Assignment dari E29 ke E30
R22. Serving dari E22 ke E14
R23. Composition dari E22 ke E14
R24. Serving dari E22 ke E10
R25. Composition dari E22 ke E10
R26. Serving dari E10 ke E4
R27. Assignment dari E10 ke E11
R28. Access dengan accessType=Write dari E11 ke E19
R29. Access dengan accessType=Write dari E24 ke E19
R30. Triggering dari E24 ke E11
R31. Triggering dari E38 ke E30
R32. Specialization dari E8 ke E4
R33. Specialization dari E9 ke E4
R34. Assignment dari E14 ke E11
