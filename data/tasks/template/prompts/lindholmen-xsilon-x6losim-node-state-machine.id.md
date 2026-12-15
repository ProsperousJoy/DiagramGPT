Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 19 elemen dan 20 hubungan.
Judul: Node State Machine

Elemen:
E1. StateMachine "NetSim PhysicalMedium State Machine"
E2. Region (tanpa label) (di dalam E1)
E3. Pseudostate dengan kind=initial (tanpa label) (di dalam E2)
E4. State "Idle" (di dalam E2)
E5. State "CCA" (di dalam E2)
E6. Activity "Start Backoff Timer" (di dalam E5)
E7. State "Tx Pkt" (di dalam E2)
E8. State "Wait Rx Ack" (di dalam E2)
E9. Activity "Start tAck Timer" (di dalam E8)
E10. State "Tx Ack" (di dalam E2)
E11. State "Rx Pkt" (di dalam E2)
E12. Activity "HW Frame Filtering" (di dalam E11)
E13. State "Idle" (di dalam E2)
E14. State "Interframe Spacing" (di dalam E2)
E15. Activity "Tx Interrupt" (di dalam E14)
E16. Activity "Start IFS Timer" (di dalam E14)
E17. State "Wait System Info" (di dalam E2)
E18. Activity "Wait for Sys Info Event" (di dalam E17)
E19. Activity "Send Registration Confirm" (di dalam E17)

Hubungan:
R1. Transition dari E4 ke E5 "starttx"
R2. Transition dari E5 ke E7 "success || (timeout && (tos == 1 || tos == 2))"
R3. Transition dari E5 ke E4 "timeout && tos == 0"
R4. Transition dari E7 ke E14 "AR not set"
R5. Transition dari E7 ke E8 "AR Set"
R6. Transition dari E8 ke E5 "tAck expires && no Ack && txAttempt < maxRetries"
R7. Transition dari E8 ke E13 "tAck expires && no Ack && txAttempt == maxRetries"
R8. Transition dari E4 ke E11 "packet received on rx multicast address"
R9. Transition dari E5 ke E11 "packet received"
R10. Transition dari E11 ke E10 "Filter pass && AR bit set"
R11. Transition dari E10 ke E13 "Ack Transmitted"
R12. Transition dari E3 ke E17 "Rx Registration Req from NetSim"
R13. Transition dari E11 ke E13 "pkt crc fail"
R14. Transition dari E11 ke E13 "Filter Accept && AR bit not set"
R15. Transition dari E11 ke E4 "Filter Reject"
R16. Transition dari E4 ke E7 "mac bypassed"
R17. Transition dari E8 ke E14 "Ack Received && (seq check off || seq_num matches)"
R18. Transition dari E14 ke E4 "IFS timer expires"
R19. Transition dari E17 ke E4 "Sys Info Event Received"
R20. Transition dari E17 ke E17 "Rx Pkt (Drop)"
