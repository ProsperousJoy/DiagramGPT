Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 38 elemen dan 29 hubungan.
Judul: NEO Architecture Reference Model v2.0

Elemen:
E1. Container "NEO Virtual Machine"
E2. Container "NEO Developer Environment"
E3. SystemSoftware "Visual Studio" (di dalam E2)
E4. TechnologyFunction "NeoContractPlugin" (di dalam E2)
E5. TechnologyService "ExecutionEngine" (di dalam E1)
E6. TechnologyFunction "CurrentContext : ExecutionContext" (di dalam E5)
E7. DataObject "InstructionPointer" (di dalam E6)
E8. DataObject "Script" (di dalam E6)
E9. SystemSoftware "csc.exe" (di dalam E2)
E10. SystemSoftware "neon.exe" (di dalam E2)
E11. Artifact "HelloWorld.map (debugger info)" (di dalam E2)
E12. Artifact "HelloWorld.cs (C#)" (di dalam E2)
E13. Artifact "HelloWorld.dll (MSIL)" (di dalam E2)
E14. Artifact "HelloWorld.avm (AVM Script (byte code))" (di dalam E2)
E15. DataObject "EvaluationStack" (di dalam E5)
E16. DataObject "CallingHashScript, EntryHashScript, ExecutingHashScript" (di dalam E5)
E17. DataObject "Debugger" (di dalam E5)
E18. SystemSoftware "neo-gui.exe (developer)" (di dalam E2)
E19. SystemSoftware "neod.exe (NEO Debugger)" (di dalam E2)
E20. DataObject "VMState" (di dalam E5)
E21. TechnologyService "InteropService" (di dalam E1)
E22. TechnologyService "Account Service" (di dalam E1)
E23. TechnologyService "Asset Service" (di dalam E1)
E24. TechnologyService "Block Service" (di dalam E1)
E25. TechnologyService "Blockchain Service" (di dalam E1)
E26. TechnologyService "Contract Service" (di dalam E1)
E27. TechnologyService "Header Service" (di dalam E1)
E28. TechnologyService "Runtime Service" (di dalam E1)
E29. TechnologyService "Storage Service" (di dalam E1)
E30. TechnologyService "Transaction Service" (di dalam E1)
E31. TechnologyService "Transaction Attributes Service" (di dalam E1)
E32. TechnologyService "Transaction Output Service" (di dalam E1)
E33. TechnologyService "Transaction Input Service" (di dalam E1)
E34. TechnologyService "Validator Service" (di dalam E1)
E35. Artifact "Other State" (di dalam E1)
E36. Artifact "Blockchain State (Distributed Ledger)" (di dalam E1)
E37. Label "References 1. https://github.com/neo-project/neo/blob/bf2c10598e78fa65ad3c06d181b72f33f5d7f012/neo/SmartContract/ApplicationEngine.cs#L433 2. Visual Studio Object Browser: NEO Assemblies 3. neo-debugger project"
E38. TechnologyService "Host Operating System Services"

Hubungan:
R1. Access dengan accessType=Write dari E9 ke E13
R2. Access dengan accessType=Write dari E9 ke E12
R3. Access dengan accessType=Write dari E10 ke E13
R4. Access dengan accessType=Write dari E10 ke E14
R5. Access dengan accessType=Write dari E10 ke E11
R6. Access dengan accessType=Write dari E18 ke E14
R7. Access dengan accessType=Write dari E18 ke E8 "AVM Script (byte code)"
R8. Triggering dari E4 ke E10
R9. Access dengan accessType=Write dari E19 ke E11
R10. Access dengan accessType=Write dari E19 ke E14
R11. Aggregation dari E3 ke E9
R12. Aggregation dari E3 ke E10
R13. Triggering dari E3 ke E4
R14. Access dengan accessType=Write dari E3 ke E12
R15. Aggregation dari E5 ke E21
R16. Aggregation dari E21 ke E22
R17. Aggregation dari E21 ke E23
R18. Aggregation dari E21 ke E24
R19. Aggregation dari E21 ke E25
R20. Aggregation dari E21 ke E26
R21. Aggregation dari E21 ke E27
R22. Aggregation dari E21 ke E28
R23. Aggregation dari E21 ke E29
R24. Aggregation dari E21 ke E30
R25. Aggregation dari E21 ke E31
R26. Aggregation dari E21 ke E32
R27. Aggregation dari E21 ke E33
R28. Aggregation dari E21 ke E34
R29. Access dengan accessType=Write dari E25 ke E36
