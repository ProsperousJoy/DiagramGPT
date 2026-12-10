Draw the following BPMN diagram in BPMN 2.0 XML. It has 20 elements and 15 relationships.
Title: A.4.0

Elements:
E1. participant "Pool"
E2. task "Task 1" (inside E1)
E3. task "Task 2" (inside E1)
E4. endEvent "End Event 1" (inside E1)
E5. startEvent "Start Event 1" (inside E1)
E6. lane "Lane 1"
E7. subProcess "Expanded Sub-Process 1" (inside E6)
E8. task "Task 4" (inside E7)
E9. task "Task 5" (inside E6)
E10. task "Task 3" (inside E6)
E11. endEvent "End Event 3" (inside E7)
E12. startEvent "Start Event 3" (inside E7)
E13. endEvent "End Event 2" (inside E6)
E14. startEvent "Start Event 2" (inside E6)
E15. lane "Lane 2"
E16. subProcess "Expanded Sub-Process 2" (inside E15)
E17. task "Task 6" (inside E16)
E18. endEvent "End Event 4" (inside E16)
E19. startEvent "Start Event 4" (inside E16)
E20. endEvent "End Event 5" (inside E15)

Relationships:
R1. sequenceFlow from E5 to E2
R2. sequenceFlow from E3 to E4
R3. sequenceFlow from E2 to E3
R4. sequenceFlow from E12 to E8
R5. sequenceFlow from E8 to E11
R6. sequenceFlow from E19 to E17
R7. sequenceFlow from E17 to E18
R8. sequenceFlow from E10 to E7
R9. sequenceFlow from E7 to E9
R10. sequenceFlow from E9 to E13
R11. sequenceFlow from E10 to E16
R12. sequenceFlow from E16 to E20
R13. sequenceFlow from E14 to E10
R14. messageFlow from E2 to E10 "Message Flow 1"
R15. messageFlow from E9 to E3 "Message Flow 2"
