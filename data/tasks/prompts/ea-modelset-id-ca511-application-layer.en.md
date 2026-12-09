Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 17 elements and 17 relationships.
Title: application layer

Elements:
E1. ApplicationComponent "an app"
E2. ApplicationInterface "an interface"
E3. ApplicationInterface "another interface"
E4. ApplicationService "A service"
E5. ApplicationInteraction "expose transactions"
E6. Grouping "group"
E7. ApplicationFunction "A function"
E8. ApplicationCollaboration "Administration transactions (composition API)" (inside E6)
E9. ApplicationComponent "an app" (inside E6)
E10. ApplicationComponent "an otther app" (inside E6)
E11. DataObject "a Data Object read / write"
E12. DataObject "a Data Object read"
E13. DataObject "a Data Object written"
E14. ApplicationProcess "a Process"
E15. ApplicationEvent "an Event"
E16. Label "my note"
E17. ApplicationProcess "another process"

Relationships:
R1. Realization from E7 to E4 "realizes"
R2. Access with accessType=Write from E7 to E13 "write"
R3. Access with accessType=Read from E7 to E12 "read"
R4. Access with accessType=ReadWrite from E7 to E11 "read/write"
R5. Line from E16 to E9
R6. Assignment from E2 to E4 "assigned to"
R7. Serving from E2 to E1 "serves"
R8. Triggering from E14 to E15 "trigger"
R9. Flow from E14 to E17 "flows to"
R10. Assignment from E9 to E7 "assigned to"
R11. Composition from E9 to E2 "composed of"
R12. Assignment from E9 to E14 "assigned to"
R13. Aggregation from E8 to E10
R14. Aggregation from E8 to E9 "aggregates"
R15. Composition from E8 to E3
R16. Assignment from E8 to E5 "assigned to"
R17. Association from E10 to E9 "those apps are associated"
