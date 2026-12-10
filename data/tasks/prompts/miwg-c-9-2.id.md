Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 21 elemen dan 12 hubungan.
Judul: C.9.2

Elemen:
E1. participant "Manual Check"
E2. userTask "Decide on application" (di dalam E1)
E3. startEvent "Decide Manually" (di dalam E1)
E4. endEvent "Manually Decided" (di dalam E1)
E5. boundaryEvent dengan timerEventDefinition "Timeout (7 days)" (di dalam E2)
E6. endEvent dengan errorEventDefinition "Timeout" (di dalam E1)
E7. subProcess (tanpa label) (di dalam E1)
E8. callActivity "Document Request" (di dalam E7)
E9. startEvent dengan messageEventDefinition, isInterrupting=false "Document requested" (di dalam E7)
E10. endEvent "Document Received" (di dalam E7)
E11. subProcess (tanpa label) (di dalam E1)
E12. sendTask "Notify customer about delay" (di dalam E11)
E13. userTask "Accelerate decision making" (di dalam E11)
E14. startEvent dengan timerEventDefinition, isInterrupting=false "Accelerated decision" (di dalam E11)
E15. endEvent "Decision accelerated" (di dalam E11)
E16. subProcess (tanpa label) (di dalam E1)
E17. userTask "Check for Fraud" (di dalam E16)
E18. exclusiveGateway "Fraud detected?" (di dalam E16)
E19. startEvent dengan messageEventDefinition, isInterrupting=false "Fraud suspected" (di dalam E16)
E20. endEvent "Fraud no detected" (di dalam E16)
E21. endEvent dengan errorEventDefinition "Fraud Detected" (di dalam E16)

Hubungan:
R1. sequenceFlow dari E3 ke E2
R2. sequenceFlow dari E2 ke E4
R3. sequenceFlow dari E5 ke E6
R4. sequenceFlow dari E9 ke E8
R5. sequenceFlow dari E8 ke E10
R6. sequenceFlow dari E14 ke E12
R7. sequenceFlow dari E13 ke E15
R8. sequenceFlow dari E12 ke E13
R9. sequenceFlow dari E19 ke E17
R10. sequenceFlow dari E18 ke E21 "Yes"
R11. sequenceFlow dari E17 ke E18
R12. sequenceFlow dari E18 ke E20 "No"
