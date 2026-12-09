Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 26 elemen dan 24 hubungan.
Judul: NEO Node Architecture Reference Model 2.7

Elemen:
E1. Container "NEO Node"
E2. TechnologyService "NEO Node" (di dalam E1)
E3. SystemSoftware "neo-cli.exe" (di dalam E1)
E4. TechnologyInterface "CLI Console" (di dalam E2)
E5. TechnologyInterface "RPC/HTTP Endpoint" (di dalam E2)
E6. TechnologyService "Consensus Service" (di dalam E2)
E7. SystemSoftware "neo.dll (Neo, Neo.Consensus, Neo.Core, Neo.Implementations.Blockchains.LevelDB, Neo.Network, Neo.Network.RPC)" (di dalam E1)
E8. TechnologyService "Main Service" (di dalam E2)
E9. TechnologyService "RpcServer Service" (di dalam E2)
E10. TechnologyService "Console Service" (di dalam E2)
E11. TechnologyService "Wallet Service" (di dalam E2)
E12. TechnologyService "LocalNode Service" (di dalam E2)
E13. Container "NEO Virtual Machine" (di dalam E1)
E14. TechnologyService "Application Engine" (di dalam E2)
E15. TechnologyFunction "Execution Engine" (di dalam E13)
E16. TechnologyService "InteropService" (di dalam E2)
E17. SystemSoftware "neo.vm.dll (Neo.VM)" (di dalam E1)
E18. TechnologyService "Account Service" (di dalam E2)
E19. TechnologyService "Contract Service" (di dalam E2)
E20. TechnologyService "Blockchain Service" (di dalam E2)
E21. TechnologyService "Asset Service" (di dalam E2)
E22. TechnologyService "Storage Service" (di dalam E2)
E23. TechnologyService "LevelDB Service" (di dalam E2)
E24. SystemSoftware "LevelDB.dll" (di dalam E1)
E25. Container "ChainDB Folder" (di dalam E1)
E26. Artifact "LevelDB Files" (di dalam E25)

Hubungan:
R1. Aggregation dari E12 ke E14
R2. Serving dari E12 ke E9
R3. Association dari E8 ke E4
R4. Specialization dari E8 ke E10
R5. Association dari E9 ke E5
R6. Access dengan accessType=Write dari E23 ke E26
R7. Serving dari E23 ke E20
R8. Serving dari E20 ke E9
R9. Aggregation dari E16 ke E20
R10. Serving dari E16 ke E14
R11. Aggregation dari E16 ke E19
R12. Aggregation dari E16 ke E22
R13. Aggregation dari E16 ke E18
R14. Aggregation dari E16 ke E21
R15. Serving dari E14 ke E9
R16. Serving dari E11 ke E9
R17. Realization dari E24 ke E23
R18. Realization dari E3 ke E2
R19. Realization dari E7 ke E12
R20. Realization dari E7 ke E6
R21. Realization dari E7 ke E9
R22. Realization dari E7 ke E20
R23. Serving dari E15 ke E14
R24. Realization dari E17 ke E15
