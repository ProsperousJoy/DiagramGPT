Draw the following BPMN diagram in BPMN 2.0 XML. It has 42 elements and 47 relationships.
Title: Wuerzburg

Elements:
E1. participant "Applicant"
E2. lane (no label) (inside E1)
E3. task "Fill in printed form of application for international students" (inside E2)
E4. task "Send international application" (inside E2)
E5. task "Receive Commitment" (inside E2)
E6. task "Matriculate" (inside E2)
E7. task "Choose Uni" (inside E2)
E8. task "Waiting for response" (inside E2)
E9. exclusiveGateway (no label) (inside E2)
E10. startEvent (no label) (inside E2)
E11. exclusiveGateway (no label) (inside E2)
E12. exclusiveGateway (no label) (inside E2)
E13. exclusiveGateway (no label) (inside E2)
E14. endEvent (no label) (inside E2)
E15. task "Receive rejection" (inside E2)
E16. task "Fill in online form of application" (inside E2)
E17. task "Send german application" (inside E2)
E18. participant "University"
E19. lane "Administration Office" (inside E18)
E20. task "Send rejection" (inside E19)
E21. exclusiveGateway (no label) (inside E19)
E22. task "Precheck of documents" (inside E19)
E23. task "Checking for completeness" (inside E19)
E24. exclusiveGateway "Complete?" (inside E19)
E25. exclusiveGateway (no label) (inside E19)
E26. task "Send commitment" (inside E19)
E27. intermediateCatchEvent with messageEventDefinition (no label) (inside E19)
E28. startEvent (no label) (inside E19)
E29. intermediateCatchEvent with messageEventDefinition (no label) (inside E19)
E30. exclusiveGateway (no label) (inside E19)
E31. exclusiveGateway (no label) (inside E19)
E32. endEvent (no label) (inside E19)
E33. lane "Admission Office" (inside E18)
E34. task "Checking for contentual match" (inside E33)
E35. exclusiveGateway (no label) (inside E33)
E36. lane "Inernational Office" (inside E18)
E37. task "Checking for completeness" (inside E36)
E38. task "Check if has university entrance qualification" (inside E36)
E39. task "Check for DSH" (inside E36)
E40. exclusiveGateway "Complete?" (inside E36)
E41. exclusiveGateway (no label) (inside E36)
E42. exclusiveGateway (no label) (inside E36)

Relationships:
R1. messageFlow from E17 to E27
R2. messageFlow from E20 to E15
R3. messageFlow from E16 to E29
R4. messageFlow from E26 to E5
R5. messageFlow from E4 to E37
R6. sequenceFlow from E23 to E24
R7. sequenceFlow from E38 to E42
R8. sequenceFlow from E39 to E41
R9. sequenceFlow from E21 to E20
R10. sequenceFlow from E42 to E21 "No"
R11. sequenceFlow from E22 to E27
R12. sequenceFlow from E27 to E23
R13. sequenceFlow from E26 to E31
R14. sequenceFlow from E31 to E32
R15. sequenceFlow from E20 to E31
R16. sequenceFlow from E28 to E25
R17. sequenceFlow from E25 to E29
R18. sequenceFlow from E25 to E37
R19. sequenceFlow from E37 to E40
R20. sequenceFlow from E42 to E39 "Yes"
R21. sequenceFlow from E34 to E35
R22. sequenceFlow from E41 to E30
R23. sequenceFlow from E30 to E26
R24. sequenceFlow from E24 to E34
R25. sequenceFlow from E35 to E21 "No"
R26. sequenceFlow from E24 to E21 "No"
R27. sequenceFlow from E41 to E21
R28. sequenceFlow from E40 to E21 "No"
R29. sequenceFlow from E40 to E38 "Yes"
R30. sequenceFlow from E35 to E30 "Yes"
R31. sequenceFlow from E29 to E22
R32. sequenceFlow from E10 to E7
R33. sequenceFlow from E7 to E9
R34. sequenceFlow from E9 to E3
R35. sequenceFlow from E3 to E4
R36. sequenceFlow from E17 to E11
R37. sequenceFlow from E4 to E11
R38. sequenceFlow from E15 to E13
R39. sequenceFlow from E13 to E14
R40. sequenceFlow from E5 to E6
R41. sequenceFlow from E16 to E17
R42. sequenceFlow from E11 to E8
R43. sequenceFlow from E8 to E12
R44. sequenceFlow from E12 to E5
R45. sequenceFlow from E6 to E13
R46. sequenceFlow from E12 to E15
R47. sequenceFlow from E9 to E16
