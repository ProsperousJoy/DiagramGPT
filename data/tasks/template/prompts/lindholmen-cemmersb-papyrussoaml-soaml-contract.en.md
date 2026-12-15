Draw the following UML diagram in UML XMI. It has 6 elements and 6 relationships.
Title: SoaML::Contract

Elements:
E1. Stereotype "Collaboration"
E2. Stereotype "ServiceArchitecture"
E3. Stereotype "Service Contract"
E4. Stereotype "CollaborationUse"
E5. Stereotype "Consumer"
E6. Stereotype "Provider"

Relationships:
R1. Extension with aggregation=composite from E1 to ? "E_Collaboration_Collaboration1"
R2. Generalization from E2 to E1
R3. Generalization from E3 to E1
R4. Extension with aggregation=composite from E4 to ? "E_CollaborationUse_CollaborationUse1"
R5. Extension with aggregation=composite from E5 to ? "E_Consumer_Interface1"
R6. Extension with aggregation=composite from E6 to ? "E_Provider_Interface1"
