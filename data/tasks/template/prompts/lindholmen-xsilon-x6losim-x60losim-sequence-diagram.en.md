Draw the following UML diagram in UML XMI. It has 12 elements and 7 relationships.
Title: x60losim Sequence Diagram

Elements:
E1. Interaction "Interaction1"
E2. Lifeline "QEMU Node" (inside E1)
E3. StateInvariant "CA" (inside E1)
E4. StateInvariant "Idle" (inside E8)
E5. StateInvariant "Tx Pkt" (inside E11)
E6. Lifeline "x60losim" (inside E1)
E7. CombinedFragment "CombinedFragment" (inside E10)
E8. InteractionOperand "InteractionOperand" (inside E7)
E9. CombinedFragment "CombinedFragment0" (inside E1)
E10. InteractionOperand "InteractionOperand" (inside E9)
E11. InteractionOperand "InteractionOperand0" (inside E9)
E12. InteractionOperand "InteractionOperand1" (inside E9)

Relationships:
R1. Message with messageSort=asynchCall from E2 to E6 "CCA Request"
R2. Message with messageSort=asynchCall from E6 to E2 "CCA Request Fail"
R3. Message with messageSort=asynchCall from ? to ? "CCA Request"
R4. Message with messageSort=asynchCall from ? to ? "CCA Request Fail"
R5. Message with messageSort=asynchCall from ? to ? "CCA Request"
R6. Message with messageSort=asynchCall from ? to ? "CCA Request Channel Clear"
R7. Message with messageSort=asynchCall from E2 to E6 "TxPkt Indication"
