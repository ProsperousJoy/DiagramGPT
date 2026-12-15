Draw the following UML diagram in UML XMI. It has 24 elements and 7 relationships.
Title: Device Node Class Diagram

Elements:
E1. Interface "IDeviceNodeState"
E2. Operation "IDeviceNodeState" (inside E1)
E3. Operation "~IDeviceNodeState" (inside E1)
E4. Operation "enter" (inside E1)
E5. Operation "exit" (inside E1)
E6. Operation "handleRegTimerExpired" (inside E1)
E7. Operation "handleTxTimerExpired" (inside E1)
E8. Operation "handleRegistrationConfirm" (inside E1)
E9. Operation "handleDeregistrationRequest" (inside E1)
E10. Operation "handleCcaRequest" (inside E1)
E11. Operation "handleTxRequest" (inside E1)
E12. Class "DeviceNode"
E13. Operation "DeviceNode" (inside E12)
E14. Operation "~DeviceNode" (inside E12)
E15. Class "DeviceNode_pimpl"
E16. Class "DeviceNodeTimer"
E17. Operation "start" (inside E16)
E18. Operation "start" (inside E16)
E19. Operation "stop" (inside E16)
E20. Operation "expired" (inside E16)
E21. Class "ActiveState"
E22. Class "TxState"
E23. Class "NetSimPacket"
E24. Class "RegisteringState"

Relationships:
R1. Dependency from E15 to E16
R2. Association with aggregation=composite from E12 to E15 "pimpl"
R3. Association with aggregation=composite from E15 to E1 "curState"
R4. InterfaceRealization from E21 to E1
R5. InterfaceRealization from E22 to E1
R6. Dependency from E1 to E23
R7. InterfaceRealization from E24 to E1
