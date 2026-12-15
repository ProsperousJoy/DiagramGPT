Draw the following BPMN diagram in BPMN 2.0 XML. It has 22 elements and 15 relationships.
Title: A.4.1

Elements:
E1. participant "Pool 1"
E2. participant "Pool 2"
E3. lane "Lane 1" (inside E1)
E4. lane "Lane 2" (inside E2)
E5. lane "Lane 3" (inside E2)
E6. startEvent "Start Event 2" (inside E4)
E7. startEvent "Start Event 1" (inside E3)
E8. task "Task 1" (inside E3)
E9. task "Task 3" (inside E4)
E10. subProcess "Expanded Sub-Process 1" (inside E4)
E11. subProcess "Expanded Sub-Process 2" (inside E5)
E12. startEvent "Start Event 3" (inside E10)
E13. startEvent "Start Event 4" (inside E11)
E14. task "Task 4" (inside E10)
E15. task "Task 6" (inside E11)
E16. endEvent "End Event 3" (inside E10)
E17. endEvent "End Event 4" (inside E11)
E18. task "Task 2" (inside E3)
E19. task "Task 5" (inside E4)
E20. endEvent "End Event 2" (inside E4)
E21. endEvent "End Event 5" (inside E5)
E22. endEvent "End Event 1" (inside E3)

Relationships:
R1. messageFlow from E19 to E18 "Message Flow 2"
R2. messageFlow from E8 to E9 "Message Flow 1"
R3. sequenceFlow from E7 to E8
R4. sequenceFlow from E8 to E18
R5. sequenceFlow from E18 to E22
R6. sequenceFlow from E12 to E14
R7. sequenceFlow from E14 to E16
R8. sequenceFlow from E13 to E15
R9. sequenceFlow from E15 to E17
R10. sequenceFlow from E11 to E21
R11. sequenceFlow from E10 to E19
R12. sequenceFlow from E9 to E11
R13. sequenceFlow from E6 to E9
R14. sequenceFlow from E9 to E10
R15. sequenceFlow from E19 to E20
