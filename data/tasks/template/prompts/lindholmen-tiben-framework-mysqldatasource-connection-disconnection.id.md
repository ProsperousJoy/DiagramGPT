Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 6 elemen dan 3 hubungan.
Judul: MysqlDataSource - Connection / Disconnection

Elemen:
E1. Interaction "MysqlDataSource Int. - Connection / Disconnection"
E2. Lifeline ": MysqlDataSource" (di dalam E1)
E3. BehaviorExecutionSpecification "BehaviorExecSpec" (di dalam E1)
E4. Lifeline "Driver" (di dalam E1)
E5. BehaviorExecutionSpecification "BehaviorExecSpec4" (di dalam E1)
E6. BehaviorExecutionSpecification "BehaviorExecSpec5" (di dalam E1)

Hubungan:
R1. Message dengan messageSort=synchCall dari E2 ke E4 "connect(host, userName, password, dataBaseName)"
R2. Message dengan messageSort=synchCall dari E2 ke E4 "disconnect(connexion)"
R3. Message dengan messageSort=reply dari E4 ke E2 "connexion"
