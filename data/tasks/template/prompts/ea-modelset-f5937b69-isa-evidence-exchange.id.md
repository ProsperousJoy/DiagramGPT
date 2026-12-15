Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 15 elemen dan 14 hubungan.
Judul: isa-evidence-exchange

Elemen:
E1. DataObject "Evidence Request"
E2. DataObject "Evidence"
E3. DataObject "Evidence Document"
E4. ApplicationFunction "Evidence Exchange"
E5. ApplicationFunction "Signature Creation"
E6. ApplicationFunction "Document Packaging"
E7. ApplicationFunction "Message Exchange"
E8. DataObject "Transport Container"
E9. ApplicationComponent "eSignature"
E10. DataObject "Document Container" (di dalam E8)
E11. ApplicationComponent "Access Point"
E12. DataObject "Signature" (di dalam E10)
E13. DataObject "Document" (di dalam E10)
E14. ApplicationInterface "Backend Interface"
E15. DataObject "Routing Metadata" (di dalam E8)

Hubungan:
R1. Aggregation dari E4 ke E6
R2. Access dengan accessType=Write dari E4 ke E8
R3. Access dengan accessType=Read dari E4 ke E3
R4. Serving dari E5 ke E4
R5. Access dengan accessType=Write dari E5 ke E12
R6. Access dengan accessType=Write dari E6 ke E10
R7. Serving dari E7 ke E4
R8. Access dengan accessType=Read dari E7 ke E8
R9. Assignment dari E9 ke E5
R10. Assignment dari E11 ke E7
R11. Composition dari E11 ke E14
R12. Specialization dari E2 ke E3
R13. Specialization dari E1 ke E3
R14. Specialization dari E3 ke E13
