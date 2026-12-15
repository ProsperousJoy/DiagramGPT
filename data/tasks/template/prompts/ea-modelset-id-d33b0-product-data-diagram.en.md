Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 4 relationships.
Title: Product Data Diagram

Elements:
E1. BusinessObject "<<InformationObject>> Product Management"
E2. BusinessObject "<<InformationObject>> Offering"
E3. Artifact "Systems Data"
E4. BusinessObject "Systems Data" (inside E1)
E5. BusinessObject "Service" (inside E2)
E6. BusinessObject "Product Requirements" (inside E1)
E7. Artifact "Product Data and Requirements"
E8. BusinessObject "Air/Ground Products" (inside E2)
E9. Label "not in the standard"

Relationships:
R1. Aggregation from E8 to E5
R2. Association from E1 to E2
R3. Association from E4 to E3
R4. Association from E6 to E7
