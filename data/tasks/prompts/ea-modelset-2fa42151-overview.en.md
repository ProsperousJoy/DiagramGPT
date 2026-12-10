Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 3 relationships.
Title: Overview

Elements:
E1. Representation "Client"
E2. Representation "Representation"
E3. Label "GateKeeper validates the response, returns status code or a specified detail about the user."
E4. Label "An authentication request regarding a user, group or any other entity is sent to GateKeeper."
E5. AndJunction "Junction"
E6. AndJunction "Junction"
E7. AndJunction "Junction"
E8. AndJunction "Junction"

Relationships:
R1. Triggering from E6 to E8
R2. Triggering from E5 to E6
R3. Triggering from E8 to E7
