Draw the following UML diagram in UML XMI. It has 38 elements and 17 relationships.
Title: x6losim Class Diagram

Elements:
E1. Class "NetworkSimulator"
E2. Operation "start" (inside E1)
E3. Operation "stop" (inside E1)
E4. Operation "getUnblocker" (inside E1)
E5. Operation "getClockId" (inside E1)
E6. Operation "acceptConnections" (inside E1)
E7. Operation "setupAcceptFdSet" (inside E1)
E8. Class "NetSimPacket"
E9. Class "PhysicalMedium"
E10. Operation "addNode" (inside E9)
E11. Operation "removeNode" (inside E9)
E12. Operation "processPollerEvents" (inside E9)
E13. Operation "checkNodeRegistrationTimeout" (inside E9)
E14. Operation "interval" (inside E9)
E15. Operation "start" (inside E9)
E16. Operation "stop" (inside E9)
E17. Operation "run" (inside E9)
E18. Operation "txCollisionCheck" (inside E9)
E19. Operation "addNodeToCcaList" (inside E9)
E20. Operation "addNodeToTxList" (inside E9)
E21. Operation "removeNodeFromTxList" (inside E9)
E22. Operation "processCcaList" (inside E9)
E23. Class "PowerlineMedium"
E24. Operation "addNode" (inside E23)
E25. Operation "removeNode" (inside E23)
E26. Operation "txCollisionCheck" (inside E23)
E27. Class "WirelessMedium"
E28. Operation "addNode" (inside E27)
E29. Operation "removeNode" (inside E27)
E30. Operation "txCollisionCheck" (inside E27)
E31. Class "HanaduNode"
E32. Class "WirelessNode"
E33. Class "DeviceNode"
E34. Class "NetworkSimulator_pimpl"
E35. Class "ServerSocket"
E36. Class "PhysicalMedium_pimpl"
E37. Class "unordered_map<uint64_t, DeviceNode *>"
E38. Class "list<DeviceNode *>"

Relationships:
R1. Generalization from E23 to E9
R2. Generalization from E27 to E9
R3. Association with aggregation=composite from E34 to E23 "plcMedium"
R4. Association with aggregation=composite from E34 to E27 "wlMedium"
R5. Generalization from E31 to E33
R6. Generalization from E32 to E33
R7. Association with aggregation=composite from E1 to E34 "pimpl"
R8. Association with aggregation=composite from E34 to E35 "hanServer"
R9. Association from E34 to E35 "airServer"
R10. Association with aggregation=composite from E9 to E36 "pimpl"
R11. Association from E37 to E33 "contains"
R12. Association with aggregation=composite from E36 to E37 "nodeHashMap"
R13. Association with aggregation=composite from E36 to E37 "regListMap"
R14. Association with aggregation=shared from E33 to E8 "txPkt"
R15. Association with aggregation=composite from E38 to E33 "contains"
R16. Association with aggregation=composite from E36 to E38 "ccaList"
R17. Association with aggregation=composite from E36 to E38 "txList"
