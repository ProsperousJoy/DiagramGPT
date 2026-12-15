Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 49 elemen dan 5 hubungan.
Judul: NPC NEP5R Reference Implementation

Elemen:
E1. Container "NEP5RContract : SmartContract"
E2. DataObject "NPCNEP5Base" (di dalam E1)
E3. DataObject "NPCNEP5LedgerEntry" (di dalam E1)
E4. DataObject "NeoCounter" (di dalam E1)
E5. DataObject "NPCContributor" (di dalam E1)
E6. DataObject "NPCNEP5Requisition" (di dalam E1)
E7. DataObject "REL_Contrib_Req" (di dalam E1)
E8. DataObject "_name" (di dalam E2)
E9. DataObject "_lastTxTimestamp" (di dalam E3)
E10. DataObject "_currentNumber" (di dalam E4)
E11. DataObject "_name" (di dalam E5)
E12. DataObject "_fromScriptHash" (di dalam E6)
E13. DataObject "_reqIndex" (di dalam E7)
E14. DataObject "_symbol" (di dalam E2)
E15. DataObject "_debitCreditAmount" (di dalam E3)
E16. DataObject "_title" (di dalam E5)
E17. DataObject "_toScriptHash" (di dalam E6)
E18. DataObject "_decimals" (di dalam E2)
E19. DataObject "_balance" (di dalam E3)
E20. DataObject "_approverScriptHash" (di dalam E5)
E21. DataObject "_encryptedBlobURI" (di dalam E6)
E22. DataObject "_totalSupply" (di dalam E2)
E23. DataObject "_reqPublicKey" (di dalam E5)
E24. DataObject "_workflowState" (di dalam E6)
E25. Container "NEO Blockchain Storage"
E26. Artifact "NPCNEP5Requisition.avm [NEO VM byte code file]" (di dalam E25)
E27. Artifact "NPCNEP5LedgerEntry" (di dalam E25)
E28. Artifact "NeoCounter" (di dalam E25)
E29. Artifact "NPCContributor" (di dalam E25)
E30. Artifact "NPCNEP5Requisition" (di dalam E25)
E31. Artifact "REL_Contrib_Req" (di dalam E25)
E32. Artifact "_lastTxTimestamp" (di dalam E27)
E33. Artifact "_currentNumber" (di dalam E28)
E34. Artifact "_name" (di dalam E29)
E35. Artifact "_fromScriptHash" (di dalam E30)
E36. Artifact "_reqIndex" (di dalam E31)
E37. Artifact "_debitCreditAmount" (di dalam E27)
E38. Artifact "_title" (di dalam E29)
E39. Artifact "_toScriptHash" (di dalam E30)
E40. Artifact "_balance" (di dalam E27)
E41. Artifact "_approverScriptHash" (di dalam E29)
E42. Artifact "_encryptedBlobURI" (di dalam E30)
E43. Artifact "_reqPublicKey" (di dalam E29)
E44. Artifact "_workflowState" (di dalam E30)
E45. Artifact "_STA" (di dalam E27)
E46. Artifact "_STA" (di dalam E28)
E47. Artifact "_STA" (di dalam E29)
E48. Artifact "_STA" (di dalam E30)
E49. Artifact "_STA" (di dalam E31)

Hubungan:
R1. Realization dari E27 ke E3 "Realizes"
R2. Realization dari E28 ke E4 "Realizes"
R3. Realization dari E29 ke E5 "Realizes"
R4. Realization dari E30 ke E6 "Realizes"
R5. Realization dari E31 ke E7 "Realizes"
