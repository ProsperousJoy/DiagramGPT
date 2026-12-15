Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 4 relationships.
Title: 4.1.3 Short Term Variable Generation Forecasting

Elements:
E1. DataObject "Variable Energy Resource Performance History"
E2. DataObject "Variable Energy Resource Forecast"
E3. DataObject "Weather Forecast"
E4. ApplicationFunction "Forecast Energy Resource Availability"
E5. DataObject "Solar Generation Forecast" (inside E2)
E6. DataObject "Wind Generation Forecast" (inside E2)
E7. DataObject "Demand Response Forecast" (inside E2)
E8. DataObject "Energy Resource Master Data"

Relationships:
R1. Access with accessType=Read from E4 to E1
R2. Access with accessType=Write from E4 to E2
R3. Access with accessType=Read from E4 to E8
R4. Access with accessType=Read from E4 to E3
