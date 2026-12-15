Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 7 elemen dan 4 hubungan.
Judul: 2.2.2.6. Commerce - Conceptual Architecture Mapping

Elemen:
E1. BusinessFunction "6. Commerce"
E2. ApplicationComponent "HeyBlue Content Manager"
E3. BusinessFunction "6.1. Marketplace" (di dalam E1)
E4. ApplicationComponent "HeyBlue Store Service"
E5. ApplicationComponent "HeyBlue Catalog Service"
E6. BusinessFunction "6.2. Product" (di dalam E1)
E7. Label "For the represented domain, this view describes how each reference business function is covered by a conceptual application"

Hubungan:
R1. Realization dari E5 ke E6
R2. Realization dari E2 ke E3
R3. Realization dari E2 ke E6
R4. Realization dari E4 ke E3
