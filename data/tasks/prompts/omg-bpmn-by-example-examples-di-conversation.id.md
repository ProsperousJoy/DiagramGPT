Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 6 elemen dan 6 hubungan.
Judul: Examples - DI - Conversation

Elemen:
E1. participant "Participant 1"
E2. participant "Participant 2"
E3. conversation "Conversation 1"
E4. conversation "Conversation 2"
E5. textAnnotation "Message annotation"
E6. participant "Participant 3"

Hubungan:
R1. messageFlow dari E1 ke E6 "e"
R2. association dari R1 ke E5
R3. conversationLink dari E1 ke E3 "a"
R4. conversationLink dari E3 ke E2 "b"
R5. conversationLink dari E4 ke E2 "c"
R6. conversationLink dari E4 ke E6 "d"
