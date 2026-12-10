Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 9 relationships.
Title: Application Cooperation View

Elements:
E1. Container "Front office Applications"
E2. ApplicationComponent "Web portal" (inside E1)
E3. ApplicationComponent "Risk Assessment" (inside E1)
E4. ApplicationComponent "Call center application" (inside E1)
E5. ApplicationComponent "CRM System" (inside E1)
E6. Container (no label)
E7. ApplicationComponent "Customer Data Access" (inside E6)
E8. ApplicationComponent "Financial Application" (inside E6)
E9. ApplicationComponent "Home & Away Policy Administration" (inside E6)
E10. ApplicationComponent "Policy Data Management" (inside E6)
E11. ApplicationComponent "Bank System"

Relationships:
R1. Serving from E11 to E8
R2. Composition from E9 to E7
R3. Composition from E9 to E10
R4. Serving from E8 to E9
R5. Serving from E7 to E4
R6. Serving from E7 to E3
R7. Serving from E4 to E2
R8. Serving from E5 to E2
R9. Serving from E3 to E2
