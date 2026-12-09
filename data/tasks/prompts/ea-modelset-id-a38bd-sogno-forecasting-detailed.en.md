Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 6 relationships.
Title: SOGNO Forecasting Detailed

Elements:
E1. DataObject "Weather Forecast"
E2. DataObject "Short Term Load Forecast"
E3. ApplicationFunction "Load Forecasting"
E4. DataObject "Measured Loads"
E5. DataObject "Short Term RES production Forecast"
E6. DataObject "Measured RES production"
E7. ApplicationComponent "SOGNO"
E8. ApplicationComponent "OpenSTEF" (inside E7)
E9. ApplicationComponent "ProLoaF" (inside E8)

Relationships:
R1. Realization from E8 to E3
R2. Access with accessType=Read from E3 to E6
R3. Access with accessType=Write from E3 to E5
R4. Access with accessType=Read from E3 to E1
R5. Access with accessType=Read from E3 to E4
R6. Access with accessType=Write from E3 to E2
