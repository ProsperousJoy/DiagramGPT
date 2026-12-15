Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 23 elemen dan 26 hubungan.
Judul: R_j01

Elemen:
E1. textAnnotation "Assumption: The process can not be done if the machine is not connected"
E2. serviceTask "Report Repair and Service center"
E3. serviceTask "Check connection"
E4. serviceTask "Collect information from machine"
E5. serviceTask "Calculate OEE"
E6. serviceTask "Represent the result"
E7. userTask "Keep going"
E8. exclusiveGateway "Is the machine connected?"
E9. exclusiveGateway (tanpa label)
E10. exclusiveGateway "Is OEE is bellower than a certain percentage?"
E11. exclusiveGateway (tanpa label)
E12. startEvent "OEE check"
E13. endEvent "End"
E14. parallelGateway (tanpa label)
E15. textAnnotation "Assumption: The machine connection should be checked"
E16. exclusiveGateway (tanpa label)
E17. userTask "Notify the Repair and Service center"
E18. userTask "Stop the machine"
E19. serviceTask "Send engineer an email"
E20. exclusiveGateway "Has any engineer responded?"
E21. parallelGateway (tanpa label)
E22. userTask "Do the diagnosis/repair"
E23. serviceTask "Restart the machine"

Hubungan:
R1. sequenceFlow dari E12 ke E3
R2. sequenceFlow dari E3 ke E8
R3. sequenceFlow dari E8 ke E2 "No"
R4. sequenceFlow dari E4 ke E5
R5. sequenceFlow dari E10 ke E7 "No"
R6. sequenceFlow dari E9 ke E4
R7. sequenceFlow dari E8 ke E9
R8. sequenceFlow dari E5 ke E6
R9. sequenceFlow dari E16 ke E19
R10. sequenceFlow dari E19 ke E20
R11. sequenceFlow dari E17 ke E16
R12. sequenceFlow dari E21 ke E22
R13. sequenceFlow dari E10 ke E14
R14. sequenceFlow dari E6 ke E10
R15. sequenceFlow dari E20 ke E17 "No"
R16. sequenceFlow dari E20 ke E21
R17. sequenceFlow dari E14 ke E18
R18. sequenceFlow dari E14 ke E16
R19. sequenceFlow dari E18 ke E21
R20. sequenceFlow dari E7 ke E11
R21. sequenceFlow dari E11 ke E13
R22. sequenceFlow dari E22 ke E23
R23. sequenceFlow dari E23 ke E9
R24. sequenceFlow dari E2 ke E11
R25. association dari E15 ke E3
R26. association dari E1 ke E2
