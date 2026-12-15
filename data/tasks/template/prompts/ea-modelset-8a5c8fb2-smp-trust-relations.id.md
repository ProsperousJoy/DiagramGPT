Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 13 hubungan.
Judul: SMP trust relations

Elemen:
E1. ApplicationFunction "Routing Metadata Discovery"
E2. ApplicationService "Providing meta-data"
E3. ApplicationProcess "Publish SMP location"
E4. ApplicationService "SMP Registration"
E5. ApplicationProcess "Register SMP"
E6. ApplicationComponent "TOOP Connector"
E7. DataObject "Signed meta-data"
E8. ApplicationComponent "SMP"
E9. DataObject "Signed meta-data (copy)"
E10. ApplicationProcess "Validate SMP" (di dalam E5)
E11. ApplicationComponent "BDXL"
E12. DataObject "SMP Certificate"

Hubungan:
R1. Assignment dari E8 ke E3
R2. Access dengan accessType=Read dari E8 ke E12
R3. Assignment dari E8 ke E2
R4. Access dengan accessType=Write dari E8 ke E7
R5. Assignment dari E11 ke E5
R6. Serving dari E4 ke E3
R7. Realization dari E5 ke E4
R8. Access dengan accessType=Read dari E10 ke E12
R9. Assignment dari E6 ke E1
R10. Access dengan accessType=Read dari E6 ke E12
R11. Access dengan accessType=Read dari E6 ke E7
R12. Serving dari E2 ke E1
R13. Association dari E7 ke E12 "sealed using"
