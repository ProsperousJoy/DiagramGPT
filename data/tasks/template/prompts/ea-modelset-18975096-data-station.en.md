Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 3 relationships.
Title: Data Station

Elements:
E1. Product "Data Station"
E2. ApplicationComponent "Data Station" (inside E1)
E3. ApplicationComponent "Train Yard" (inside E2)
E4. ApplicationComponent "FAIR Data Search Engine" (inside E2)
E5. ApplicationComponent "Train Validator" (inside E3)
E6. ApplicationComponent "Train Platform" (inside E3)
E7. ApplicationComponent "Gateway Metadata Index" (inside E4)
E8. ApplicationInterface "Findability Interface" (inside E2)
E9. DataObject "Data Station Metadata" (inside E2)

Relationships:
R1. Flow from E5 to E6
R2. Serving from E4 to E8
R3. Access with accessType=Write from E8 to E9
