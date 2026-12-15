Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 8 relationships.
Title: isa-broker-overview

Elements:
E1. BusinessRole "Evidence Service Broker"
E2. BusinessFunction "Competent Authority Lookup"
E3. BusinessFunction "Service Offering Management"
E4. ApplicationComponent "PePPOL Directory"
E5. ApplicationComponent "eDelivery"
E6. ApplicationFunction "Participant Lookup" (inside E4)
E7. ApplicationFunction "Participant Directory Management" (inside E4)
E8. ApplicationFunction "Capability Management" (inside E5)
E9. ApplicationComponent "Participant Directory" (inside E4)
E10. ApplicationComponent "SMP" (inside E5)

Relationships:
R1. Assignment from E1 to E2
R2. Assignment from E1 to E3
R3. Realization from E6 to E2
R4. Assignment from E9 to E6
R5. Assignment from E9 to E7
R6. Realization from E7 to E3
R7. Assignment from E10 to E8
R8. Realization from E8 to E3
