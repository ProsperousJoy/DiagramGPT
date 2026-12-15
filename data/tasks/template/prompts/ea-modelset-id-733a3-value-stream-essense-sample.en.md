Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 7 relationships.
Title: Value Stream Essense Sample

Elements:
E1. ValueStream "Take a Trip"
E2. ValueStream "Plan a Trip" (inside E1)
E3. ValueStream "Ticket Trip" (inside E1)
E4. ValueStream "Prepare for Departure" (inside E1)
E5. ValueStream "Depart" (inside E1)
E6. ValueStream "Arrive at Destination" (inside E1)
E7. ValueStream "Terminate Trip" (inside E1)
E8. Stakeholder "Triggering Stakeholder(s)"
E9. CourseOfAction "Arrival at Final Destination"

Relationships:
R1. Realization from E1 to E9
R2. Triggering from E6 to E7
R3. Triggering from E5 to E6
R4. Triggering from E2 to E3
R5. Triggering from E4 to E5
R6. Triggering from E3 to E4
R7. Association with isDirected=true from E8 to E1
