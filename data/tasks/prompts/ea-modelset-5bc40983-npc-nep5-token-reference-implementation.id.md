Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 15 elemen dan 1 hubungan.
Judul: NPC NEP5 Token Reference Implementation

Elemen:
E1. Container "NPCNEP5Contract : SmartContract"
E2. DataObject "NPCNEP5Base" (di dalam E1)
E3. DataObject "NPCNEP5LedgerEntry" (di dalam E1)
E4. DataObject "_name" (di dalam E2)
E5. DataObject "_lastTxTimestamp" (di dalam E3)
E6. DataObject "_symbol" (di dalam E2)
E7. DataObject "_debitCreditAmount" (di dalam E3)
E8. DataObject "_decimals" (di dalam E2)
E9. DataObject "_balance" (di dalam E3)
E10. DataObject "_totalSupply" (di dalam E2)
E11. Container "NEO Blockchain Storage"
E12. Artifact "NPCNEP5LedgerEntry" (di dalam E11)
E13. Artifact "_lastTxTimestamp" (di dalam E12)
E14. Artifact "_debitCreditAmount" (di dalam E12)
E15. Artifact "_balance" (di dalam E12)

Hubungan:
R1. Realization dari E12 ke E3 "Realizes"
