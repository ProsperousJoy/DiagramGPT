Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 3 elemen dan 3 hubungan.
Judul: 4.1.7 Weather Forecasting

Elemen:
E1. DataObject "Weather Measurements"
E2. ApplicationFunction "Weather Forecast Generation"
E3. DataObject "Weather Forecast"

Hubungan:
R1. Access dengan accessType=Write dari E2 ke E3
R2. Access dengan accessType=Read dari E2 ke E1
R3. Access dengan accessType=Read dari E2 ke E3 "Algorithm Training"
