Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 11 relationships.
Title: 4.1.4 Short Term Load Forecasting

Elements:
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

Relationships:
R1. Access with accessType=Write from E6 to E5
R2. Access with accessType=Read from E6 to E9
R3. Access with accessType=Read from E6 to E10
R4. Access with accessType=Read from E6 to E3
R5. Access with accessType=Read from E6 to E4
R6. Access with accessType=Write from E6 to E2
R7. Access with accessType=Read from E8 to E1
R8. Access with accessType=Read from E8 to E11
R9. Access with accessType=Write from E8 to E7
R10. Access with accessType=Read from E8 to E5
R11. Access with accessType=Read from E8 to E12
