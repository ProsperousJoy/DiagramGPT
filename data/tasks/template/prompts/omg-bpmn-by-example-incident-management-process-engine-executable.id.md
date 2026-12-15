Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 13 elemen dan 11 hubungan.
Judul: Incident Management(Process Engine Executable)

Elemen:
E1. participant "Trouble Ticket System"
E2. lane "1st level support" (di dalam E1)
E3. scriptTask "Open ticket" (di dalam E2)
E4. userTask "edit 1st level ticket" (di dalam E2)
E5. sendTask "Send mail to account manager" (di dalam E2)
E6. scriptTask "Close ticket" (di dalam E2)
E7. exclusiveGateway "Result?" (di dalam E2)
E8. startEvent dengan messageEventDefinition "Issue received" (di dalam E2)
E9. endEvent (tanpa label) (di dalam E2)
E10. lane "2nd level support" (di dalam E1)
E11. userTask "edit 2nd level ticket" (di dalam E10)
E12. exclusiveGateway "Result?" (di dalam E10)
E13. serviceTask "Insert issue into product backlog" (di dalam E10)

Hubungan:
R1. sequenceFlow dari E8 ke E3
R2. sequenceFlow dari E3 ke E4
R3. sequenceFlow dari E4 ke E7
R4. sequenceFlow dari E7 ke E11 "2nd level issue"
R5. sequenceFlow dari E7 ke E5 "Issue resolved"
R6. sequenceFlow dari E11 ke E12
R7. sequenceFlow dari E12 ke E13 "Fix in Next release"
R8. sequenceFlow dari E12 ke E5 "Issue resolved"
R9. sequenceFlow dari E13 ke E5
R10. sequenceFlow dari E5 ke E6
R11. sequenceFlow dari E6 ke E9
