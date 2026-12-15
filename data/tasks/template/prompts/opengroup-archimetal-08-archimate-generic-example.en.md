Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 8 relationships.
Title: 08. ArchiMate generic example

Elements:
E1. WorkPackage "Business Transformation Project"
E2. BusinessService "Business service"
E3. Goal "Business Goal"
E4. BusinessProcess "Business process"
E5. WorkPackage "IT Development Project"
E6. ApplicationService "Application service"
E7. Goal "IT Goal"
E8. ApplicationComponent "Application component"
E9. Device "Server"

Relationships:
R1. Realization from E1 to E2 "Realizes"
R2. Realization from E9 to E8 "Realizes"
R3. Realization from E4 to E2 "Realizes"
R4. Serving from E6 to E4 "Serves"
R5. Realization from E6 to E7 "Realizes"
R6. Realization from E2 to E3 "Realizes"
R7. Realization from E5 to E6 "Realizes"
R8. Realization from E8 to E6 "Realizes"
