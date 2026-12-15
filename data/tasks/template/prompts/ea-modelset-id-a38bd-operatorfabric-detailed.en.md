Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 28 elements and 11 relationships.
Title: OperatorFabric Detailed

Elements:
E1. ApplicationFunction "Event Management"
E2. BusinessFunction "Hypervision of the energy system state"
E3. ApplicationFunction "HMI"
E4. ApplicationFunction "Event Management HMI" (inside E3)
E5. ApplicationFunction "Alarm Management" (inside E1)
E6. BusinessFunction "Interaction between external operational control centers"
E7. ApplicationFunction "Event Dispatching" (inside E1)
E8. ApplicationFunction "Event Notification" (inside E1)
E9. BusinessFunction "Acting on the future energy system state"
E10. BusinessFunction "Interaction between internal operational control centers"
E11. ApplicationFunction "Event Sending" (inside E1)
E12. ApplicationFunction "Event Storage" (inside E1)
E13. ApplicationFunction "Event Priority Management" (inside E1)
E14. BusinessFunction "Centralized real time business event management"
E15. ApplicationComponent "LetsCoordinate"
E16. ApplicationComponent "OperatorFabric-core"
E17. ApplicationComponent "OF-thirds-services" (inside E15)
E18. ApplicationComponent "OF-user-service" (inside E16)
E19. ApplicationComponent "OF-external-app" (inside E16)
E20. ApplicationComponent "OF-webUI" (inside E16)
E21. ApplicationComponent "OF-cards-publication" (inside E16)
E22. ApplicationComponent "OF-business-service" (inside E16)
E23. ApplicationComponent "OF-cards-consultation" (inside E16)
E24. ApplicationComponent "OF-external-devices" (inside E16)
E25. ApplicationComponent "RabbitMQ" (inside E16)
E26. ApplicationComponent "OF-dummy-modbus-device(1...n)" (inside E16)
E27. ApplicationComponent "MongoDB" (inside E16)
E28. ApplicationComponent "Keycloak" (inside E16)

Relationships:
R1. Realization from E16 to E1
R2. Realization from E16 to E4
R3. Serving from E1 to E10
R4. Serving from E1 to E14
R5. Serving from E1 to E2
R6. Serving from E1 to E9
R7. Serving from E7 to E6
R8. Realization from E17 to E7
R9. Serving from E3 to E14
R10. Serving from E4 to E9
R11. Serving from E4 to E2
