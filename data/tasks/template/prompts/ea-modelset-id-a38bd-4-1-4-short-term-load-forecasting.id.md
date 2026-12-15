Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 11 hubungan.
Judul: 4.1.4 Short Term Load Forecasting

Elemen:
E1. DataObject "Demand Response Resource Schedules"
E2. DataObject "Behind-the-meter Solar Generation Forecast"
E3. DataObject "Weather Forecast"
E4. DataObject "Measured Loads"
E5. DataObject "Short Term Load Forecast"
E6. ApplicationFunction "Load Forecasting"
E7. DataObject "Net Demand Response Short Term Load Forecast"
E8. ApplicationFunction "Short Term Load Forecast Demand Response Adjustment"
E9. DataObject "Calendar"
E10. DataObject "DER Growth"
E11. DataObject "Measured Resource Output"
E12. DataObject "Historical Resource Schedules"

Hubungan:
R1. Access dengan accessType=Write dari E6 ke E5
R2. Access dengan accessType=Read dari E6 ke E9
R3. Access dengan accessType=Read dari E6 ke E10
R4. Access dengan accessType=Read dari E6 ke E3
R5. Access dengan accessType=Read dari E6 ke E4
R6. Access dengan accessType=Write dari E6 ke E2
R7. Access dengan accessType=Read dari E8 ke E1
R8. Access dengan accessType=Read dari E8 ke E11
R9. Access dengan accessType=Write dari E8 ke E7
R10. Access dengan accessType=Read dari E8 ke E5
R11. Access dengan accessType=Read dari E8 ke E12
