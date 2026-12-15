Draw the following UML diagram in UML XMI. It has 21 elements and 3 relationships.
Title: RH Model 2

Elements:
E1. Class "ReleaseInformation"
E2. Operation "getId" (inside E1)
E3. Operation "getDate" (inside E1)
E4. Operation "ReleaseInformation" (inside E1)
E5. Operation "getOperationChanges" (inside E1)
E6. Operation "getDSChanges" (inside E1)
E7. Operation "getOperationMetrics" (inside E1)
E8. Operation "getDSMetrics" (inside E1)
E9. Class "ChangeRecord"
E10. Operation "getAdditions" (inside E9)
E11. Operation "getDeletions" (inside E9)
E12. Operation "getChanges" (inside E9)
E13. Operation "ChangeRecord" (inside E9)
E14. Class "ReleaseHistory"
E15. Class "MetricsRecord"
E16. Operation "MetricsRecord" (inside E15)
E17. Operation "getTotalNumber" (inside E15)
E18. Operation "getGrowthRate" (inside E15)
E19. Operation "getComplexity" (inside E15)
E20. Operation "getTaskRate" (inside E15)
E21. Operation "getTimeSinceLastRelease" (inside E15)

Relationships:
R1. Association with aggregation=composite from E14 to E1
R2. Association with aggregation=composite from E15 to E1
R3. Association with aggregation=composite from E9 to E1
