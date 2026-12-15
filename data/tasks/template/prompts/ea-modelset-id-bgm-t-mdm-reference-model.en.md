Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 7 relationships.
Title: MDM Reference model

Elements:
E1. ApplicationComponent "Business Software 2 (e.g. CRM)"
E2. ApplicationComponent "Business Software 1 (e.g. ERP)"
E3. ApplicationComponent "Business Software 3 (e.g. proprietary)"
E4. ApplicationService "Data Synchronization"
E5. ApplicationComponent "Master Data Management Hub"
E6. DataObject "Shared Data 1" (inside E2)
E7. DataObject "Shared Data 2" (inside E5)
E8. DataObject "Shared Data 3" (inside E5)

Relationships:
R1. Access with accessType=Write from E5 to E6
R2. Access with accessType=Write from E5 to E8
R3. Realization from E5 to E4
R4. Access with accessType=Write from E5 to E7
R5. Serving from E4 to E2
R6. Serving from E4 to E1
R7. Serving from E4 to E3
