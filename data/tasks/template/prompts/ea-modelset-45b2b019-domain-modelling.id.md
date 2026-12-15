Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 13 elemen dan 11 hubungan.
Judul: Domain Modelling

Elemen:
E1. Label "The Sales and Mfg domains may have different semantics for "customer""
E2. Grouping "Sales Domain"
E3. Grouping "Manufacturing Domain"
E4. Artifact "??? cust"
E5. DataObject "Customer" (di dalam E2)
E6. DataObject "Customer" (di dalam E3)
E7. ApplicationInterface "Mfg-Sales Interface"
E8. ApplicationInterface "Sales Interface"
E9. ApplicationInterface "Mfg Interface"
E10. Artifact "sales cust"
E11. Label "Through domain modelling one recognizes that semantic differences may exists between business domains. It is important to capture these semantics to make an educated decision how to implement it in the Conceptual Model. This decision will influence your message structures and analytics."
E12. Artifact "mfg cust"
E13. Grouping "Fulfillment Domain"

Hubungan:
R1. Serving dari E2 ke E8 "serves"
R2. Triggering dari E2 ke E7 "request"
R3. Triggering dari E13 ke E8 "request"
R4. Triggering dari E13 ke E9 "request"
R5. Serving dari E3 ke E7 "serves"
R6. Serving dari E3 ke E9 "serves"
R7. Association dari E4 ke E7
R8. Association dari E12 ke E9
R9. Association dari E10 ke E8
R10. Line dari E1 ke E2
R11. Line dari E1 ke E3
