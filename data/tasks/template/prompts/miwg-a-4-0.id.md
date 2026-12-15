Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 20 elemen dan 15 hubungan.
Judul: A.4.0

Elemen:
E1. participant "Pool"
E2. task "Task 1" (di dalam E1)
E3. task "Task 2" (di dalam E1)
E4. endEvent "End Event 1" (di dalam E1)
E5. startEvent "Start Event 1" (di dalam E1)
E6. lane "Lane 1"
E7. subProcess "Expanded Sub-Process 1" (di dalam E6)
E8. task "Task 4" (di dalam E7)
E9. task "Task 5" (di dalam E6)
E10. task "Task 3" (di dalam E6)
E11. endEvent "End Event 3" (di dalam E7)
E12. startEvent "Start Event 3" (di dalam E7)
E13. endEvent "End Event 2" (di dalam E6)
E14. startEvent "Start Event 2" (di dalam E6)
E15. lane "Lane 2"
E16. subProcess "Expanded Sub-Process 2" (di dalam E15)
E17. task "Task 6" (di dalam E16)
E18. endEvent "End Event 4" (di dalam E16)
E19. startEvent "Start Event 4" (di dalam E16)
E20. endEvent "End Event 5" (di dalam E15)

Hubungan:
R1. sequenceFlow dari E5 ke E2
R2. sequenceFlow dari E3 ke E4
R3. sequenceFlow dari E2 ke E3
R4. sequenceFlow dari E12 ke E8
R5. sequenceFlow dari E8 ke E11
R6. sequenceFlow dari E19 ke E17
R7. sequenceFlow dari E17 ke E18
R8. sequenceFlow dari E10 ke E7
R9. sequenceFlow dari E7 ke E9
R10. sequenceFlow dari E9 ke E13
R11. sequenceFlow dari E10 ke E16
R12. sequenceFlow dari E16 ke E20
R13. sequenceFlow dari E14 ke E10
R14. messageFlow dari E2 ke E10 "Message Flow 1"
R15. messageFlow dari E9 ke E3 "Message Flow 2"
