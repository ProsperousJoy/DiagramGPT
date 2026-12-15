Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 38 elements and 29 relationships.
Title: NEO Architecture Reference Model v2.0

Elements:
E1. Container "NEO Virtual Machine"
E2. Container "NEO Developer Environment"
E3. SystemSoftware "Visual Studio" (inside E2)
E4. TechnologyFunction "NeoContractPlugin" (inside E2)
E5. TechnologyService "ExecutionEngine" (inside E1)
E6. TechnologyFunction "CurrentContext : ExecutionContext" (inside E5)
E7. DataObject "InstructionPointer" (inside E6)
E8. DataObject "Script" (inside E6)
E9. SystemSoftware "csc.exe" (inside E2)
E10. SystemSoftware "neon.exe" (inside E2)
E11. Artifact "HelloWorld.map (debugger info)" (inside E2)
E12. Artifact "HelloWorld.cs (C#)" (inside E2)
E13. Artifact "HelloWorld.dll (MSIL)" (inside E2)
E14. Artifact "HelloWorld.avm (AVM Script (byte code))" (inside E2)
E15. DataObject "EvaluationStack" (inside E5)
E16. DataObject "CallingHashScript, EntryHashScript, ExecutingHashScript" (inside E5)
E17. DataObject "Debugger" (inside E5)
E18. SystemSoftware "neo-gui.exe (developer)" (inside E2)
E19. SystemSoftware "neod.exe (NEO Debugger)" (inside E2)
E20. DataObject "VMState" (inside E5)
E21. TechnologyService "InteropService" (inside E1)
E22. TechnologyService "Account Service" (inside E1)
E23. TechnologyService "Asset Service" (inside E1)
E24. TechnologyService "Block Service" (inside E1)
E25. TechnologyService "Blockchain Service" (inside E1)
E26. TechnologyService "Contract Service" (inside E1)
E27. TechnologyService "Header Service" (inside E1)
E28. TechnologyService "Runtime Service" (inside E1)
E29. TechnologyService "Storage Service" (inside E1)
E30. TechnologyService "Transaction Service" (inside E1)
E31. TechnologyService "Transaction Attributes Service" (inside E1)
E32. TechnologyService "Transaction Output Service" (inside E1)
E33. TechnologyService "Transaction Input Service" (inside E1)
E34. TechnologyService "Validator Service" (inside E1)
E35. Artifact "Other State" (inside E1)
E36. Artifact "Blockchain State (Distributed Ledger)" (inside E1)
E37. Label "References 1. https://github.com/neo-project/neo/blob/bf2c10598e78fa65ad3c06d181b72f33f5d7f012/neo/SmartContract/ApplicationEngine.cs#L433 2. Visual Studio Object Browser: NEO Assemblies 3. neo-debugger project"
E38. TechnologyService "Host Operating System Services"

Relationships:
R1. Access with accessType=Write from E9 to E13
R2. Access with accessType=Write from E9 to E12
R3. Access with accessType=Write from E10 to E13
R4. Access with accessType=Write from E10 to E14
R5. Access with accessType=Write from E10 to E11
R6. Access with accessType=Write from E18 to E14
R7. Access with accessType=Write from E18 to E8 "AVM Script (byte code)"
R8. Triggering from E4 to E10
R9. Access with accessType=Write from E19 to E11
R10. Access with accessType=Write from E19 to E14
R11. Aggregation from E3 to E9
R12. Aggregation from E3 to E10
R13. Triggering from E3 to E4
R14. Access with accessType=Write from E3 to E12
R15. Aggregation from E5 to E21
R16. Aggregation from E21 to E22
R17. Aggregation from E21 to E23
R18. Aggregation from E21 to E24
R19. Aggregation from E21 to E25
R20. Aggregation from E21 to E26
R21. Aggregation from E21 to E27
R22. Aggregation from E21 to E28
R23. Aggregation from E21 to E29
R24. Aggregation from E21 to E30
R25. Aggregation from E21 to E31
R26. Aggregation from E21 to E32
R27. Aggregation from E21 to E33
R28. Aggregation from E21 to E34
R29. Access with accessType=Write from E25 to E36
