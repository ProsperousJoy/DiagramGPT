Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 11 elemen dan 13 hubungan.
Judul: SMP trust relations

Elemen:
E1. ApplicationFunction "Routing Metadata Discovery"
E2. ApplicationService "Publish meta-data"
E3. ApplicationProcess "Publish SMP location"
E4. ApplicationService "Register SMP"
E5. ApplicationProcess "SMP Registration"
E6. ApplicationComponent "TOOP Connector"
E7. DataObject "Signed meta-data"
E8. ApplicationComponent "SMP"
E9. ApplicationProcess "SMP Validation" (di dalam E5)
E10. ApplicationComponent "BDXL"
E11. DataObject "SMP Certificate"

Hubungan:
R1. Assignment dari E8 ke E3
R2. Access dengan accessType=Read dari E8 ke E11
R3. Assignment dari E8 ke E2
R4. Access dengan accessType=Write dari E8 ke E7
R5. Assignment dari E10 ke E5
R6. Serving dari E4 ke E3
R7. Realization dari E5 ke E4
R8. Access dengan accessType=Read dari E9 ke E11
R9. Assignment dari E6 ke E1
R10. Access dengan accessType=Read dari E6 ke E11
R11. Access dengan accessType=Read dari E6 ke E7
R12. Serving dari E2 ke E1
R13. Association dari E7 ke E11 "sealed using"
