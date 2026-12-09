Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 22 elemen dan 15 hubungan.
Judul: A.4.1

Elemen:
E1. participant "Pool 1"
E2. participant "Pool 2"
E3. lane "Lane 1" (di dalam E1)
E4. lane "Lane 2" (di dalam E2)
E5. lane "Lane 3" (di dalam E2)
E6. startEvent "Start Event 2" (di dalam E4)
E7. startEvent "Start Event 1" (di dalam E3)
E8. task "Task 1" (di dalam E3)
E9. task "Task 3" (di dalam E4)
E10. subProcess "Expanded Sub-Process 1" (di dalam E4)
E11. subProcess "Expanded Sub-Process 2" (di dalam E5)
E12. startEvent "Start Event 3" (di dalam E10)
E13. startEvent "Start Event 4" (di dalam E11)
E14. task "Task 4" (di dalam E10)
E15. task "Task 6" (di dalam E11)
E16. endEvent "End Event 3" (di dalam E10)
E17. endEvent "End Event 4" (di dalam E11)
E18. task "Task 2" (di dalam E3)
E19. task "Task 5" (di dalam E4)
E20. endEvent "End Event 2" (di dalam E4)
E21. endEvent "End Event 5" (di dalam E5)
E22. endEvent "End Event 1" (di dalam E3)

Hubungan:
R1. messageFlow dari E19 ke E18 "Message Flow 2"
R2. messageFlow dari E8 ke E9 "Message Flow 1"
R3. sequenceFlow dari E7 ke E8
R4. sequenceFlow dari E8 ke E18
R5. sequenceFlow dari E18 ke E22
R6. sequenceFlow dari E12 ke E14
R7. sequenceFlow dari E14 ke E16
R8. sequenceFlow dari E13 ke E15
R9. sequenceFlow dari E15 ke E17
R10. sequenceFlow dari E11 ke E21
R11. sequenceFlow dari E10 ke E19
R12. sequenceFlow dari E9 ke E11
R13. sequenceFlow dari E6 ke E9
R14. sequenceFlow dari E9 ke E10
R15. sequenceFlow dari E19 ke E20
