Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 26 elements and 24 relationships.
Title: NEO Node Architecture Reference Model 2.7

Elements:
E1. Container "NEO Node"
E2. TechnologyService "NEO Node" (inside E1)
E3. SystemSoftware "neo-cli.exe" (inside E1)
E4. TechnologyInterface "CLI Console" (inside E2)
E5. TechnologyInterface "RPC/HTTP Endpoint" (inside E2)
E6. TechnologyService "Consensus Service" (inside E2)
E7. SystemSoftware "neo.dll (Neo, Neo.Consensus, Neo.Core, Neo.Implementations.Blockchains.LevelDB, Neo.Network, Neo.Network.RPC)" (inside E1)
E8. TechnologyService "Main Service" (inside E2)
E9. TechnologyService "RpcServer Service" (inside E2)
E10. TechnologyService "Console Service" (inside E2)
E11. TechnologyService "Wallet Service" (inside E2)
E12. TechnologyService "LocalNode Service" (inside E2)
E13. Container "NEO Virtual Machine" (inside E1)
E14. TechnologyService "Application Engine" (inside E2)
E15. TechnologyFunction "Execution Engine" (inside E13)
E16. TechnologyService "InteropService" (inside E2)
E17. SystemSoftware "neo.vm.dll (Neo.VM)" (inside E1)
E18. TechnologyService "Account Service" (inside E2)
E19. TechnologyService "Contract Service" (inside E2)
E20. TechnologyService "Blockchain Service" (inside E2)
E21. TechnologyService "Asset Service" (inside E2)
E22. TechnologyService "Storage Service" (inside E2)
E23. TechnologyService "LevelDB Service" (inside E2)
E24. SystemSoftware "LevelDB.dll" (inside E1)
E25. Container "ChainDB Folder" (inside E1)
E26. Artifact "LevelDB Files" (inside E25)

Relationships:
R1. Aggregation from E12 to E14
R2. Serving from E12 to E9
R3. Association from E8 to E4
R4. Specialization from E8 to E10
R5. Association from E9 to E5
R6. Access with accessType=Write from E23 to E26
R7. Serving from E23 to E20
R8. Serving from E20 to E9
R9. Aggregation from E16 to E20
R10. Serving from E16 to E14
R11. Aggregation from E16 to E19
R12. Aggregation from E16 to E22
R13. Aggregation from E16 to E18
R14. Aggregation from E16 to E21
R15. Serving from E14 to E9
R16. Serving from E11 to E9
R17. Realization from E24 to E23
R18. Realization from E3 to E2
R19. Realization from E7 to E12
R20. Realization from E7 to E6
R21. Realization from E7 to E9
R22. Realization from E7 to E20
R23. Serving from E15 to E14
R24. Realization from E17 to E15
