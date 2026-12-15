Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 6 elements and 4 relationships.
Title: Business layer, simple

Elements:
E1. group "Business layer"
E2. BusinessEvent "2 months prior to open day" (inside E1)
E3. BusinessProcess "Open Day Planning" (inside E1)
E4. BusinessProcess "Send update to subject staff" (inside E1)
E5. BusinessProcess "Wait for responses from academics" (inside E1)
E6. BusinessProcess "Print Open Day register" (inside E1)

Relationships:
R1. TriggeringRelationship from E2 to E3
R2. TriggeringRelationship from E3 to E4
R3. TriggeringRelationship from E4 to E5
R4. TriggeringRelationship from E5 to E6
