Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 7 elements and 4 relationships.
Title: Component

Elements:
E1. ApplicationInterface "Salesforce Services"
E2. ApplicationInterface "Application Interface"
E3. ApplicationComponent "Application1"
E4. ApplicationComponent "Salesforce"
E5. ApplicationComponent "Application2"
E6. Label "Applications interface with Salesforce"
E7. Label "Salesforce interface with other applications"

Relationships:
R1. Realization from E4 to E1
R2. Realization from E5 to E2
R3. Serving from E2 to E4
R4. Serving from E1 to E3
