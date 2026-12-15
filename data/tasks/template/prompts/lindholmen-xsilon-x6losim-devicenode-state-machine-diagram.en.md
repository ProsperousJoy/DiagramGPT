Draw the following UML diagram in UML XMI. It has 9 elements and 9 relationships.
Title: DeviceNode State Machine Diagram

Elements:
E1. StateMachine "NetSim PhysicalMedium State Machine"
E2. Region (no label) (inside E1)
E3. Pseudostate with kind=initial "Initial2" (inside E2)
E4. State "Unregistered" (inside E2)
E5. State "Registering" (inside E2)
E6. Activity "start regTimer" (inside E5)
E7. State "Active" (inside E2)
E8. State "Tx" (inside E2)
E9. Pseudostate with kind=terminate "Close Socket and Destroy Node" (inside E2)

Relationships:
R1. Transition from E3 to E4 "client socket connection accepted"
R2. Transition from E4 to E5 "sendRegistrationRequest"
R3. Transition from E5 to E9 "regTimer expires"
R4. Transition from E5 to E7 "receivedRegistrationConfirm"
R5. Transition from E7 to E8
R6. Transition from E8 to E7
R7. Transition from E7 to E9 "receivedDeregistrationReq"
R8. Transition from E8 to E9 "receivedDeregistration"
R9. Transition from E5 to E9 "receviedDeregistrationReq"
