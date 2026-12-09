Draw the following UML diagram in UML XMI. It has 15 elements and 17 relationships.
Title: StateMachineDiagram_BankATM

Elements:
E1. StateMachine "Bank ATM"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "Off" (inside E2)
E5. State "Self test" (inside E2)
E6. State "Idle" (inside E2)
E7. State "Maintenance" (inside E2)
E8. State "Out of Service" (inside E2)
E9. State "Serving Customer" (inside E2)
E10. Region "Region1" (inside E9)
E11. Pseudostate with kind=initial "Initial1" (inside E10)
E12. FinalState "FinalState2" (inside E10)
E13. State "Customer authentification" (inside E10)
E14. State "Selecting Customer" (inside E10)
E15. State "Transaction" (inside E10)

Relationships:
R1. Transition from E11 to E13
R2. Transition from E13 to E14
R3. Transition from E14 to E15
R4. Transition from E15 to E12
R5. Transition from E4 to E5 "Turn on / startup"
R6. Transition from E6 to E4 "Turn off / Shutdown"
R7. Transition from E5 to E6
R8. Transition from E7 to E5
R9. Transition from E5 to E8 "failure"
R10. Transition from E8 to E4 "Turn off / shutdown"
R11. Transition from E7 to E8 "failure"
R12. Transition from E8 to E7 "service"
R13. Transition from E6 to E7 "service"
R14. Transition from E9 to E8 "failure"
R15. Transition from E9 to E6 "cancel"
R16. Transition from E6 to E9 "card insered"
R17. Transition from E3 to E4
