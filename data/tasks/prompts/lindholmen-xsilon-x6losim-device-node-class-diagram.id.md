Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 24 elemen dan 7 hubungan.
Judul: Device Node Class Diagram

Elemen:
E1. Interface "IDeviceNodeState"
E2. Operation "IDeviceNodeState" (di dalam E1)
E3. Operation "~IDeviceNodeState" (di dalam E1)
E4. Operation "enter" (di dalam E1)
E5. Operation "exit" (di dalam E1)
E6. Operation "handleRegTimerExpired" (di dalam E1)
E7. Operation "handleTxTimerExpired" (di dalam E1)
E8. Operation "handleRegistrationConfirm" (di dalam E1)
E9. Operation "handleDeregistrationRequest" (di dalam E1)
E10. Operation "handleCcaRequest" (di dalam E1)
E11. Operation "handleTxRequest" (di dalam E1)
E12. Class "DeviceNode"
E13. Operation "DeviceNode" (di dalam E12)
E14. Operation "~DeviceNode" (di dalam E12)
E15. Class "DeviceNode_pimpl"
E16. Class "DeviceNodeTimer"
E17. Operation "start" (di dalam E16)
E18. Operation "start" (di dalam E16)
E19. Operation "stop" (di dalam E16)
E20. Operation "expired" (di dalam E16)
E21. Class "ActiveState"
E22. Class "TxState"
E23. Class "NetSimPacket"
E24. Class "RegisteringState"

Hubungan:
R1. Dependency dari E15 ke E16
R2. Association dengan aggregation=composite dari E12 ke E15 "pimpl"
R3. Association dengan aggregation=composite dari E15 ke E1 "curState"
R4. InterfaceRealization dari E21 ke E1
R5. InterfaceRealization dari E22 ke E1
R6. Dependency dari E1 ke E23
R7. InterfaceRealization dari E24 ke E1
