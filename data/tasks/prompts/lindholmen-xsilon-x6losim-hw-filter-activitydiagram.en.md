Draw the following UML diagram in UML XMI. It has 19 elements and 23 relationships.
Title: HW Filter ActivityDiagram

Elements:
E1. Activity "Activity1"
E2. InitialNode "InitialNode1" (inside E1)
E3. DecisionNode "IsPromisc" (inside E1)
E4. ActivityPartition "Accept Frame" (inside E1)
E5. DecisionNode "DecisionNode1" (inside E1)
E6. DecisionNode "DecisionNode2" (inside E1)
E7. DecisionNode "DecisionNode3" (inside E1)
E8. DecisionNode "DecisionNode4" (inside E1)
E9. DecisionNode "DecisionNode5" (inside E1)
E10. DecisionNode "DecisionNode6" (inside E1)
E11. ActivityPartition "RejectFrame" (inside E1)
E12. DecisionNode "DecisionNode7" (inside E1)
E13. DecisionNode "DecisionNode8" (inside E1)
E14. DecisionNode "DecisionNode9" (inside E1)
E15. DecisionNode "DecisionNode10" (inside E1)
E16. ActivityPartition "Reject" (inside E1)
E17. ActivityPartition "Accept" (inside E1)
E18. ActivityPartition "Accept" (inside E1)
E19. ActivityPartition "Reject" (inside E1)

Relationships:
R1. ControlFlow from E2 to E3 "Rx Packet"
R2. ControlFlow from E3 to ? "Promisc"
R3. ControlFlow from E3 to E5 "Promisc No"
R4. ControlFlow from E5 to ? "Ack Frame"
R5. ControlFlow from E5 to E6 "Not Ack"
R6. ControlFlow from E6 to E14 "Beacon Frame"
R7. ControlFlow from E14 to ? "no"
R8. ControlFlow from E14 to ? "yes"
R9. ControlFlow from E7 to E15 "DA Mode == 00 (Elided)"
R10. ControlFlow from E6 to E7 "Not Beacon"
R11. ControlFlow from E15 to ? "no"
R12. ControlFlow from E15 to ? "yes"
R13. ControlFlow from E7 to E8
R14. ControlFlow from E8 to ? "no"
R15. ControlFlow from E8 to E9 "yes"
R16. ControlFlow from E9 to E10 "DA Mode != Short"
R17. ControlFlow from E10 to E12 "DA Mode == 11 (Ext)"
R18. ControlFlow from E9 to E13 "DA == 10 (Short)"
R19. ControlFlow from E10 to ? "Unknown DA Mode"
R20. ControlFlow from E12 to ? "yes"
R21. ControlFlow from E12 to ? "no"
R22. ControlFlow from E13 to ? "yes"
R23. ControlFlow from E13 to ? "no"
