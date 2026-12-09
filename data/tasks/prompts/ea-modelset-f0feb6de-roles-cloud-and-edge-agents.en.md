Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 17 elements and 21 relationships.
Title: ROLES: Cloud and Edge Agents

Elements:
E1. Representation "Legal Identity"
E2. Principle "Legal Accountability"
E3. ApplicationComponent "Agent"
E4. BusinessRole "Identity Owner"
E5. BusinessRole "Sovrin Entity"
E6. BusinessObject "Sovereign Domain"
E7. BusinessRole "Agent"
E8. BusinessRole "Other Entity"
E9. DataObject "Sovrin DID"
E10. BusinessRole "Entity"
E11. ApplicationComponent "Wallet"
E12. ApplicationComponent "Edge Agent"
E13. BusinessRole "Agent-to-Agent Protocol Layer Roles"
E14. ApplicationComponent "Cloud Agent"
E15. ApplicationService "(Cloud Agent) Service Endpoint"
E16. CommunicationNetwork "Sovrin Network"
E17. CommunicationNetwork "Another Network (other than Sovrin)"

Relationships:
R1. Association from E10 to E16
R2. Association from E10 to E17
R3. Specialization from E4 to E5
R4. Association from R3 to E2
R5. Association from E4 to E6
R6. Specialization from E5 to E10
R7. Association from R6 to E9
R8. Association from E5 to E16
R9. Specialization from E8 to E10
R10. Association from E8 to E17
R11. Association from E9 to E16
R12. Aggregation from E13 to E7
R13. Association from E3 to E7
R14. Association from E1 to R3
R15. Association from E6 to E3
R16. Association from E6 to E11
R17. Serving from E11 to E14
R18. Serving from E11 to E12
R19. Serving from E14 to E7
R20. Serving from E14 to E15
R21. Serving from E12 to E7
