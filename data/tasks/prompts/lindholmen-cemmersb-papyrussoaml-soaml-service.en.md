Draw the following UML diagram in UML XMI. It has 8 elements and 9 relationships.
Title: SoaML::Service

Elements:
E1. Stereotype "ServiceChannel"
E2. Stereotype "Participant"
E3. Stereotype "Agent"
E4. Stereotype "Property"
E5. Stereotype "ServiceInterface"
E6. Stereotype "Port"
E7. Stereotype "Request"
E8. Stereotype "Service"

Relationships:
R1. Extension with aggregation=composite from E5 to ? "E_ServiceInterface_Interface1"
R2. Extension with aggregation=composite from E6 to ? "E_Port_Port1"
R3. Extension with aggregation=composite from E8 to ? "E_Service_Port1"
R4. Extension with aggregation=composite from E7 to ? "E_Request_Port1"
R5. Generalization from E3 to E2
R6. Extension with aggregation=composite from E1 to ? "E_ServiceChannel_Connector1"
R7. Extension with aggregation=composite from E4 to ? "E_Property_Property1"
R8. Extension with aggregation=composite from E5 to ? "E_ServiceInterface_Class2"
R9. Extension with aggregation=composite from E2 to ? "E_Participant_Class1"
