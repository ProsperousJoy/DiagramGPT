Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 6 elemen dan 3 hubungan.
Judul: Contingency Analysis

Elemen:
E1. DataObject "Power System State"
E2. ApplicationFunction "Contingency Analysis"
E3. DataObject "Contingency Violations"
E4. ApplicationFunction "Severity Ranking of Contingency Violations" (di dalam E2)
E5. ApplicationFunction "Scenario Simulator" (di dalam E2)
E6. DataObject "Equipment and Connectivity Model"

Hubungan:
R1. Access dengan accessType=Read dari E2 ke E1
R2. Access dengan accessType=Read dari E2 ke E6
R3. Access dengan accessType=Write dari E2 ke E3
