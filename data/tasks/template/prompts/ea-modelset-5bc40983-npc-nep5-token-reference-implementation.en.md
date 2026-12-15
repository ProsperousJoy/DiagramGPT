Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 1 relationships.
Title: NPC NEP5 Token Reference Implementation

Elements:
E1. Container "NPCNEP5Contract : SmartContract"
E2. DataObject "NPCNEP5Base" (inside E1)
E3. DataObject "NPCNEP5LedgerEntry" (inside E1)
E4. DataObject "_name" (inside E2)
E5. DataObject "_lastTxTimestamp" (inside E3)
E6. DataObject "_symbol" (inside E2)
E7. DataObject "_debitCreditAmount" (inside E3)
E8. DataObject "_decimals" (inside E2)
E9. DataObject "_balance" (inside E3)
E10. DataObject "_totalSupply" (inside E2)
E11. Container "NEO Blockchain Storage"
E12. Artifact "NPCNEP5LedgerEntry" (inside E11)
E13. Artifact "_lastTxTimestamp" (inside E12)
E14. Artifact "_debitCreditAmount" (inside E12)
E15. Artifact "_balance" (inside E12)

Relationships:
R1. Realization from E12 to E3 "Realizes"
