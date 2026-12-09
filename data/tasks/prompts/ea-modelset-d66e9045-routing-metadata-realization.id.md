Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 12 hubungan.
Judul: routing-metadata-realization

Elemen:
E1. ApplicationFunction "Evidence Exchange"
E2. ApplicationFunction "Routing Metadata Discovery"
E3. ApplicationFunction "Data Provider Discovery"
E4. DataObject "Transport Container"
E5. ApplicationFunction "Capability Lookup"
E6. ApplicationFunction "Dynamic Service Location"
E7. ApplicationFunction "Participant Lookup"
E8. ApplicationFunction "Document Packaging"
E9. DataObject "Routing Metadata" (di dalam E4)
E10. DataObject "Capability Service Location"
E11. DataObject "Participant Identifier"
E12. DataObject "Document Container" (di dalam E4)

Hubungan:
R1. Serving dari E5 ke E2
R2. Access dengan accessType=Write dari E5 ke E9
R3. Access dengan accessType=Read dari E5 ke E10
R4. Access dengan accessType=Read dari E5 ke E11
R5. Serving dari E6 ke E2
R6. Access dengan accessType=Write dari E6 ke E10
R7. Aggregation dari E1 ke E8
R8. Access dengan accessType=Read dari E1 ke E9
R9. Access dengan accessType=Write dari E1 ke E4
R10. Access dengan accessType=Write dari E8 ke E12
R11. Serving dari E7 ke E3
R12. Access dengan accessType=Write dari E7 ke E11
