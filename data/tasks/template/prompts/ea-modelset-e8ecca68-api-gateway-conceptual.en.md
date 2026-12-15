Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 38 elements and 34 relationships.
Title: API Gateway Conceptual

Elements:
E1. BusinessFunction "API Lifecycle Management"
E2. BusinessFunction "API Gateway" (inside E1)
E3. BusinessFunction "API Store Operations" (inside E1)
E4. BusinessRole "ESDC User"
E5. BusinessFunction "API Security"
E6. BusinessFunction "API Monitoring"
E7. BusinessFunction "API Analytics"
E8. BusinessRole "Developer"
E9. BusinessRole "Operator"
E10. ApplicationInterface "<<Human to Machine>> ESDC User Interface"
E11. ApplicationService "ESDC Application Service"
E12. ApplicationFunction "API Gateway"
E13. Grouping "Runtime Plane" (inside E12)
E14. ApplicationInterface "<<Machine to Machine Interface>> ESDC API"
E15. Grouping "Management Plane" (inside E12)
E16. Node "API Gateway Agent" (inside E13)
E17. ApplicationInterface "<<Human to Machine >> Hybrid UI" (inside E15)
E18. SystemSoftware "Certified Kubernetes" (inside E16)
E19. DataObject "ESDC Data"
E20. ApplicationService "Message Processor" (inside E18)
E21. ApplicationService "Syncronizer" (inside E18)
E22. ApplicationComponent "ESDC Application Component"
E23. ApplicationService "Universal Data Collection Agent (UDCA)" (inside E18)
E24. ApplicationEvent "ESDC Application Event"
E25. ApplicationService "Management API for Runtime Data (MART)" (inside E18)
E26. ApplicationService "Cassandra Datastore" (inside E18)
E27. ApplicationService "Management Server" (inside E15)
E28. ApplicationService "Unified Analytics Platform" (inside E15)
E29. ApplicationInterface "<<Machine to Machine Interface>>Partner API"
E30. ApplicationService "Partner Service"
E31. Grouping "Common Services" (inside E12)
E32. ApplicationService "Identity Credential Authentication" (inside E31)
E33. ApplicationService "Role Access Management" (inside E31)
E34. ApplicationService "Resource Hierarchy" (inside E31)
E35. ApplicationService "Logging" (inside E31)
E36. ApplicationService "Metrics" (inside E31)
E37. ApplicationComponent "Partner Application"
E38. ApplicationEvent "Partner Event"

Relationships:
R1. Realization from E12 to E5
R2. Realization from E12 to E6
R3. Realization from E12 to E7
R4. Realization from E12 to E2
R5. Serving from E13 to E14
R6. Serving from E13 to E29
R7. Serving from E25 to E26
R8. Serving from E20 to E21
R9. Serving from E20 to E23
R10. Serving from E20 to E25
R11. Serving from E20 to E26
R12. Serving from E26 to E25
R13. Serving from E31 to E13
R14. Serving from E31 to E15
R15. Assignment from E17 to E27
R16. Assignment from E17 to E28
R17. Serving from E17 to E8
R18. Serving from E17 to E9
R19. Composition from E37 to E29
R20. Serving from E37 to E29
R21. Assignment from E29 to E30
R22. Serving from E22 to E14
R23. Composition from E22 to E14
R24. Serving from E22 to E10
R25. Composition from E22 to E10
R26. Serving from E10 to E4
R27. Assignment from E10 to E11
R28. Access with accessType=Write from E11 to E19
R29. Access with accessType=Write from E24 to E19
R30. Triggering from E24 to E11
R31. Triggering from E38 to E30
R32. Specialization from E8 to E4
R33. Specialization from E9 to E4
R34. Assignment from E14 to E11
