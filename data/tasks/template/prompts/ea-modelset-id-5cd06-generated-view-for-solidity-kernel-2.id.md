Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 4 hubungan.
Judul: Generated View for Solidity Kernel

Elemen:
E1. ApplicationService "Data Application Service"
E2. ApplicationProcess "Smart Contract Process"
E3. ApplicationService "Network Service Containers" (di dalam E2)
E4. ApplicationService "Tokenization Service" (di dalam E2)
E5. ApplicationComponent "Solidity Kernel"
E6. ApplicationComponent "Factory Module" (di dalam E5)
E7. ApplicationComponent "Contract Module" (di dalam E5)
E8. DataObject "Primitive Data Object"
E9. ApplicationComponent "Staking Module" (di dalam E5)
E10. DataObject "Contract Data Object"

Hubungan:
R1. Access dengan accessType=Write dari E5 ke E8
R2. Assignment dari E5 ke E2
R3. Access dengan accessType=Write dari E5 ke E10
R4. Realization dari E2 ke E1
