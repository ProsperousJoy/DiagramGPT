Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 17 elemen dan 15 hubungan.
Judul: Incident Management level 1

Elemen:
E1. participant "VIP customer"
E2. participant "Software Company"
E3. lane "Account Manager" (di dalam E2)
E4. task "handle question" (di dalam E3)
E5. task "Explain solution" (di dalam E3)
E6. exclusiveGateway "can handle myself?" (di dalam E3)
E7. endEvent (tanpa label) (di dalam E3)
E8. startEvent dengan messageEventDefinition "question received" (di dalam E3)
E9. lane "1st level support" (di dalam E2)
E10. task "Handle 1st level issue" (di dalam E9)
E11. exclusiveGateway "Finished?" (di dalam E9)
E12. lane "2nd level support" (di dalam E2)
E13. task "Handle 2nd level issue" (di dalam E12)
E14. exclusiveGateway "Unsure?" (di dalam E12)
E15. lane "Software development" (di dalam E2)
E16. task "Provide feedback" (di dalam E15)
E17. textAnnotation "Sometimes opinion of development is needed" (di dalam E2)

Hubungan:
R1. sequenceFlow dari E11 ke E13 "no"
R2. sequenceFlow dari E14 ke E16 "Yes"
R3. sequenceFlow dari E11 ke E5 "Yes"
R4. sequenceFlow dari E14 ke E5 "No"
R5. sequenceFlow dari E16 ke E5
R6. sequenceFlow dari E13 ke E14
R7. sequenceFlow dari E5 ke E7
R8. sequenceFlow dari E8 ke E4
R9. sequenceFlow dari E4 ke E6
R10. sequenceFlow dari E6 ke E5 "Yes"
R11. sequenceFlow dari E6 ke E10 "No"
R12. sequenceFlow dari E10 ke E11
R13. association dari E17 ke E14
R14. messageFlow dari E1 ke E8
R15. messageFlow dari E5 ke E1
