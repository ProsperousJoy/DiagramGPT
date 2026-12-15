Draw the following BPMN diagram in BPMN 2.0 XML. It has 33 elements and 35 relationships.
Title: Cologne

Elements:
E1. participant "Applicant"
E2. lane (no label) (inside E1)
E3. task "Take aptitude test" (inside E2)
E4. task "Apply online" (inside E2)
E5. task "Send online protocäl" (inside E2)
E6. task "Send documents by post" (inside E2)
E7. task "Wait for results" (inside E2)
E8. exclusiveGateway (no label) (inside E2)
E9. parallelGateway (no label) (inside E2)
E10. parallelGateway (no label) (inside E2)
E11. exclusiveGateway (no label) (inside E2)
E12. eventBasedGateway (no label) (inside E2)
E13. exclusiveGateway (no label) (inside E2)
E14. startEvent (no label) (inside E2)
E15. intermediateCatchEvent with messageEventDefinition "Rejected" (inside E2)
E16. endEvent (no label) (inside E2)
E17. task "Pay for aptitude test" (inside E2)
E18. intermediateCatchEvent with messageEventDefinition "Accepted" (inside E2)
E19. participant "University of Cologne"
E20. lane (no label) (inside E19)
E21. task "Invite to an aptitude test" (inside E20)
E22. task "Send letter of acceptance" (inside E20)
E23. task "Check documents" (inside E20)
E24. task "Evaluate" (inside E20)
E25. task "Rank students according to GPA and the test results" (inside E20)
E26. exclusiveGateway (no label) (inside E20)
E27. exclusiveGateway (no label) (inside E20)
E28. exclusiveGateway (no label) (inside E20)
E29. exclusiveGateway (no label) (inside E20)
E30. endEvent (no label) (inside E20)
E31. startEvent with messageEventDefinition "Documents received" (inside E20)
E32. task "Keep in the applicant pool" (inside E20)
E33. task "Send letter of rejection" (inside E20)

Relationships:
R1. messageFlow from E22 to E18
R2. messageFlow from E33 to E15
R3. messageFlow from E6 to E31
R4. sequenceFlow from E14 to E4
R5. sequenceFlow from E4 to E5
R6. sequenceFlow from E5 to E6
R7. sequenceFlow from E9 to E3
R8. sequenceFlow from E9 to E17
R9. sequenceFlow from E3 to E10
R10. sequenceFlow from E17 to E10
R11. sequenceFlow from E6 to E8
R12. sequenceFlow from E8 to E9
R13. sequenceFlow from E10 to E11
R14. sequenceFlow from E8 to E11
R15. sequenceFlow from E11 to E7
R16. sequenceFlow from E7 to E12
R17. sequenceFlow from E12 to E18
R18. sequenceFlow from E12 to E15
R19. sequenceFlow from E18 to E13
R20. sequenceFlow from E15 to E13
R21. sequenceFlow from E13 to E16
R22. sequenceFlow from E27 to E32
R23. sequenceFlow from E27 to E21
R24. sequenceFlow from E32 to E28
R25. sequenceFlow from E23 to E24
R26. sequenceFlow from E24 to E27
R27. sequenceFlow from E25 to E29
R28. sequenceFlow from E29 to E33
R29. sequenceFlow from E33 to E26
R30. sequenceFlow from E26 to E30
R31. sequenceFlow from E31 to E23
R32. sequenceFlow from E21 to E28
R33. sequenceFlow from E28 to E25
R34. sequenceFlow from E29 to E22
R35. sequenceFlow from E22 to E26
