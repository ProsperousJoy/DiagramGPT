Draw the following BPMN diagram in BPMN 2.0 XML. It has 6 elements and 6 relationships.
Title: Examples - DI - Conversation

Elements:
E1. participant "Participant 1"
E2. participant "Participant 2"
E3. conversation "Conversation 1"
E4. conversation "Conversation 2"
E5. textAnnotation "Message annotation"
E6. participant "Participant 3"

Relationships:
R1. messageFlow from E1 to E6 "e"
R2. association from R1 to E5
R3. conversationLink from E1 to E3 "a"
R4. conversationLink from E3 to E2 "b"
R5. conversationLink from E4 to E2 "c"
R6. conversationLink from E4 to E6 "d"
