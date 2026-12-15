Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 17 relationships.
Title: toop-connector-functions

Elements:
E1. BusinessInteraction "Find and Retrieve Evidence"
E2. BusinessProcess "Provide Evidence" (inside E1)
E3. BusinessProcess "Identify Required Evidence" (inside E1)
E4. BusinessProcess "Discover Data Provider" (inside E1)
E5. BusinessProcess "Request Evidence" (inside E1)
E6. BusinessProcess "Receive Evidence" (inside E1)
E7. BusinessProcess "Check Request Legitimacy" (inside E2)
E8. BusinessProcess "Extract Evidence" (inside E2)
E9. BusinessProcess "Transmit Evidence" (inside E2)
E10. ApplicationComponent ""TOOP Connector""
E11. ApplicationFunction "Routing Metadata Discovery" (inside E10)
E12. ApplicationFunction "Data Provider Discovery" (inside E10)
E13. ApplicationFunction "Evidence Exchange" (inside E10)
E14. ApplicationFunction "Semantic Mapping" (inside E10)

Relationships:
R1. Flow from E4 to E5
R2. Flow from E3 to E4
R3. Flow from E5 to E2
R4. Flow from E2 to E6
R5. Flow from E7 to E8
R6. Flow from E8 to E9
R7. Serving from E13 to E5
R8. Serving from E13 to E6
R9. Serving from E13 to E9
R10. Serving from E13 to E7
R11. Serving from E14 to E5
R12. Serving from E14 to E6
R13. Serving from E14 to E3
R14. Serving from E14 to E8
R15. Serving from E12 to E4
R16. Serving from E11 to E9
R17. Serving from E11 to E5
