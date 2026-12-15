Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 4 elements and 4 relationships.
Title: go-demo-logical

Elements:
E1. ApplicationService "load balancer"
E2. ApplicationService "proxy"
E3. ApplicationService "go-demo"
E4. ApplicationService "go-demo-db"

Relationships:
R1. Flow from E1 to E2
R2. Flow from E2 to E1
R3. Flow from E3 to E4
R4. Flow from E1 to E3
