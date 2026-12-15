Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 10 relationships.
Title: Application Collaboration

Elements:
E1. ApplicationComponent "Web Client"
E2. ApplicationComponent "Web Client"
E3. ApplicationCollaboration "GSIP"
E4. ApplicationInterface "HTTP" (inside E3)
E5. ApplicationInterface "SPARQL" (inside E3)
E6. ApplicationComponent "Linked Data Broker" (inside E3)
E7. ApplicationComponent "Linked Data Store" (inside E3)
E8. DataObject "Web Resource"
E9. DataObject "Spatial Feature"
E10. DataObject "Metadata"
E11. DataObject "Web Page"
E12. DataObject "Map View"

Relationships:
R1. Access with accessType=Write from E3 to E8
R2. Serving from E7 to E6
R3. Composition from E7 to E5
R4. Composition from E6 to E4
R5. Serving from E4 to E1
R6. Serving from E5 to E2
R7. Specialization from E9 to E8
R8. Specialization from E10 to E8
R9. Specialization from E11 to E8
R10. Specialization from E12 to E8
