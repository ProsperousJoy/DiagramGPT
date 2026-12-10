Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 8 elemen dan 9 hubungan.
Judul: SoaML::Service

Elemen:
E1. Stereotype "ServiceChannel"
E2. Stereotype "Participant"
E3. Stereotype "Agent"
E4. Stereotype "Property"
E5. Stereotype "ServiceInterface"
E6. Stereotype "Port"
E7. Stereotype "Request"
E8. Stereotype "Service"

Hubungan:
R1. Extension dengan aggregation=composite dari E5 ke ? "E_ServiceInterface_Interface1"
R2. Extension dengan aggregation=composite dari E6 ke ? "E_Port_Port1"
R3. Extension dengan aggregation=composite dari E8 ke ? "E_Service_Port1"
R4. Extension dengan aggregation=composite dari E7 ke ? "E_Request_Port1"
R5. Generalization dari E3 ke E2
R6. Extension dengan aggregation=composite dari E1 ke ? "E_ServiceChannel_Connector1"
R7. Extension dengan aggregation=composite dari E4 ke ? "E_Property_Property1"
R8. Extension dengan aggregation=composite dari E5 ke ? "E_ServiceInterface_Class2"
R9. Extension dengan aggregation=composite dari E2 ke ? "E_Participant_Class1"
