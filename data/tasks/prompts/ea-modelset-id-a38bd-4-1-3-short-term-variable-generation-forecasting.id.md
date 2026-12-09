Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 8 elemen dan 4 hubungan.
Judul: 4.1.3 Short Term Variable Generation Forecasting

Elemen:
E1. DataObject "Variable Energy Resource Performance History"
E2. DataObject "Variable Energy Resource Forecast"
E3. DataObject "Weather Forecast"
E4. ApplicationFunction "Forecast Energy Resource Availability"
E5. DataObject "Solar Generation Forecast" (di dalam E2)
E6. DataObject "Wind Generation Forecast" (di dalam E2)
E7. DataObject "Demand Response Forecast" (di dalam E2)
E8. DataObject "Energy Resource Master Data"

Hubungan:
R1. Access dengan accessType=Read dari E4 ke E1
R2. Access dengan accessType=Write dari E4 ke E2
R3. Access dengan accessType=Read dari E4 ke E8
R4. Access dengan accessType=Read dari E4 ke E3
