Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 27 elemen dan 22 hubungan.
Judul: Enterprise Security Model with Architecture & IT Security

Elemen:
E1. Label "Enterprise Security Model with Architecture & IT Security interfaces"
E2. BusinessFunction "Activities from EA domains including ESA"
E3. Stakeholder "Stakeholder"
E4. Driver "Driver"
E5. Goal "Goal"
E6. Constraint "Constraint"
E7. Assessment "Security Analysis & Ranking"
E8. Outcome "Solution Recommended"
E9. Requirement "Business Requirements"
E10. Capability "Capability"
E11. Capability "Solution Capability" (di dalam E10)
E12. Capability "Security Capability" (di dalam E10)
E13. Capability "Other Capability" (di dalam E10)
E14. BusinessFunction "Activities from IT Security (SA&A process)"
E15. Assessment "Statement of Sensitivity"
E16. Requirement "IT Security Requirement"
E17. ImplementationEvent "Implemented Security Control"
E18. Resource "Asset"
E19. Grouping "Recommended Security Control (SA&A process)"
E20. TechnologyService "Technical Security Control" (di dalam E19)
E21. TechnologyService "Operational Security Control" (di dalam E19)
E22. BusinessService "Management Security Controls" (di dalam E19)
E23. Value "Asset Value"
E24. Assessment "Vulnerability"
E25. Assessment "IT Security Risk"
E26. BusinessActor "Threat Agent"
E27. Assessment "Threat"

Hubungan:
R1. Association dengan isDirected=true dari E26 ke E27 "pose"
R2. Influence dari E24 ke E25
R3. Influence dari E23 ke E25
R4. Association dengan isDirected=true dari E27 ke E24 "exploit"
R5. Influence dari E27 ke E25
R6. Influence dari E19 ke E25
R7. Realization dari E19 ke E12 "Implement and test"
R8. Realization dari E19 ke E16 "realize"
R9. Influence dari E17 ke E16
R10. Association dari E4 ke E5
R11. Realization dari E9 ke E8
R12. Association dari E6 ke E9
R13. Influence dari E6 ke E5
R14. Association dengan isDirected=true dari E18 ke E23 "has"
R15. Assignment dari E18 ke E10
R16. Association dengan isDirected=true dari E18 ke E24 "has"
R17. Realization dari E10 ke E9
R18. Specialization dari E16 ke E9
R19. Association dari E3 ke E4
R20. Realization dari E8 ke E5
R21. Influence dari E15 ke E9
R22. Influence dari E7 ke E8
