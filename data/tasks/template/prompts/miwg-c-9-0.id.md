Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 26 elemen dan 21 hubungan.
Judul: C.9.0

Elemen:
E1. participant "Customer Onboarding"
E2. serviceTask "Get credit score" (di dalam E1)
E3. businessRuleTask "Check application automatically" (di dalam E1)
E4. serviceTask "Deliver confirmation" (di dalam E1)
E5. serviceTask "Send confirmation" (di dalam E1)
E6. exclusiveGateway "Risk?" (di dalam E1)
E7. startEvent "Application received" (di dalam E1)
E8. endEvent "Application issued" (di dalam E1)
E9. callActivity "Manual Check" (di dalam E1)
E10. exclusiveGateway "Decision?" (di dalam E1)
E11. subProcess (tanpa label) (di dalam E1)
E12. userTask "Handle Timeout" (di dalam E11)
E13. boundaryEvent dengan errorEventDefinition "Fraud detected" (di dalam E9)
E14. startEvent dengan errorEventDefinition "Timeout" (di dalam E11)
E15. endEvent dengan messageEventDefinition "Timeout handled" (di dalam E11)
E16. sendTask "Report fraud" (di dalam E1)
E17. endEvent dengan terminateEventDefinition "Application canceled due to fraud" (di dalam E1)
E18. subProcess (tanpa label) (di dalam E1)
E19. serviceTask "Cancel application" (di dalam E18)
E20. parallelGateway (tanpa label) (di dalam E18)
E21. startEvent dengan messageEventDefinition "Cancelation requested" (di dalam E18)
E22. endEvent dengan messageEventDefinition "Customer notified about successful cancelation" (di dalam E18)
E23. serviceTask "Reject application" (di dalam E1)
E24. serviceTask "Send rejection" (di dalam E1)
E25. endEvent "Application rejected" (di dalam E1)
E26. endEvent dengan messageEventDefinition "Operations Team notified about successful cancelation" (di dalam E18)

Hubungan:
R1. sequenceFlow dari E2 ke E3
R2. sequenceFlow dari E23 ke E24
R3. sequenceFlow dari E24 ke E25
R4. sequenceFlow dari E6 ke E23 "Red (severe risk)"
R5. sequenceFlow dari E3 ke E6
R6. sequenceFlow dari E6 ke E4 "Green (no risk)"
R7. sequenceFlow dari E4 ke E5
R8. sequenceFlow dari E5 ke E8
R9. sequenceFlow dari E10 ke E4 "Application accepted"
R10. sequenceFlow dari E10 ke E23 "Application declined"
R11. sequenceFlow dari E7 ke E2
R12. sequenceFlow dari E6 ke E9 "Yellow (moderate risk)"
R13. sequenceFlow dari E9 ke E10
R14. sequenceFlow dari E13 ke E16
R15. sequenceFlow dari E16 ke E17
R16. sequenceFlow dari E14 ke E12
R17. sequenceFlow dari E12 ke E15
R18. sequenceFlow dari E21 ke E19
R19. sequenceFlow dari E19 ke E20
R20. sequenceFlow dari E20 ke E22
R21. sequenceFlow dari E20 ke E26
