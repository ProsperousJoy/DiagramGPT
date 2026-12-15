Draw the following BPMN diagram in BPMN 2.0 XML. It has 21 elements and 12 relationships.
Title: C.9.2

Elements:
E1. participant "Manual Check"
E2. userTask "Decide on application" (inside E1)
E3. startEvent "Decide Manually" (inside E1)
E4. endEvent "Manually Decided" (inside E1)
E5. boundaryEvent with timerEventDefinition "Timeout (7 days)" (inside E2)
E6. endEvent with errorEventDefinition "Timeout" (inside E1)
E7. subProcess (no label) (inside E1)
E8. callActivity "Document Request" (inside E7)
E9. startEvent with messageEventDefinition, isInterrupting=false "Document requested" (inside E7)
E10. endEvent "Document Received" (inside E7)
E11. subProcess (no label) (inside E1)
E12. sendTask "Notify customer about delay" (inside E11)
E13. userTask "Accelerate decision making" (inside E11)
E14. startEvent with timerEventDefinition, isInterrupting=false "Accelerated decision" (inside E11)
E15. endEvent "Decision accelerated" (inside E11)
E16. subProcess (no label) (inside E1)
E17. userTask "Check for Fraud" (inside E16)
E18. exclusiveGateway "Fraud detected?" (inside E16)
E19. startEvent with messageEventDefinition, isInterrupting=false "Fraud suspected" (inside E16)
E20. endEvent "Fraud no detected" (inside E16)
E21. endEvent with errorEventDefinition "Fraud Detected" (inside E16)

Relationships:
R1. sequenceFlow from E3 to E2
R2. sequenceFlow from E2 to E4
R3. sequenceFlow from E5 to E6
R4. sequenceFlow from E9 to E8
R5. sequenceFlow from E8 to E10
R6. sequenceFlow from E14 to E12
R7. sequenceFlow from E13 to E15
R8. sequenceFlow from E12 to E13
R9. sequenceFlow from E19 to E17
R10. sequenceFlow from E18 to E21 "Yes"
R11. sequenceFlow from E17 to E18
R12. sequenceFlow from E18 to E20 "No"
