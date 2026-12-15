Draw the following UML diagram in UML XMI. It has 19 elements and 20 relationships.
Title: Node State Machine

Elements:
E1. StateMachine "NetSim PhysicalMedium State Machine"
E2. Region (no label) (inside E1)
E3. Pseudostate with kind=initial (no label) (inside E2)
E4. State "Idle" (inside E2)
E5. State "CCA" (inside E2)
E6. Activity "Start Backoff Timer" (inside E5)
E7. State "Tx Pkt" (inside E2)
E8. State "Wait Rx Ack" (inside E2)
E9. Activity "Start tAck Timer" (inside E8)
E10. State "Tx Ack" (inside E2)
E11. State "Rx Pkt" (inside E2)
E12. Activity "HW Frame Filtering" (inside E11)
E13. State "Idle" (inside E2)
E14. State "Interframe Spacing" (inside E2)
E15. Activity "Tx Interrupt" (inside E14)
E16. Activity "Start IFS Timer" (inside E14)
E17. State "Wait System Info" (inside E2)
E18. Activity "Wait for Sys Info Event" (inside E17)
E19. Activity "Send Registration Confirm" (inside E17)

Relationships:
R1. Transition from E4 to E5 "starttx"
R2. Transition from E5 to E7 "success || (timeout && (tos == 1 || tos == 2))"
R3. Transition from E5 to E4 "timeout && tos == 0"
R4. Transition from E7 to E14 "AR not set"
R5. Transition from E7 to E8 "AR Set"
R6. Transition from E8 to E5 "tAck expires && no Ack && txAttempt < maxRetries"
R7. Transition from E8 to E13 "tAck expires && no Ack && txAttempt == maxRetries"
R8. Transition from E4 to E11 "packet received on rx multicast address"
R9. Transition from E5 to E11 "packet received"
R10. Transition from E11 to E10 "Filter pass && AR bit set"
R11. Transition from E10 to E13 "Ack Transmitted"
R12. Transition from E3 to E17 "Rx Registration Req from NetSim"
R13. Transition from E11 to E13 "pkt crc fail"
R14. Transition from E11 to E13 "Filter Accept && AR bit not set"
R15. Transition from E11 to E4 "Filter Reject"
R16. Transition from E4 to E7 "mac bypassed"
R17. Transition from E8 to E14 "Ack Received && (seq check off || seq_num matches)"
R18. Transition from E14 to E4 "IFS timer expires"
R19. Transition from E17 to E4 "Sys Info Event Received"
R20. Transition from E17 to E17 "Rx Pkt (Drop)"
