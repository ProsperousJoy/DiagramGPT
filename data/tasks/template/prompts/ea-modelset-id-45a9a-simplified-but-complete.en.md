Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 9 relationships.
Title: Simplified but complete

Elements:
E1. group "Business layer"
E2. BusinessEvent "2 months prior to open day" (inside E1)
E3. BusinessProcess "Open Day Planning" (inside E1)
E4. BusinessProcess "Send update to subject staff" (inside E1)
E5. BusinessProcess "Wait for responses from academics" (inside E1)
E6. BusinessProcess "Print Open Day register" (inside E1)
E7. group "Application layer"
E8. ApplicationComponent "MS exchange" (inside E7)
E9. ApplicationComponent "CRM package" (inside E7)
E10. group "Infrastructure layer"
E11. Device "Heron server" (inside E10)
E12. Device "Grouse Server" (inside E10)
E13. Node "SDB7" (inside E11)
E14. Node "Roehampton_university_of_surrey_MSCRM" (inside E12)

Relationships:
R1. TriggeringRelationship from E2 to E3
R2. TriggeringRelationship from E3 to E4
R3. TriggeringRelationship from E4 to E5
R4. TriggeringRelationship from E5 to E6
R5. UsedByRelationship from E8 to E3
R6. UsedByRelationship from E8 to E4
R7. UsedByRelationship from E9 to E6
R8. UsedByRelationship from E14 to E9
R9. UsedByRelationship from E13 to E8
