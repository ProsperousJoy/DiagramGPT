Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 6 elements and 3 relationships.
Title: Local Node

Elements:
E1. ApplicationComponent "Curl"
E2. BusinessActor "User"
E3. Device "PC"
E4. Node "Local Node" (inside E3)
E5. TechnologyInterface "Local RPC" (inside E4)
E6. Node "Node"

Relationships:
R1. Serving from E3 to E2
R2. Association from E4 to E6 "Port: 30303"
R3. Association from E5 to E1
