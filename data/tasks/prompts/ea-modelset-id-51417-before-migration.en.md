Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 3 relationships.
Title: Before migration

Elements:
E1. TechnologyService "Ingress"
E2. Container "Legend"
E3. Label "application back-end" (inside E2)
E4. ApplicationComponent "legend-purpose-application-component" (inside E2)
E5. ApplicationComponent "existing application"
E6. ApplicationService "legend-purpose-application-service" (inside E2)
E7. Label "service" (inside E2)
E8. ApplicationService "retrieve schema" (inside E5)
E9. DataObject "legend-purpose-data-object" (inside E2)
E10. Label "data set" (inside E2)
E11. DataObject "existing data set"
E12. DataObject "existing schema"
E13. DataObject (no label) (inside E2)
E14. Label "schema" (inside E2)

Relationships:
R1. Access with accessType=ReadWrite from E5 to E11
R2. Access with accessType=Read from E8 to E12
R3. Flow from E1 to E5
