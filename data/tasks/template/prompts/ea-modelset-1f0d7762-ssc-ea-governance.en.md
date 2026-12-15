Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 6 elements and 4 relationships.
Title: SSC EA Governance

Elements:
E1. Label "GC EA Governance"
E2. BusinessActor "GC Enterprise Architecture Review Board (GCEARB)"
E3. BusinessActor "SSC Enterprise Architecture Review Board (SSC-EARB)"
E4. BusinessActor "SSC Enterprise Architecture Council"
E5. BusinessActor "SSC Enterprise Architect"
E6. BusinessObject "Project EA Assessment Checklist - PRJ-000000 - Project Name.docm"

Relationships:
R1. Serving from E4 to E3
R2. Flow from E3 to E2
R3. Association from E5 to E4
R4. Access with accessType=Write from E5 to E6
