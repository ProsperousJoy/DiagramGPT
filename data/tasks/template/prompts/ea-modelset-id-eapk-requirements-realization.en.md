Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 5 relationships.
Title: Requirements Realization

Elements:
E1. Container "John Notes"
E2. Label "These are duplicates... made it easier if they didnt have the linkages of the rest of the directive in this example" (inside E1)
E3. Requirement "6.1.1 IT governance (copy)"
E4. Requirement "6.1.1.09 Ensuring that all proposals submitted to the Government of Canada Enterprise Architecture Review Board have first been assessed by the departmental architecture review board where one has been established (copy)" (inside E3)
E5. Label "Level 1" (inside E1)
E6. BusinessService "Architecture Review"
E7. Label "Level 2 A lower level of detail ...colours washed out. Was trying to visualize what business service would use this requirement :)" (inside E1)
E8. BusinessActor "CIO"
E9. BusinessRole "Architecture Reviewer"
E10. BusinessFunction "Architecture Analysis"
E11. BusinessObject "Digital Initiative Proposal"

Relationships:
R1. Assignment from E9 to E10
R2. Serving from E8 to E9
R3. Realization from E6 to E4
R4. Realization from E10 to E6
R5. Access with accessType=Write from E10 to E11
