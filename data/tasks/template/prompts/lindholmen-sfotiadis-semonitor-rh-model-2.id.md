Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 21 elemen dan 3 hubungan.
Judul: RH Model 2

Elemen:
E1. Class "ReleaseInformation"
E2. Operation "getId" (di dalam E1)
E3. Operation "getDate" (di dalam E1)
E4. Operation "ReleaseInformation" (di dalam E1)
E5. Operation "getOperationChanges" (di dalam E1)
E6. Operation "getDSChanges" (di dalam E1)
E7. Operation "getOperationMetrics" (di dalam E1)
E8. Operation "getDSMetrics" (di dalam E1)
E9. Class "ChangeRecord"
E10. Operation "getAdditions" (di dalam E9)
E11. Operation "getDeletions" (di dalam E9)
E12. Operation "getChanges" (di dalam E9)
E13. Operation "ChangeRecord" (di dalam E9)
E14. Class "ReleaseHistory"
E15. Class "MetricsRecord"
E16. Operation "MetricsRecord" (di dalam E15)
E17. Operation "getTotalNumber" (di dalam E15)
E18. Operation "getGrowthRate" (di dalam E15)
E19. Operation "getComplexity" (di dalam E15)
E20. Operation "getTaskRate" (di dalam E15)
E21. Operation "getTimeSinceLastRelease" (di dalam E15)

Hubungan:
R1. Association dengan aggregation=composite dari E14 ke E1
R2. Association dengan aggregation=composite dari E15 ke E1
R3. Association dengan aggregation=composite dari E9 ke E1
