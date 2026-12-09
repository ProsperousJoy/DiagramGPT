Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 3 elements and 3 relationships.
Title: 4.1.7 Weather Forecasting

Elements:
E1. DataObject "Weather Measurements"
E2. ApplicationFunction "Weather Forecast Generation"
E3. DataObject "Weather Forecast"

Relationships:
R1. Access with accessType=Write from E2 to E3
R2. Access with accessType=Read from E2 to E1
R3. Access with accessType=Read from E2 to E3 "Algorithm Training"
