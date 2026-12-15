Draw the following BPMN diagram in BPMN 2.0 XML. It has 38 elements and 44 relationships.
Title: TU_Munich

Elements:
E1. participant "Applicant"
E2. lane (no label) (inside E1)
E3. intermediateCatchEvent with messageEventDefinition "Accepted" (inside E2)
E4. intermediateCatchEvent with messageEventDefinition "Accepted" (inside E2)
E5. task "Apply online" (inside E2)
E6. task "Send documents by post" (inside E2)
E7. task "Wait for results" (inside E2)
E8. task "Go to the interview" (inside E2)
E9. eventBasedGateway (no label) (inside E2)
E10. eventBasedGateway (no label) (inside E2)
E11. exclusiveGateway (no label) (inside E2)
E12. exclusiveGateway (no label) (inside E2)
E13. startEvent (no label) (inside E2)
E14. intermediateCatchEvent with messageEventDefinition "Invited to an interview" (inside E2)
E15. endEvent (no label) (inside E2)
E16. intermediateCatchEvent with messageEventDefinition "Rejected" (inside E2)
E17. intermediateCatchEvent with messageEventDefinition "Rejected" (inside E2)
E18. participant "Technical University Munich"
E19. lane "Admission Office" (inside E18)
E20. task "Check bachelor's degree" (inside E19)
E21. exclusiveGateway (no label) (inside E19)
E22. startEvent with messageEventDefinition "Documents received" (inside E19)
E23. task "Check documents" (inside E19)
E24. task "Forward documents" (inside E19)
E25. exclusiveGateway (no label) (inside E19)
E26. endEvent (no label) (inside E19)
E27. lane "Department of Informatics" (inside E18)
E28. task "Send interview invitation" (inside E27)
E29. task "Send letter of rejection" (inside E27)
E30. exclusiveGateway (no label) (inside E27)
E31. task "Evaluate" (inside E27)
E32. task "Send letter of rejection" (inside E27)
E33. task "Conduct interview" (inside E27)
E34. exclusiveGateway (no label) (inside E27)
E35. exclusiveGateway (no label) (inside E27)
E36. exclusiveGateway (no label) (inside E27)
E37. task "Send letter of acceptance" (inside E27)
E38. task "Send letter of acceptance" (inside E27)

Relationships:
R1. messageFlow from E29 to E16
R2. messageFlow from E28 to E14
R3. messageFlow from E37 to E4
R4. messageFlow from E32 to E17
R5. messageFlow from E38 to E3
R6. messageFlow from E6 to E22
R7. sequenceFlow from E20 to E21
R8. sequenceFlow from E23 to E24
R9. sequenceFlow from E24 to E31
R10. sequenceFlow from E31 to E34
R11. sequenceFlow from E34 to E28
R12. sequenceFlow from E22 to E20
R13. sequenceFlow from E21 to E23 "Bridging courses <=30 CP"
R14. sequenceFlow from E34 to E32
R15. sequenceFlow from E34 to E38
R16. sequenceFlow from E32 to E35
R17. sequenceFlow from E38 to E35
R18. sequenceFlow from E28 to E35
R19. sequenceFlow from E35 to E33
R20. sequenceFlow from E33 to E36
R21. sequenceFlow from E36 to E29
R22. sequenceFlow from E36 to E37
R23. sequenceFlow from E37 to E30
R24. sequenceFlow from E29 to E30
R25. sequenceFlow from E30 to E25
R26. sequenceFlow from E25 to E26
R27. sequenceFlow from E21 to E25 "Bridging courses >30 CP"
R28. sequenceFlow from E13 to E5
R29. sequenceFlow from E5 to E6
R30. sequenceFlow from E6 to E7
R31. sequenceFlow from E7 to E9
R32. sequenceFlow from E8 to E10
R33. sequenceFlow from E10 to E4
R34. sequenceFlow from E10 to E16
R35. sequenceFlow from E16 to E11
R36. sequenceFlow from E4 to E11
R37. sequenceFlow from E11 to E12
R38. sequenceFlow from E12 to E15
R39. sequenceFlow from E9 to E17
R40. sequenceFlow from E9 to E3
R41. sequenceFlow from E3 to E12
R42. sequenceFlow from E17 to E12
R43. sequenceFlow from E14 to E8
R44. sequenceFlow from E9 to E14
