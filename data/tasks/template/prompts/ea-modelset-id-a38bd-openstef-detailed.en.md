Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 10 relationships.
Title: OpenSTEF Detailed

Elements:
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

Relationships:
R1. Realization from E9 to E5
R2. Access with accessType=Write from E5 to E7
R3. Access with accessType=Read from E5 to E8
R4. Access with accessType=Read from E5 to E11
R5. Access with accessType=Read from E5 to E1
R6. Access with accessType=Write from E5 to E2
R7. Access with accessType=Write from E5 to E4
R8. Access with accessType=Read from E5 to E10
R9. Access with accessType=Read from E5 to E6
R10. Access with accessType=Read from E5 to E3
