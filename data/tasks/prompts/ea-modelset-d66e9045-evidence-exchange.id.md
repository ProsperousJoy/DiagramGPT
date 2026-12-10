Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 11 elemen dan 10 hubungan.
Judul: evidence-exchange

Elemen:
E1. ApplicationFunction "Evidence Exchange"
E2. ApplicationFunction "Routing Metadata Discovery"
E3. ApplicationFunction "Signature Creation"
E4. ApplicationFunction "Document Packaging"
E5. ApplicationFunction "Message Exchange"
E6. ApplicationFunction "Capability Lookup"
E7. DataObject "Transport Container"
E8. DataObject "Document Container" (di dalam E7)
E9. DataObject "Routing Metadata" (di dalam E7)
E10. DataObject "Signature" (di dalam E8)
E11. DataObject "Document" (di dalam E8)

Hubungan:
R1. Aggregation dari E1 ke E4
R2. Access dengan accessType=Read dari E1 ke E9
R3. Access dengan accessType=Write dari E1 ke E7
R4. Serving dari E3 ke E1
R5. Access dengan accessType=Write dari E3 ke E10
R6. Serving dari E5 ke E1
R7. Access dengan accessType=Read dari E5 ke E7
R8. Access dengan accessType=Write dari E4 ke E8
R9. Serving dari E6 ke E2
R10. Access dengan accessType=Write dari E6 ke E9
