Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 12 elemen dan 7 hubungan.
Judul: x60losim Sequence Diagram

Elemen:
E1. Interaction "Interaction1"
E2. Lifeline "QEMU Node" (di dalam E1)
E3. StateInvariant "CA" (di dalam E1)
E4. StateInvariant "Idle" (di dalam E8)
E5. StateInvariant "Tx Pkt" (di dalam E11)
E6. Lifeline "x60losim" (di dalam E1)
E7. CombinedFragment "CombinedFragment" (di dalam E10)
E8. InteractionOperand "InteractionOperand" (di dalam E7)
E9. CombinedFragment "CombinedFragment0" (di dalam E1)
E10. InteractionOperand "InteractionOperand" (di dalam E9)
E11. InteractionOperand "InteractionOperand0" (di dalam E9)
E12. InteractionOperand "InteractionOperand1" (di dalam E9)

Hubungan:
R1. Message dengan messageSort=asynchCall dari E2 ke E6 "CCA Request"
R2. Message dengan messageSort=asynchCall dari E6 ke E2 "CCA Request Fail"
R3. Message dengan messageSort=asynchCall dari ? ke ? "CCA Request"
R4. Message dengan messageSort=asynchCall dari ? ke ? "CCA Request Fail"
R5. Message dengan messageSort=asynchCall dari ? ke ? "CCA Request"
R6. Message dengan messageSort=asynchCall dari ? ke ? "CCA Request Channel Clear"
R7. Message dengan messageSort=asynchCall dari E2 ke E6 "TxPkt Indication"
