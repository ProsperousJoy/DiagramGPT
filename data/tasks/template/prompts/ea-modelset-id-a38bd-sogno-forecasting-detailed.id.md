Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 6 hubungan.
Judul: SOGNO Forecasting Detailed

Elemen:
E1. DataObject "Weather Forecast"
E2. DataObject "Short Term Load Forecast"
E3. ApplicationFunction "Load Forecasting"
E4. DataObject "Measured Loads"
E5. DataObject "Short Term RES production Forecast"
E6. DataObject "Measured RES production"
E7. ApplicationComponent "SOGNO"
E8. ApplicationComponent "OpenSTEF" (di dalam E7)
E9. ApplicationComponent "ProLoaF" (di dalam E8)

Hubungan:
R1. Realization dari E8 ke E3
R2. Access dengan accessType=Read dari E3 ke E6
R3. Access dengan accessType=Write dari E3 ke E5
R4. Access dengan accessType=Read dari E3 ke E1
R5. Access dengan accessType=Read dari E3 ke E4
R6. Access dengan accessType=Write dari E3 ke E2
