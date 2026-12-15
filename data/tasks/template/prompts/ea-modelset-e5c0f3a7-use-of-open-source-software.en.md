Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 20 elements and 24 relationships.
Title: Use of Open Source Software

Elements:
E1. Grouping "Selecting Opensource Software"
E2. BusinessProcess "Use Open Source Software Without Modification" (inside E1)
E3. BusinessEvent "Developing a solution" (inside E1)
E4. BusinessProcess "Verify Open Source Software Ownership or Licence" (inside E1)
E5. BusinessProcess "Evaluate Support Options" (inside E1)
E6. BusinessProcess "Register to Open Resource Exchange" (inside E1)
E7. OrJunction "Junction" (inside E1)
E8. OrJunction "Junction" (inside E1)
E9. BusinessProcess "Use Open Source Software With Modifications" (inside E1)
E10. BusinessProcess "Actively and Fairly Consider Open Source Software" (inside E1)
E11. Constraint "Avoid Open Core"
E12. Principle "Open Source Standard"
E13. Constraint "Selecting Open Source Software First"
E14. Requirement "C.2.3.8.1 Use open standards and open source software first"
E15. Driver "Mandatory Procedures for Enterprise Architecture Assessment"
E16. Principle "Directive on Management of Information Technology"
E17. Requirement "A strong user community"
E18. Requirement "A strong developer community"
E19. Requirement "User documentation"
E20. Requirement "Security Assessments"

Relationships:
R1. Association from E16 to E15 "Associated"
R2. Influence from E14 to E13
R3. Association from E15 to E14
R4. Association from E10 to E11
R5. Association from E10 to E13
R6. Association from E10 to E17
R7. Association from E10 to E18
R8. Association from E10 to E19
R9. Association from E10 to E20
R10. Realization from E11 to E12
R11. Realization from E13 to E12
R12. Realization from E18 to E12
R13. Realization from E17 to E12
R14. Realization from E19 to E12
R15. Realization from E20 to E12
R16. Flow from E2 to E8
R17. Flow from E8 to E6
R18. Flow from E10 to E4
R19. Flow from E3 to E10
R20. Flow from E9 to E8
R21. Flow from E4 to E5
R22. Flow from E5 to E7
R23. Flow from E7 to E2
R24. Flow from E7 to E9
