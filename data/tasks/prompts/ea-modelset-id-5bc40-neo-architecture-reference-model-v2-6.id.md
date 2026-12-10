Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 44 elemen dan 30 hubungan.
Judul: NEO Architecture Reference Model v2.6

Elemen:
E1. Container "NEO Virtual Machine"
E2. Container "NEO Developer Environment"
E3. TechnologyService "ExecutionEngine" (di dalam E1)
E4. SystemSoftware "Visual Studio" (di dalam E2)
E5. TechnologyFunction "NeoContractPlugin" (di dalam E2)
E6. TechnologyFunction "CurrentContext : ExecutionContext" (di dalam E3)
E7. DataObject "InstructionPointer" (di dalam E6)
E8. DataObject "Script" (di dalam E6)
E9. SystemSoftware "csc.exe" (di dalam E2)
E10. SystemSoftware "neon.exe" (di dalam E2)
E11. Artifact "HelloWorld.map (debugger info)" (di dalam E2)
E12. DataObject "NextInstruction" (di dalam E6)
E13. DataObject "ScriptHash" (di dalam E6)
E14. Artifact "HelloWorld.cs (C#)" (di dalam E2)
E15. Artifact "HelloWorld.dll (MSIL)" (di dalam E2)
E16. Artifact "HelloWorld.avm (AVM Script (byte code))" (di dalam E2)
E17. Artifact "Second File" (di dalam E2)
E18. Artifact "Third File" (di dalam E2)
E19. DataObject "VMState" (di dalam E3)
E20. DataObject "CallingHashScript, EntryHashScript, ExecutingHashScript" (di dalam E3)
E21. SystemSoftware "neod.exe (NEO Debugger)" (di dalam E2)
E22. DataObject "EvaluationStack" (di dalam E3)
E23. SystemSoftware "neo-gui.exe (developer)" (di dalam E2)
E24. DataObject "AltStack" (di dalam E3)
E25. DataObject "Debugger" (di dalam E3)
E26. SystemSoftware "NEO VM" (di dalam E2)
E27. TechnologyService "Execution Engine" (di dalam E26)
E28. TechnologyService "InteropService" (di dalam E1)
E29. TechnologyService "Account Service" (di dalam E1)
E30. TechnologyService "Asset Service" (di dalam E1)
E31. TechnologyService "Block Service" (di dalam E1)
E32. TechnologyService "Blockchain Service" (di dalam E1)
E33. TechnologyService "Contract Service" (di dalam E1)
E34. TechnologyService "Header Service" (di dalam E1)
E35. TechnologyService "Runtime Service" (di dalam E1)
E36. TechnologyService "Storage Service" (di dalam E1)
E37. TechnologyService "Transaction Service" (di dalam E1)
E38. TechnologyService "Transaction Attributes Service" (di dalam E1)
E39. TechnologyService "Transaction Output Service" (di dalam E1)
E40. TechnologyService "Transaction Input Service" (di dalam E1)
E41. TechnologyService "Validator Service" (di dalam E1)
E42. Artifact "Other State" (di dalam E1)
E43. Artifact "Blockchain State (Distributed Ledger)" (di dalam E1)
E44. TechnologyService "Host Operating System Services"

Hubungan:
R1. Access dengan accessType=Write dari E9 ke E15
R2. Access dengan accessType=Write dari E9 ke E14
R3. Access dengan accessType=Write dari E10 ke E15
R4. Access dengan accessType=Write dari E10 ke E16
R5. Access dengan accessType=Write dari E10 ke E11
R6. Access dengan accessType=Write dari E23 ke E16
R7. Access dengan accessType=Write dari E23 ke E8 "AVM Script (byte code)"
R8. Triggering dari E5 ke E10
R9. Access dengan accessType=Write dari E21 ke E11
R10. Access dengan accessType=Write dari E21 ke E16
R11. Composition dari E21 ke E26
R12. Aggregation dari E4 ke E9
R13. Aggregation dari E4 ke E10
R14. Triggering dari E4 ke E5
R15. Access dengan accessType=Write dari E4 ke E14
R16. Aggregation dari E3 ke E28
R17. Aggregation dari E28 ke E29
R18. Aggregation dari E28 ke E30
R19. Aggregation dari E28 ke E31
R20. Aggregation dari E28 ke E32
R21. Aggregation dari E28 ke E33
R22. Aggregation dari E28 ke E34
R23. Aggregation dari E28 ke E35
R24. Aggregation dari E28 ke E36
R25. Aggregation dari E28 ke E37
R26. Aggregation dari E28 ke E38
R27. Aggregation dari E28 ke E39
R28. Aggregation dari E28 ke E40
R29. Aggregation dari E28 ke E41
R30. Access dengan accessType=Write dari E32 ke E43
