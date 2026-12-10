Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 9 elemen dan 9 hubungan.
Judul: DeviceNode State Machine Diagram

Elemen:
E1. StateMachine "NetSim PhysicalMedium State Machine"
E2. Region (tanpa label) (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial2" (di dalam E2)
E4. State "Unregistered" (di dalam E2)
E5. State "Registering" (di dalam E2)
E6. Activity "start regTimer" (di dalam E5)
E7. State "Active" (di dalam E2)
E8. State "Tx" (di dalam E2)
E9. Pseudostate dengan kind=terminate "Close Socket and Destroy Node" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E4 "client socket connection accepted"
R2. Transition dari E4 ke E5 "sendRegistrationRequest"
R3. Transition dari E5 ke E9 "regTimer expires"
R4. Transition dari E5 ke E7 "receivedRegistrationConfirm"
R5. Transition dari E7 ke E8
R6. Transition dari E8 ke E7
R7. Transition dari E7 ke E9 "receivedDeregistrationReq"
R8. Transition dari E8 ke E9 "receivedDeregistration"
R9. Transition dari E5 ke E9 "receviedDeregistrationReq"
