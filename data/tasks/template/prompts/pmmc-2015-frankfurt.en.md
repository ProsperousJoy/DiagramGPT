Draw the following BPMN diagram in BPMN 2.0 XML. It has 44 elements and 53 relationships.
Title: Frankfurt

Elements:
E1. participant "Applicant"
E2. lane (no label) (inside E1)
E3. intermediateCatchEvent with messageEventDefinition "Accepted" (inside E2)
E4. intermediateCatchEvent with messageEventDefinition (no label) (inside E2)
E5. intermediateCatchEvent with messageEventDefinition "Provisional acceptance confirmed" (inside E2)
E6. task "Apply online" (inside E2)
E7. task "Send documents by post" (inside E2)
E8. task "Wait for results" (inside E2)
E9. task "Wait for bachelor's certificate" (inside E2)
E10. task "Send bachelor's certificate" (inside E2)
E11. exclusiveGateway (no label) (inside E2)
E12. eventBasedGateway (no label) (inside E2)
E13. exclusiveGateway (no label) (inside E2)
E14. exclusiveGateway (no label) (inside E2)
E15. exclusiveGateway (no label) (inside E2)
E16. exclusiveGateway (no label) (inside E2)
E17. startEvent (no label) (inside E2)
E18. intermediateCatchEvent with messageEventDefinition "Accepted provisionally" (inside E2)
E19. intermediateCatchEvent with messageEventDefinition "Certificate received" (inside E2)
E20. endEvent (no label) (inside E2)
E21. task "Take oral exam" (inside E2)
E22. intermediateCatchEvent with messageEventDefinition "Provisional acceptance cancelled" (inside E2)
E23. intermediateCatchEvent with messageEventDefinition "Rejected" (inside E2)
E24. participant "Goethe University Frankfurt"
E25. lane (no label) (inside E24)
E26. task "Send letter of acceptance" (inside E25)
E27. task "Conduct oral examination" (inside E25)
E28. task "Confirm provisional acceptance" (inside E25)
E29. task "Check documents" (inside E25)
E30. task "Evaluate" (inside E25)
E31. task "Send letter of provisional acceptance" (inside E25)
E32. task "Wait for Bachelor's certificate" (inside E25)
E33. task "Check certificate" (inside E25)
E34. exclusiveGateway (no label) (inside E25)
E35. exclusiveGateway (no label) (inside E25)
E36. exclusiveGateway (no label) (inside E25)
E37. exclusiveGateway (no label) (inside E25)
E38. exclusiveGateway (no label) (inside E25)
E39. exclusiveGateway (no label) (inside E25)
E40. startEvent with messageEventDefinition (no label) (inside E25)
E41. intermediateCatchEvent with messageEventDefinition "Certificate received" (inside E25)
E42. endEvent (no label) (inside E25)
E43. task "Cancel provisional acceptance" (inside E25)
E44. task "Send letter of rejection" (inside E25)

Relationships:
R1. messageFlow from E28 to E5
R2. messageFlow from E31 to E18
R3. messageFlow from E10 to E41
R4. messageFlow from E44 to E23
R5. messageFlow from E7 to E40
R6. messageFlow from E43 to E22
R7. messageFlow from E26 to E3
R8. sequenceFlow from E17 to E6
R9. sequenceFlow from E6 to E7
R10. sequenceFlow from E14 to E4 "Average grade is good or better"
R11. sequenceFlow from E7 to E11
R12. sequenceFlow from E21 to E13
R13. sequenceFlow from E11 to E21 "Less than 16 CP in mathematics"
R14. sequenceFlow from E13 to E8
R15. sequenceFlow from E8 to E12
R16. sequenceFlow from E12 to E18
R17. sequenceFlow from E12 to E3
R18. sequenceFlow from E12 to E23
R19. sequenceFlow from E18 to E9
R20. sequenceFlow from E9 to E19
R21. sequenceFlow from E19 to E10
R22. sequenceFlow from E10 to E14
R23. sequenceFlow from E4 to E5
R24. sequenceFlow from E14 to E22 "Average grade is less than good"
R25. sequenceFlow from E22 to E15
R26. sequenceFlow from E5 to E15
R27. sequenceFlow from E15 to E16
R28. sequenceFlow from E23 to E16
R29. sequenceFlow from E3 to E16
R30. sequenceFlow from E16 to E20
R31. sequenceFlow from E11 to E13 "Sufficient CP in mathematics"
R32. sequenceFlow from E29 to E36
R33. sequenceFlow from E37 to E30
R34. sequenceFlow from E30 to E34
R35. sequenceFlow from E34 to E44
R36. sequenceFlow from E34 to E26
R37. sequenceFlow from E34 to E31
R38. sequenceFlow from E35 to E42
R39. sequenceFlow from E31 to E32
R40. sequenceFlow from E32 to E41
R41. sequenceFlow from E40 to E29
R42. sequenceFlow from E36 to E27
R43. sequenceFlow from E27 to E37
R44. sequenceFlow from E36 to E37
R45. sequenceFlow from E44 to E35
R46. sequenceFlow from E26 to E35
R47. sequenceFlow from E41 to E33
R48. sequenceFlow from E33 to E38
R49. sequenceFlow from E38 to E28
R50. sequenceFlow from E38 to E43
R51. sequenceFlow from E43 to E39
R52. sequenceFlow from E28 to E39
R53. sequenceFlow from E39 to E35
