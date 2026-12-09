Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 44 elements and 30 relationships.
Title: NEO Architecture Reference Model v2.6

Elements:
E1. Container "NEO Virtual Machine"
E2. Container "NEO Developer Environment"
E3. TechnologyService "ExecutionEngine" (inside E1)
E4. SystemSoftware "Visual Studio" (inside E2)
E5. TechnologyFunction "NeoContractPlugin" (inside E2)
E6. TechnologyFunction "CurrentContext : ExecutionContext" (inside E3)
E7. DataObject "InstructionPointer" (inside E6)
E8. DataObject "Script" (inside E6)
E9. SystemSoftware "csc.exe" (inside E2)
E10. SystemSoftware "neon.exe" (inside E2)
E11. Artifact "HelloWorld.map (debugger info)" (inside E2)
E12. DataObject "NextInstruction" (inside E6)
E13. DataObject "ScriptHash" (inside E6)
E14. Artifact "HelloWorld.cs (C#)" (inside E2)
E15. Artifact "HelloWorld.dll (MSIL)" (inside E2)
E16. Artifact "HelloWorld.avm (AVM Script (byte code))" (inside E2)
E17. Artifact "Second File" (inside E2)
E18. Artifact "Third File" (inside E2)
E19. DataObject "VMState" (inside E3)
E20. DataObject "CallingHashScript, EntryHashScript, ExecutingHashScript" (inside E3)
E21. SystemSoftware "neod.exe (NEO Debugger)" (inside E2)
E22. DataObject "EvaluationStack" (inside E3)
E23. SystemSoftware "neo-gui.exe (developer)" (inside E2)
E24. DataObject "AltStack" (inside E3)
E25. DataObject "Debugger" (inside E3)
E26. SystemSoftware "NEO VM" (inside E2)
E27. TechnologyService "Execution Engine" (inside E26)
E28. TechnologyService "InteropService" (inside E1)
E29. TechnologyService "Account Service" (inside E1)
E30. TechnologyService "Asset Service" (inside E1)
E31. TechnologyService "Block Service" (inside E1)
E32. TechnologyService "Blockchain Service" (inside E1)
E33. TechnologyService "Contract Service" (inside E1)
E34. TechnologyService "Header Service" (inside E1)
E35. TechnologyService "Runtime Service" (inside E1)
E36. TechnologyService "Storage Service" (inside E1)
E37. TechnologyService "Transaction Service" (inside E1)
E38. TechnologyService "Transaction Attributes Service" (inside E1)
E39. TechnologyService "Transaction Output Service" (inside E1)
E40. TechnologyService "Transaction Input Service" (inside E1)
E41. TechnologyService "Validator Service" (inside E1)
E42. Artifact "Other State" (inside E1)
E43. Artifact "Blockchain State (Distributed Ledger)" (inside E1)
E44. TechnologyService "Host Operating System Services"

Relationships:
R1. Access with accessType=Write from E9 to E15
R2. Access with accessType=Write from E9 to E14
R3. Access with accessType=Write from E10 to E15
R4. Access with accessType=Write from E10 to E16
R5. Access with accessType=Write from E10 to E11
R6. Access with accessType=Write from E23 to E16
R7. Access with accessType=Write from E23 to E8 "AVM Script (byte code)"
R8. Triggering from E5 to E10
R9. Access with accessType=Write from E21 to E11
R10. Access with accessType=Write from E21 to E16
R11. Composition from E21 to E26
R12. Aggregation from E4 to E9
R13. Aggregation from E4 to E10
R14. Triggering from E4 to E5
R15. Access with accessType=Write from E4 to E14
R16. Aggregation from E3 to E28
R17. Aggregation from E28 to E29
R18. Aggregation from E28 to E30
R19. Aggregation from E28 to E31
R20. Aggregation from E28 to E32
R21. Aggregation from E28 to E33
R22. Aggregation from E28 to E34
R23. Aggregation from E28 to E35
R24. Aggregation from E28 to E36
R25. Aggregation from E28 to E37
R26. Aggregation from E28 to E38
R27. Aggregation from E28 to E39
R28. Aggregation from E28 to E40
R29. Aggregation from E28 to E41
R30. Access with accessType=Write from E32 to E43
