Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 6 relationships.
Title: Default View

Elements:
E1. ApplicationInterface "WEB UI"
E2. ApplicationInterface "REST API"
E3. ApplicationService "Web Application Service"
E4. ApplicationService "REST Application Service"
E5. ApplicationFunction "REST Functions"
E6. ApplicationFunction "Delete Poitn of Interest" (inside E5)
E7. ApplicationFunction "Get Scored Houses" (inside E5)
E8. ApplicationComponent "Web Application"
E9. ApplicationComponent "REST Application"
E10. ApplicationFunction "Add Point of Interest" (inside E5)
E11. ApplicationFunction "Add Trip" (inside E5)
E12. ApplicationFunction "Get Point of Interest" (inside E5)

Relationships:
R1. Assignment from E2 to E4
R2. Serving from E2 to E8
R3. Assignment from E1 to E3
R4. Realization from E4 to E5
R5. Realization from E8 to E3
R6. Realization from E9 to E4
