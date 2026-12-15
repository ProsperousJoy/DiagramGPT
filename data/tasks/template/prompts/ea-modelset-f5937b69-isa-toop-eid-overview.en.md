Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 4 relationships.
Title: isa-toop-eid-overview

Elements:
E1. ApplicationComponent "TOOP User Management"
E2. ApplicationFunction "User Identification" (inside E1)
E3. ApplicationFunction "User Request Management" (inside E1)
E4. ApplicationFunction "Record Matching" (inside E1)
E5. ApplicationComponent "eIDAS eID"
E6. ApplicationFunction "Authentication Provision" (inside E5)
E7. ApplicationFunction "Attribute Provision" (inside E5)
E8. ApplicationComponent "eIDAS Node" (inside E5)

Relationships:
R1. Serving from E6 to E2
R2. Serving from E7 to E2
R3. Assignment from E8 to E6
R4. Assignment from E8 to E7
