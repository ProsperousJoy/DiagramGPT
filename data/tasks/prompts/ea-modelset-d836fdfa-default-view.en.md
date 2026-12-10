Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 7 relationships.
Title: Default View

Elements:
E1. Container "Server"
E2. Container "Docker" (inside E1)
E3. ApplicationComponent "Docker Image: OpenClinica/tomcat 1" (inside E2)
E4. ApplicationComponent "OpenClinica Database Instance 1" (inside E2)
E5. ApplicationComponent "Docker Image: postgres 1" (inside E2)
E6. ApplicationService "OpenClinica Service" (inside E1)
E7. ApplicationComponent "Docker Image: nginx - Proxy" (inside E2)
E8. ApplicationComponent "Docker Image: OpenClinica/tomcat 2" (inside E2)
E9. ApplicationComponent "OpenClinica Database Instance 2" (inside E2)
E10. ApplicationComponent "Docker Image: postgres 2" (inside E2)

Relationships:
R1. Realization from E7 to E6
R2. Composition from E4 to E3
R3. Composition from E4 to E5
R4. Serving from E4 to E7
R5. Composition from E9 to E8
R6. Composition from E9 to E10
R7. Serving from E9 to E7
