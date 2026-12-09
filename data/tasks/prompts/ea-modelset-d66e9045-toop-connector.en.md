Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 6 relationships.
Title: toop-connector

Elements:
E1. BusinessFunction "Evidence Semantics Management"
E2. BusinessFunction "Evidence Semantics Mapping" (inside E1)
E3. BusinessFunction "Cross-Border Evidence Exchange"
E4. BusinessFunction "Data Provider Management"
E5. BusinessFunction "Evidence Submission" (inside E3)
E6. BusinessFunction "Evidence Reception" (inside E3)
E7. BusinessFunction "Data Provider Discovery" (inside E4)
E8. BusinessFunction "DP Capability Registration" (inside E4)
E9. ApplicationComponent ""TOOP Connector""
E10. ApplicationFunction "Evidence Exchange" (inside E9)
E11. ApplicationFunction "Semantic Mapping" (inside E9)
E12. ApplicationFunction "Routing Metadata Discovery" (inside E9)
E13. ApplicationFunction "Data Provider Discovery" (inside E9)
E14. ApplicationFunction "Data Publication"

Relationships:
R1. Serving from E12 to E7
R2. Serving from E11 to E2
R3. Serving from E10 to E6
R4. Serving from E10 to E5
R5. Serving from E13 to E7
R6. Realization from E14 to E8
