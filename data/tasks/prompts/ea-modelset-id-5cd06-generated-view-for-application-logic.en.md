Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 15 relationships.
Title: Generated View for Application Logic

Elements:
E1. BusinessService "Blockchain Business Service"
E2. BusinessProcess "Supply Chain Business Process"
E3. BusinessActor "Trading Channel"
E4. BusinessEvent "Succesful Transaction Event"
E5. BusinessProcess "Routing Process"
E6. ApplicationService "Network Service Containers"
E7. ApplicationComponent "Container Application"
E8. ApplicationComponent "Enterprise Message System"
E9. ApplicationComponent "Portal Application" (inside E7)
E10. ApplicationComponent "Parser Application" (inside E8)
E11. ApplicationComponent "Egress Component" (inside E8)
E12. ApplicationCollaboration "Network Synchronization"
E13. ApplicationInteraction "Application Logic" (inside E9)
E14. ApplicationComponent "Rules Component" (inside E8)
E15. ApplicationComponent "Ingress Component" (inside E8)
E16. DataObject "Container Image"

Relationships:
R1. Serving from E2 to E5
R2. Assignment from E3 to E2
R3. Composition from E8 to E9
R4. Serving from E8 to E1
R5. Triggering from E8 to E6
R6. Aggregation from E10 to E14
R7. Aggregation from E10 to E15
R8. Aggregation from E10 to E11
R9. Serving from E11 to E4
R10. Triggering from E4 to E1
R11. Association from E4 to E6
R12. Access with accessType=Write from E7 to E16
R13. Triggering from E1 to E5
R14. Triggering from E5 to E7
R15. Assignment from E12 to E6
