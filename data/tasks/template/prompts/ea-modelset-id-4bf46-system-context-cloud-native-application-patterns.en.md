Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 9 relationships.
Title: System Context: Cloud Native Application Patterns

Elements:
E1. Requirement "Number of Users"
E2. BusinessActor "Application Service User"
E3. Requirement "Response Time"
E4. Container "Cloud Native Application"
E5. Requirement "High Availability"
E6. ApplicationCollaboration "Stateful and Stateless Applications"
E7. BusinessService "External Service"
E8. BusinessService "Event-driven Service"
E9. ApplicationCollaboration "Asynchronous Application"
E10. ApplicationCollaboration "External API"
E11. ApplicationCollaboration "Secure VPN"
E12. Requirement "Reliability of External SLAs"
E13. Requirement "Asynch Response"
E14. BusinessService "Private Cloud Service"
E15. Requirement "Secure Channel"

Relationships:
R1. Serving from E6 to E2
R2. Serving from E10 to E7
R3. Serving from E9 to E8
R4. Serving from E11 to E14
R5. Association from E13 to E8
R6. Association from E3 to E2
R7. Association from E1 to E2
R8. Association from E15 to E14
R9. Association from E12 to E7
