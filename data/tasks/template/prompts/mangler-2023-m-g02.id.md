Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 28 elemen dan 32 hubungan.
Judul: M_g02

Elemen:
E1. textAnnotation "Assumption: The customer registration should be checked"
E2. sendTask "Send customer the bill"
E3. serviceTask "Check registration"
E4. userTask "Develop basic design"
E5. userTask "Order lego brick sets"
E6. userTask "Sort parts into containers"
E7. serviceTask "Check the subcomponent"
E8. userTask "Assemble machine"
E9. exclusiveGateway "Is Registered?"
E10. exclusiveGateway (tanpa label)
E11. exclusiveGateway "Is more subcomponents needed?"
E12. parallelGateway (tanpa label)
E13. parallelGateway (tanpa label)
E14. startEvent "Custom machine building"
E15. endEvent "End"
E16. userTask "Deliver customer the machine package"
E17. serviceTask "Report Manufacturing company"
E18. textAnnotation "Assumption: The request can not be done if the customer is not registered"
E19. textAnnotation "Assumption: If it needs more subcomponent it means more part would be also needed!!"
E20. userTask "Test subcomponent"
E21. userTask "Build subcomponent"
E22. serviceTask "Check the parts"
E23. exclusiveGateway "Does it passed the test?"
E24. exclusiveGateway (tanpa label)
E25. exclusiveGateway "Is more parts needed?"
E26. exclusiveGateway (tanpa label)
E27. userTask "Reorder individual parts"
E28. userTask "Redesign subcomponent"

Hubungan:
R1. sequenceFlow dari E22 ke E25
R2. sequenceFlow dari E5 ke E6
R3. sequenceFlow dari E6 ke E10
R4. sequenceFlow dari E26 ke E22
R5. sequenceFlow dari E14 ke E3
R6. sequenceFlow dari E4 ke E5
R7. sequenceFlow dari E27 ke E26
R8. sequenceFlow dari E21 ke E20
R9. sequenceFlow dari E20 ke E23
R10. sequenceFlow dari E24 ke E21
R11. sequenceFlow dari E3 ke E9
R12. sequenceFlow dari E10 ke E7
R13. sequenceFlow dari E7 ke E11
R14. sequenceFlow dari E28 ke E24
R15. sequenceFlow dari E8 ke E12
R16. sequenceFlow dari E12 ke E2
R17. sequenceFlow dari E12 ke E16
R18. sequenceFlow dari E16 ke E13
R19. sequenceFlow dari E2 ke E13
R20. sequenceFlow dari E13 ke E15
R21. sequenceFlow dari E9 ke E4
R22. sequenceFlow dari E11 ke E26
R23. sequenceFlow dari E25 ke E24
R24. sequenceFlow dari E23 ke E10
R25. sequenceFlow dari E9 ke E17 "No"
R26. sequenceFlow dari E11 ke E8 "No"
R27. sequenceFlow dari E25 ke E27 "Yes"
R28. sequenceFlow dari E23 ke E28 "No"
R29. sequenceFlow dari E17 ke E15
R30. association dari E17 ke E18
R31. association dari E3 ke E1
R32. association dari E11 ke E19
