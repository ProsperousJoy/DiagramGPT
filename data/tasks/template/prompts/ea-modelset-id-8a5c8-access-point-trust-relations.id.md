Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 7 elemen dan 8 hubungan.
Judul: Access Point trust relations

Elemen:
E1. DataObject "AP Provider (DC) Certificate"
E2. ApplicationComponent "AS Access Point (DC)"
E3. DataObject "AS4 Message"
E4. ApplicationComponent "AS Access Point (DP)"
E5. DataObject "AP Provider (DP) Certificate"
E6. DataObject "SMP Meta-data"
E7. DataObject "AS4 Receipt"

Hubungan:
R1. Access dengan accessType=Write dari E2 ke E3
R2. Access dengan accessType=Read dari E2 ke E7
R3. Access dengan accessType=Read dari E4 ke E3
R4. Access dengan accessType=Write dari E4 ke E7
R5. Association dari E1 ke E3 "used for sealing"
R6. Association dari E5 ke E7 "used for sealing"
R7. Association dari E5 ke E3 "encrypted using"
R8. Aggregation dari E6 ke E5
