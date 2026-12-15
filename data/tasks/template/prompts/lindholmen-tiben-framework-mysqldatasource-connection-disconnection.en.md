Draw the following UML diagram in UML XMI. It has 6 elements and 3 relationships.
Title: MysqlDataSource - Connection / Disconnection

Elements:
E1. Interaction "MysqlDataSource Int. - Connection / Disconnection"
E2. Lifeline ": MysqlDataSource" (inside E1)
E3. BehaviorExecutionSpecification "BehaviorExecSpec" (inside E1)
E4. Lifeline "Driver" (inside E1)
E5. BehaviorExecutionSpecification "BehaviorExecSpec4" (inside E1)
E6. BehaviorExecutionSpecification "BehaviorExecSpec5" (inside E1)

Relationships:
R1. Message with messageSort=synchCall from E2 to E4 "connect(host, userName, password, dataBaseName)"
R2. Message with messageSort=synchCall from E2 to E4 "disconnect(connexion)"
R3. Message with messageSort=reply from E4 to E2 "connexion"
