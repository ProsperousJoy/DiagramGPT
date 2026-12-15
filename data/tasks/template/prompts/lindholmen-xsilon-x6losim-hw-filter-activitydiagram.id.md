Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 19 elemen dan 23 hubungan.
Judul: HW Filter ActivityDiagram

Elemen:
E1. Activity "Activity1"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. DecisionNode "IsPromisc" (di dalam E1)
E4. ActivityPartition "Accept Frame" (di dalam E1)
E5. DecisionNode "DecisionNode1" (di dalam E1)
E6. DecisionNode "DecisionNode2" (di dalam E1)
E7. DecisionNode "DecisionNode3" (di dalam E1)
E8. DecisionNode "DecisionNode4" (di dalam E1)
E9. DecisionNode "DecisionNode5" (di dalam E1)
E10. DecisionNode "DecisionNode6" (di dalam E1)
E11. ActivityPartition "RejectFrame" (di dalam E1)
E12. DecisionNode "DecisionNode7" (di dalam E1)
E13. DecisionNode "DecisionNode8" (di dalam E1)
E14. DecisionNode "DecisionNode9" (di dalam E1)
E15. DecisionNode "DecisionNode10" (di dalam E1)
E16. ActivityPartition "Reject" (di dalam E1)
E17. ActivityPartition "Accept" (di dalam E1)
E18. ActivityPartition "Accept" (di dalam E1)
E19. ActivityPartition "Reject" (di dalam E1)

Hubungan:
R1. ControlFlow dari E2 ke E3 "Rx Packet"
R2. ControlFlow dari E3 ke ? "Promisc"
R3. ControlFlow dari E3 ke E5 "Promisc No"
R4. ControlFlow dari E5 ke ? "Ack Frame"
R5. ControlFlow dari E5 ke E6 "Not Ack"
R6. ControlFlow dari E6 ke E14 "Beacon Frame"
R7. ControlFlow dari E14 ke ? "no"
R8. ControlFlow dari E14 ke ? "yes"
R9. ControlFlow dari E7 ke E15 "DA Mode == 00 (Elided)"
R10. ControlFlow dari E6 ke E7 "Not Beacon"
R11. ControlFlow dari E15 ke ? "no"
R12. ControlFlow dari E15 ke ? "yes"
R13. ControlFlow dari E7 ke E8
R14. ControlFlow dari E8 ke ? "no"
R15. ControlFlow dari E8 ke E9 "yes"
R16. ControlFlow dari E9 ke E10 "DA Mode != Short"
R17. ControlFlow dari E10 ke E12 "DA Mode == 11 (Ext)"
R18. ControlFlow dari E9 ke E13 "DA == 10 (Short)"
R19. ControlFlow dari E10 ke ? "Unknown DA Mode"
R20. ControlFlow dari E12 ke ? "yes"
R21. ControlFlow dari E12 ke ? "no"
R22. ControlFlow dari E13 ke ? "yes"
R23. ControlFlow dari E13 ke ? "no"
