Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 18 elemen dan 21 hubungan.
Judul: BIAN MetaModel

Elemen:
E1. Label (tanpa label)
E2. Label "2021-05-08"
E3. Grouping "Business Area"
E4. Capability "Business Capability"
E5. Capability "Business Domain"
E6. BusinessObject "Analytics Object"
E7. BusinessInteraction "Functional Pattern"
E8. BusinessFunction "Action Term"
E9. Capability "Service Domain"
E10. BusinessObject "Generic Artifact"
E11. BusinessObject "Behavior Qualifier Type"
E12. BusinessObject "Asset Type"
E13. BusinessObject "Control Record"
E14. BusinessObject "Behavior Qualifier"
E15. BusinessService "Service Group"
E16. Requirement "Condition"
E17. BusinessService "Service Operation"
E18. BusinessObject "Message"

Hubungan:
R1. Composition dari E3 ke E5
R2. Composition dari E5 ke E5
R3. Composition dari E5 ke E9
R4. Serving dari E9 ke E4
R5. Realization dari E6 ke E9
R6. Composition dari E4 ke E4
R7. Realization dari E7 ke E9
R8. Access dengan accessType=ReadWrite dari E7 ke E10
R9. Aggregation dari E7 ke E8
R10. Aggregation dari E10 ke E11
R11. Aggregation dari E10 ke E13
R12. Realization dari E8 ke E17
R13. Aggregation dari E11 ke E14
R14. Aggregation dari E13 ke E14
R15. Realization dari E13 ke E9
R16. Realization dari E15 ke E9
R17. Composition dari E15 ke E17
R18. Realization dari E12 ke E9
R19. Access dengan accessType=Write dari E17 ke E18 "output message"
R20. Access dengan accessType=Read dari E17 ke E18 "input message"
R21. Realization dari E17 ke E16 "precondition / post condition"
