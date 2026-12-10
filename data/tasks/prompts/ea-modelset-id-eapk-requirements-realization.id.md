Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 11 elemen dan 5 hubungan.
Judul: Requirements Realization

Elemen:
E1. Container "John Notes"
E2. Label "These are duplicates... made it easier if they didnt have the linkages of the rest of the directive in this example" (di dalam E1)
E3. Requirement "6.1.1 IT governance (copy)"
E4. Requirement "6.1.1.09 Ensuring that all proposals submitted to the Government of Canada Enterprise Architecture Review Board have first been assessed by the departmental architecture review board where one has been established (copy)" (di dalam E3)
E5. Label "Level 1" (di dalam E1)
E6. BusinessService "Architecture Review"
E7. Label "Level 2 A lower level of detail ...colours washed out. Was trying to visualize what business service would use this requirement :)" (di dalam E1)
E8. BusinessActor "CIO"
E9. BusinessRole "Architecture Reviewer"
E10. BusinessFunction "Architecture Analysis"
E11. BusinessObject "Digital Initiative Proposal"

Hubungan:
R1. Assignment dari E9 ke E10
R2. Serving dari E8 ke E9
R3. Realization dari E6 ke E4
R4. Realization dari E10 ke E6
R5. Access dengan accessType=Write dari E10 ke E11
