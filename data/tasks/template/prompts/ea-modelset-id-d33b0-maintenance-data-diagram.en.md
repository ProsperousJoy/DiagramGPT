Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 5 elements and 3 relationships.
Title: Maintenance Data Diagram

Elements:
E1. BusinessObject "<<InformationObject>> Offering"
E2. BusinessObject "Service" (inside E1)
E3. BusinessObject "Quality Report"
E4. BusinessObject "Maintenance/Testing Data"
E5. BusinessObject "Air/Ground Products" (inside E1)

Relationships:
R1. Aggregation from E5 to E2
R2. Association from E3 to E1
R3. Aggregation from E4 to E3
