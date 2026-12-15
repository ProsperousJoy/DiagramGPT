Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 4 relationships.
Title: Mobile Phones

Elements:
E1. Device "Host Department Mobile Phone"
E2. BusinessActor "Free Agent"
E3. BusinessEvent "Onboard Host Department"
E4. BusinessEvent "Offboard Host Department"
E5. BusinessProcess "Business Process"
E6. BusinessEvent "OnBoard to Canada's Free Agents"
E7. BusinessEvent "Offboard From Canada's Free Agents"
E8. Device "Home Department Mobile Phone"
E9. BusinessProcess "Canada's Free Agents Onboarding Process"

Relationships:
R1. Triggering from E2 to E3
R2. Flow from E2 to E6
R3. Association from E2 to E8
R4. Triggering from E6 to E8
