Draw the following UML diagram in UML XMI. It has 6 elements and 4 relationships.
Title: IO

Elements:
E1. Class "RHParser"
E2. Operation "getReleaseHistory" (inside E1)
E3. Class "ReportGenerator"
E4. Operation "saveReport" (inside E3)
E5. Class "ReleaseHistory"
E6. Class "Presenter"

Relationships:
R1. Dependency from E1 to E5
R2. Dependency from E3 to E5
R3. Dependency from E6 to E3
R4. Dependency from E6 to E1
