Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 49 elements and 5 relationships.
Title: NPC NEP5R Reference Implementation

Elements:
E1. Container "NEP5RContract : SmartContract"
E2. DataObject "NPCNEP5Base" (inside E1)
E3. DataObject "NPCNEP5LedgerEntry" (inside E1)
E4. DataObject "NeoCounter" (inside E1)
E5. DataObject "NPCContributor" (inside E1)
E6. DataObject "NPCNEP5Requisition" (inside E1)
E7. DataObject "REL_Contrib_Req" (inside E1)
E8. DataObject "_name" (inside E2)
E9. DataObject "_lastTxTimestamp" (inside E3)
E10. DataObject "_currentNumber" (inside E4)
E11. DataObject "_name" (inside E5)
E12. DataObject "_fromScriptHash" (inside E6)
E13. DataObject "_reqIndex" (inside E7)
E14. DataObject "_symbol" (inside E2)
E15. DataObject "_debitCreditAmount" (inside E3)
E16. DataObject "_title" (inside E5)
E17. DataObject "_toScriptHash" (inside E6)
E18. DataObject "_decimals" (inside E2)
E19. DataObject "_balance" (inside E3)
E20. DataObject "_approverScriptHash" (inside E5)
E21. DataObject "_encryptedBlobURI" (inside E6)
E22. DataObject "_totalSupply" (inside E2)
E23. DataObject "_reqPublicKey" (inside E5)
E24. DataObject "_workflowState" (inside E6)
E25. Container "NEO Blockchain Storage"
E26. Artifact "NPCNEP5Requisition.avm [NEO VM byte code file]" (inside E25)
E27. Artifact "NPCNEP5LedgerEntry" (inside E25)
E28. Artifact "NeoCounter" (inside E25)
E29. Artifact "NPCContributor" (inside E25)
E30. Artifact "NPCNEP5Requisition" (inside E25)
E31. Artifact "REL_Contrib_Req" (inside E25)
E32. Artifact "_lastTxTimestamp" (inside E27)
E33. Artifact "_currentNumber" (inside E28)
E34. Artifact "_name" (inside E29)
E35. Artifact "_fromScriptHash" (inside E30)
E36. Artifact "_reqIndex" (inside E31)
E37. Artifact "_debitCreditAmount" (inside E27)
E38. Artifact "_title" (inside E29)
E39. Artifact "_toScriptHash" (inside E30)
E40. Artifact "_balance" (inside E27)
E41. Artifact "_approverScriptHash" (inside E29)
E42. Artifact "_encryptedBlobURI" (inside E30)
E43. Artifact "_reqPublicKey" (inside E29)
E44. Artifact "_workflowState" (inside E30)
E45. Artifact "_STA" (inside E27)
E46. Artifact "_STA" (inside E28)
E47. Artifact "_STA" (inside E29)
E48. Artifact "_STA" (inside E30)
E49. Artifact "_STA" (inside E31)

Relationships:
R1. Realization from E27 to E3 "Realizes"
R2. Realization from E28 to E4 "Realizes"
R3. Realization from E29 to E5 "Realizes"
R4. Realization from E30 to E6 "Realizes"
R5. Realization from E31 to E7 "Realizes"
