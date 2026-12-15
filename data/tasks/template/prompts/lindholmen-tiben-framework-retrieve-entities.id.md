Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 10 elemen dan 7 hubungan.
Judul: Retrieve entities

Elemen:
E1. Interaction "Entity Int. - Retrieve entities"
E2. Lifeline "Actor" (di dalam E1)
E3. BehaviorExecutionSpecification "BehaviorExecSpec" (di dalam E1)
E4. Lifeline ": entityRepository" (di dalam E1)
E5. BehaviorExecutionSpecification "BehaviorExecSpec0" (di dalam E1)
E6. Lifeline "DataSourceManager" (di dalam E1)
E7. BehaviorExecutionSpecification "BehaviorExecSpec1" (di dalam E1)
E8. Lifeline ": dataSource" (di dalam E1)
E9. BehaviorExecutionSpecification "BehaviorExecSpec2" (di dalam E1)
E10. Lifeline ": entityMapping" (di dalam E1)

Hubungan:
R1. Message dengan messageSort=synchCall dari E2 ke E4 "find(criteriaSet)"
R2. Message dengan messageSort=synchCall dari E4 ke E6 "getDataSource(dataSourceName)"
R3. Message dengan messageSort=reply dari E6 ke E4 "dataSource"
R4. Message dengan messageSort=createMessage dari E4 ke E10 "instanciateEntityMapping"
R5. Message dengan messageSort=createMessage dari E6 ke E8 "instantiateDataSource"
R6. Message dengan messageSort=synchCall dari E4 ke E8 "read(entityMapping, criteriaSet)"
R7. Message dengan messageSort=reply dari E8 ke E2 "entityCollection"
