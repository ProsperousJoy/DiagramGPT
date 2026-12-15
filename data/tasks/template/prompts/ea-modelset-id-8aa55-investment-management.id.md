Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 15 elemen dan 7 hubungan.
Judul: Investment Management

Elemen:
E1. Label "ESDC's Investment Management https://iservice.prv/eng/finance/ipprocess/index.shtml"
E2. BusinessObject "Project (Business Object)"
E3. BusinessObject "Acquired Service (Business Object)"
E4. BusinessObject "Asset (Business Object)"
E5. Label "2022-01-12"
E6. BusinessProcess "Major Project >$5M (Business Process)"
E7. BusinessProcess "Project Size Identification (Business Process)"
E8. BusinessProcess "Major Project $2.5M to $5M (Business Process)"
E9. AndJunction "Junction"
E10. BusinessProcess "Identify Investment Type (Business Process)"
E11. BusinessEvent "Investment Need Identified (Business Event)"
E12. BusinessProcess "Major Project Up To $2.5M (Business Process)"
E13. AndJunction "Junction"
E14. Node "Node"
E15. Facility "Facility"

Hubungan:
R1. Triggering dari E11 ke E10
R2. Triggering dari E13 ke E7 "PROJECT"
R3. Triggering dari E10 ke E13
R4. Triggering dari E7 ke E9
R5. Triggering dari E9 ke E6
R6. Triggering dari E9 ke E8
R7. Triggering dari E9 ke E12
