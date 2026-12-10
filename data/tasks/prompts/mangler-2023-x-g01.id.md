Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 27 elemen dan 32 hubungan.
Judul: X_g01

Elemen:
E1. userTask "request activation"
E2. serviceTask "system checks eligibility"
E3. exclusiveGateway "person eligible?"
E4. serviceTask "system shows parallel courses and dates"
E5. userTask "select specific course"
E6. userTask "check if registered at eligible university"
E7. exclusiveGateway "already registered?"
E8. exclusiveGateway "eligible university?"
E9. exclusiveGateway (tanpa label)
E10. userTask "connect to twitter account"
E11. userTask "invite friends to course"
E12. serviceTask "system issues course tickets"
E13. parallelGateway (tanpa label)
E14. exclusiveGateway (tanpa label)
E15. exclusiveGateway (tanpa label)
E16. parallelGateway (tanpa label)
E17. endEvent "end process"
E18. userTask "select course"
E19. exclusiveGateway (tanpa label)
E20. exclusiveGateway "free spots?"
E21. userTask "register account"
E22. userTask "provide payment info"
E23. startEvent "wish to enroll in course"
E24. userTask "check if another course is interesting"
E25. userTask "log into account"
E26. exclusiveGateway (tanpa label)
E27. exclusiveGateway (tanpa label)

Hubungan:
R1. sequenceFlow dari E18 ke E20
R2. sequenceFlow dari E4 ke E5
R3. sequenceFlow dari E6 ke E8
R4. sequenceFlow dari E8 ke E1 "no"
R5. sequenceFlow dari E1 ke E2
R6. sequenceFlow dari E2 ke E3
R7. sequenceFlow dari E10 ke E11
R8. sequenceFlow dari E20 ke E4 "yes"
R9. sequenceFlow dari E7 ke E6 "no"
R10. sequenceFlow dari E25 ke E16
R11. sequenceFlow dari E16 ke E10
R12. sequenceFlow dari E24 ke E27
R13. sequenceFlow dari E13 ke E12
R14. sequenceFlow dari E11 ke E13
R15. sequenceFlow dari E22 ke E13
R16. sequenceFlow dari E20 ke E24 "no"
R17. sequenceFlow dari E5 ke E7
R18. sequenceFlow dari E23 ke E19
R19. sequenceFlow dari E19 ke E18
R20. sequenceFlow dari E27 ke E19 "yes"
R21. sequenceFlow dari E12 ke E14
R22. sequenceFlow dari E14 ke E15
R23. sequenceFlow dari E15 ke E17
R24. sequenceFlow dari E27 ke E14 "no"
R25. sequenceFlow dari E3 ke E15 "no"
R26. sequenceFlow dari E16 ke E22
R27. sequenceFlow dari E9 ke E21
R28. sequenceFlow dari E7 ke E26
R29. sequenceFlow dari E26 ke E25
R30. sequenceFlow dari E21 ke E26
R31. sequenceFlow dari E3 ke E9 "yes"
R32. sequenceFlow dari E8 ke E9 "yes"
