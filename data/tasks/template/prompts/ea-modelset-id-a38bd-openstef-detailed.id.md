Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 11 elemen dan 10 hubungan.
Judul: OpenSTEF Detailed

Elemen:
E1. DataObject "Market data"
E2. DataObject "Short Term Needed Transport Forecast"
E3. DataObject "Weather Forecast"
E4. DataObject "Short Term Load Forecast"
E5. ApplicationFunction "Load Forecasting"
E6. DataObject "Measured Loads"
E7. DataObject "Short Term RES production Forecast"
E8. DataObject "Measured RES production"
E9. ApplicationComponent "OpenSTEF"
E10. DataObject "Calendar"
E11. DataObject "Base profiles"

Hubungan:
R1. Realization dari E9 ke E5
R2. Access dengan accessType=Write dari E5 ke E7
R3. Access dengan accessType=Read dari E5 ke E8
R4. Access dengan accessType=Read dari E5 ke E11
R5. Access dengan accessType=Read dari E5 ke E1
R6. Access dengan accessType=Write dari E5 ke E2
R7. Access dengan accessType=Write dari E5 ke E4
R8. Access dengan accessType=Read dari E5 ke E10
R9. Access dengan accessType=Read dari E5 ke E6
R10. Access dengan accessType=Read dari E5 ke E3
