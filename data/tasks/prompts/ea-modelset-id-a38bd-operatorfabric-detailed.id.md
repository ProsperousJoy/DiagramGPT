Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 28 elemen dan 11 hubungan.
Judul: OperatorFabric Detailed

Elemen:
E1. ApplicationFunction "Event Management"
E2. BusinessFunction "Hypervision of the energy system state"
E3. ApplicationFunction "HMI"
E4. ApplicationFunction "Event Management HMI" (di dalam E3)
E5. ApplicationFunction "Alarm Management" (di dalam E1)
E6. BusinessFunction "Interaction between external operational control centers"
E7. ApplicationFunction "Event Dispatching" (di dalam E1)
E8. ApplicationFunction "Event Notification" (di dalam E1)
E9. BusinessFunction "Acting on the future energy system state"
E10. BusinessFunction "Interaction between internal operational control centers"
E11. ApplicationFunction "Event Sending" (di dalam E1)
E12. ApplicationFunction "Event Storage" (di dalam E1)
E13. ApplicationFunction "Event Priority Management" (di dalam E1)
E14. BusinessFunction "Centralized real time business event management"
E15. ApplicationComponent "LetsCoordinate"
E16. ApplicationComponent "OperatorFabric-core"
E17. ApplicationComponent "OF-thirds-services" (di dalam E15)
E18. ApplicationComponent "OF-user-service" (di dalam E16)
E19. ApplicationComponent "OF-external-app" (di dalam E16)
E20. ApplicationComponent "OF-webUI" (di dalam E16)
E21. ApplicationComponent "OF-cards-publication" (di dalam E16)
E22. ApplicationComponent "OF-business-service" (di dalam E16)
E23. ApplicationComponent "OF-cards-consultation" (di dalam E16)
E24. ApplicationComponent "OF-external-devices" (di dalam E16)
E25. ApplicationComponent "RabbitMQ" (di dalam E16)
E26. ApplicationComponent "OF-dummy-modbus-device(1...n)" (di dalam E16)
E27. ApplicationComponent "MongoDB" (di dalam E16)
E28. ApplicationComponent "Keycloak" (di dalam E16)

Hubungan:
R1. Realization dari E16 ke E1
R2. Realization dari E16 ke E4
R3. Serving dari E1 ke E10
R4. Serving dari E1 ke E14
R5. Serving dari E1 ke E2
R6. Serving dari E1 ke E9
R7. Serving dari E7 ke E6
R8. Realization dari E17 ke E7
R9. Serving dari E3 ke E14
R10. Serving dari E4 ke E9
R11. Serving dari E4 ke E2
