Draw the following UML diagram in UML XMI. It has 10 elements and 7 relationships.
Title: Retrieve entities

Elements:
E1. Interaction "Entity Int. - Retrieve entities"
E2. Lifeline "Actor" (inside E1)
E3. BehaviorExecutionSpecification "BehaviorExecSpec" (inside E1)
E4. Lifeline ": entityRepository" (inside E1)
E5. BehaviorExecutionSpecification "BehaviorExecSpec0" (inside E1)
E6. Lifeline "DataSourceManager" (inside E1)
E7. BehaviorExecutionSpecification "BehaviorExecSpec1" (inside E1)
E8. Lifeline ": dataSource" (inside E1)
E9. BehaviorExecutionSpecification "BehaviorExecSpec2" (inside E1)
E10. Lifeline ": entityMapping" (inside E1)

Relationships:
R1. Message with messageSort=synchCall from E2 to E4 "find(criteriaSet)"
R2. Message with messageSort=synchCall from E4 to E6 "getDataSource(dataSourceName)"
R3. Message with messageSort=reply from E6 to E4 "dataSource"
R4. Message with messageSort=createMessage from E4 to E10 "instanciateEntityMapping"
R5. Message with messageSort=createMessage from E6 to E8 "instantiateDataSource"
R6. Message with messageSort=synchCall from E4 to E8 "read(entityMapping, criteriaSet)"
R7. Message with messageSort=reply from E8 to E2 "entityCollection"
