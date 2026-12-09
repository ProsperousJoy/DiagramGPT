Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 10 elemen dan 13 hubungan.
Judul: Incident Management(Account Manager Only)

Elemen:
E1. participant "VIP customer"
E2. participant "Key account manager"
E3. manualTask "Explain solution" (di dalam E2)
E4. endEvent (tanpa label) (di dalam E2)
E5. manualTask "Get problem description" (di dalam E2)
E6. manualTask "Send mail to support system" (di dalam E2)
E7. exclusiveGateway "Can handle myself?" (di dalam E2)
E8. intermediateCatchEvent dengan messageEventDefinition "Answer received" (di dalam E2)
E9. startEvent dengan messageEventDefinition "Customer has a problem" (di dalam E2)
E10. participant "Trouble Ticket System"

Hubungan:
R1. sequenceFlow dari E9 ke E5
R2. sequenceFlow dari E5 ke E7
R3. sequenceFlow dari E7 ke E6 "no"
R4. sequenceFlow dari E7 ke E3 "yes"
R5. sequenceFlow dari E6 ke E8
R6. sequenceFlow dari E8 ke E3
R7. sequenceFlow dari E3 ke E4
R8. messageFlow dari E1 ke E5
R9. messageFlow dari E1 ke E9
R10. messageFlow dari E5 ke E1
R11. messageFlow dari E3 ke E1
R12. messageFlow dari E6 ke E10
R13. messageFlow dari E10 ke E8
