Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 11 elemen dan 3 hubungan.
Judul: Persist entity

Elemen:
E1. Interaction "Entity Int. - Persist entity"
E2. Lifeline "Actor" (di dalam E1)
E3. BehaviorExecutionSpecification "BehaviorExecSpec" (di dalam E1)
E4. Lifeline ": entityRepository" (di dalam E1)
E5. BehaviorExecutionSpecification "BehaviorExecSpec0" (di dalam E1)
E6. Lifeline ": dataSource" (di dalam E1)
E7. BehaviorExecutionSpecification "BehaviorExecSpec" (di dalam E10)
E8. BehaviorExecutionSpecification "BehaviorExecSpec" (di dalam E11)
E9. CombinedFragment "CombinedFragment" (di dalam E1)
E10. InteractionOperand "InteractionOperand" (di dalam E9)
E11. InteractionOperand "InteractionOperand0" (di dalam E9)

Hubungan:
R1. Message dengan messageSort=synchCall dari E2 ke E4 "save(entityMapping, entity)"
R2. Message dengan messageSort=synchCall dari E4 ke E6 "update(entityMapping, entity)"
R3. Message dengan messageSort=synchCall dari E4 ke E6 "insert(entityMapping, entity)"
