Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 38 elemen dan 17 hubungan.
Judul: x6losim Class Diagram

Elemen:
E1. Class "NetworkSimulator"
E2. Operation "start" (di dalam E1)
E3. Operation "stop" (di dalam E1)
E4. Operation "getUnblocker" (di dalam E1)
E5. Operation "getClockId" (di dalam E1)
E6. Operation "acceptConnections" (di dalam E1)
E7. Operation "setupAcceptFdSet" (di dalam E1)
E8. Class "NetSimPacket"
E9. Class "PhysicalMedium"
E10. Operation "addNode" (di dalam E9)
E11. Operation "removeNode" (di dalam E9)
E12. Operation "processPollerEvents" (di dalam E9)
E13. Operation "checkNodeRegistrationTimeout" (di dalam E9)
E14. Operation "interval" (di dalam E9)
E15. Operation "start" (di dalam E9)
E16. Operation "stop" (di dalam E9)
E17. Operation "run" (di dalam E9)
E18. Operation "txCollisionCheck" (di dalam E9)
E19. Operation "addNodeToCcaList" (di dalam E9)
E20. Operation "addNodeToTxList" (di dalam E9)
E21. Operation "removeNodeFromTxList" (di dalam E9)
E22. Operation "processCcaList" (di dalam E9)
E23. Class "PowerlineMedium"
E24. Operation "addNode" (di dalam E23)
E25. Operation "removeNode" (di dalam E23)
E26. Operation "txCollisionCheck" (di dalam E23)
E27. Class "WirelessMedium"
E28. Operation "addNode" (di dalam E27)
E29. Operation "removeNode" (di dalam E27)
E30. Operation "txCollisionCheck" (di dalam E27)
E31. Class "HanaduNode"
E32. Class "WirelessNode"
E33. Class "DeviceNode"
E34. Class "NetworkSimulator_pimpl"
E35. Class "ServerSocket"
E36. Class "PhysicalMedium_pimpl"
E37. Class "unordered_map<uint64_t, DeviceNode *>"
E38. Class "list<DeviceNode *>"

Hubungan:
R1. Generalization dari E23 ke E9
R2. Generalization dari E27 ke E9
R3. Association dengan aggregation=composite dari E34 ke E23 "plcMedium"
R4. Association dengan aggregation=composite dari E34 ke E27 "wlMedium"
R5. Generalization dari E31 ke E33
R6. Generalization dari E32 ke E33
R7. Association dengan aggregation=composite dari E1 ke E34 "pimpl"
R8. Association dengan aggregation=composite dari E34 ke E35 "hanServer"
R9. Association dari E34 ke E35 "airServer"
R10. Association dengan aggregation=composite dari E9 ke E36 "pimpl"
R11. Association dari E37 ke E33 "contains"
R12. Association dengan aggregation=composite dari E36 ke E37 "nodeHashMap"
R13. Association dengan aggregation=composite dari E36 ke E37 "regListMap"
R14. Association dengan aggregation=shared dari E33 ke E8 "txPkt"
R15. Association dengan aggregation=composite dari E38 ke E33 "contains"
R16. Association dengan aggregation=composite dari E36 ke E38 "ccaList"
R17. Association dengan aggregation=composite dari E36 ke E38 "txList"
