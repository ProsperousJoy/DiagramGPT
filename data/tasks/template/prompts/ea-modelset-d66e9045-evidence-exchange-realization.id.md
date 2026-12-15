Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 10 hubungan.
Judul: evidence-exchange-realization

Elemen:
E1. ApplicationFunction "Evidence Exchange"
E2. ApplicationFunction "Signature Creation"
E3. ApplicationFunction "Document Packaging"
E4. ApplicationFunction "Message Exchange"
E5. DataObject "Transport Container"
E6. ApplicationComponent "eSignature"
E7. ApplicationComponent "Access Point"
E8. ApplicationInterface "Backend Interface"
E9. DataObject "Document Container" (di dalam E5)
E10. DataObject "Signature" (di dalam E9)
E11. DataObject "Document" (di dalam E9)
E12. DataObject "Routing Metadata" (di dalam E5)

Hubungan:
R1. Aggregation dari E1 ke E3
R2. Access dengan accessType=Write dari E1 ke E5
R3. Serving dari E2 ke E1
R4. Access dengan accessType=Write dari E2 ke E10
R5. Serving dari E4 ke E1
R6. Access dengan accessType=Read dari E4 ke E5
R7. Access dengan accessType=Write dari E3 ke E9
R8. Assignment dari E7 ke E4
R9. Composition dari E7 ke E8
R10. Assignment dari E6 ke E2
