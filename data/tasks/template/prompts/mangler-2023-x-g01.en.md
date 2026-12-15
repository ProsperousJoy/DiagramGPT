Draw the following BPMN diagram in BPMN 2.0 XML. It has 27 elements and 32 relationships.
Title: X_g01

Elements:
E1. userTask "request activation"
E2. serviceTask "system checks eligibility"
E3. exclusiveGateway "person eligible?"
E4. serviceTask "system shows parallel courses and dates"
E5. userTask "select specific course"
E6. userTask "check if registered at eligible university"
E7. exclusiveGateway "already registered?"
E8. exclusiveGateway "eligible university?"
E9. exclusiveGateway (no label)
E10. userTask "connect to twitter account"
E11. userTask "invite friends to course"
E12. serviceTask "system issues course tickets"
E13. parallelGateway (no label)
E14. exclusiveGateway (no label)
E15. exclusiveGateway (no label)
E16. parallelGateway (no label)
E17. endEvent "end process"
E18. userTask "select course"
E19. exclusiveGateway (no label)
E20. exclusiveGateway "free spots?"
E21. userTask "register account"
E22. userTask "provide payment info"
E23. startEvent "wish to enroll in course"
E24. userTask "check if another course is interesting"
E25. userTask "log into account"
E26. exclusiveGateway (no label)
E27. exclusiveGateway (no label)

Relationships:
R1. sequenceFlow from E18 to E20
R2. sequenceFlow from E4 to E5
R3. sequenceFlow from E6 to E8
R4. sequenceFlow from E8 to E1 "no"
R5. sequenceFlow from E1 to E2
R6. sequenceFlow from E2 to E3
R7. sequenceFlow from E10 to E11
R8. sequenceFlow from E20 to E4 "yes"
R9. sequenceFlow from E7 to E6 "no"
R10. sequenceFlow from E25 to E16
R11. sequenceFlow from E16 to E10
R12. sequenceFlow from E24 to E27
R13. sequenceFlow from E13 to E12
R14. sequenceFlow from E11 to E13
R15. sequenceFlow from E22 to E13
R16. sequenceFlow from E20 to E24 "no"
R17. sequenceFlow from E5 to E7
R18. sequenceFlow from E23 to E19
R19. sequenceFlow from E19 to E18
R20. sequenceFlow from E27 to E19 "yes"
R21. sequenceFlow from E12 to E14
R22. sequenceFlow from E14 to E15
R23. sequenceFlow from E15 to E17
R24. sequenceFlow from E27 to E14 "no"
R25. sequenceFlow from E3 to E15 "no"
R26. sequenceFlow from E16 to E22
R27. sequenceFlow from E9 to E21
R28. sequenceFlow from E7 to E26
R29. sequenceFlow from E26 to E25
R30. sequenceFlow from E21 to E26
R31. sequenceFlow from E3 to E9 "yes"
R32. sequenceFlow from E8 to E9 "yes"
