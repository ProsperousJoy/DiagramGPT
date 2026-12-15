Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 20 elemen dan 23 hubungan.
Judul: isa-toop-connector-interactions

Elemen:
E1. DataObject "Evidence Request"
E2. DataObject "Evidence"
E3. DataObject "DP Lookup Criteria"
E4. DataObject "DP Information"
E5. DataObject "DP Routing Metadata"
E6. DataObject "Evidence Document"
E7. ApplicationFunction "Data Provider Discovery"
E8. ApplicationFunction "Routing Metadata Discovery"
E9. ApplicationFunction "Evidence Exchange"
E10. ApplicationFunction "Participant Lookup"
E11. ApplicationFunction "Capability Lookup"
E12. ApplicationFunction "Signature Creation"
E13. ApplicationFunction "Document Packaging"
E14. ApplicationFunction "Message Exchange"
E15. DataObject "Transport Container"
E16. DataObject "Participant Information"
E17. DataObject "Routing Metadata" (di dalam E15)
E18. DataObject "Document Container" (di dalam E15)
E19. DataObject "Signature" (di dalam E18)
E20. DataObject "Document" (di dalam E18)

Hubungan:
R1. Access dengan accessType=Write dari E7 ke E4
R2. Access dengan accessType=Read dari E7 ke E3
R3. Access dengan accessType=Read dari E8 ke E4
R4. Access dengan accessType=Write dari E8 ke E5
R5. Access dengan accessType=Read dari E9 ke E6
R6. Access dengan accessType=Read dari E9 ke E5
R7. Aggregation dari E9 ke E13
R8. Access dengan accessType=Write dari E9 ke E15
R9. Specialization dari E4 ke E16
R10. Specialization dari E6 ke E20
R11. Specialization dari E5 ke E17
R12. Serving dari E10 ke E7
R13. Access dengan accessType=Write dari E10 ke E16
R14. Serving dari E11 ke E8
R15. Access dengan accessType=Read dari E11 ke E16
R16. Access dengan accessType=Write dari E11 ke E17
R17. Serving dari E14 ke E9
R18. Access dengan accessType=Read dari E14 ke E15
R19. Serving dari E12 ke E9
R20. Access dengan accessType=Write dari E12 ke E19
R21. Access dengan accessType=Write dari E13 ke E18
R22. Specialization dari E2 ke E6
R23. Specialization dari E1 ke E6
