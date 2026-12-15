Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 6 elemen dan 6 hubungan.
Judul: SoaML::Contract

Elemen:
E1. Stereotype "Collaboration"
E2. Stereotype "ServiceArchitecture"
E3. Stereotype "Service Contract"
E4. Stereotype "CollaborationUse"
E5. Stereotype "Consumer"
E6. Stereotype "Provider"

Hubungan:
R1. Extension dengan aggregation=composite dari E1 ke ? "E_Collaboration_Collaboration1"
R2. Generalization dari E2 ke E1
R3. Generalization dari E3 ke E1
R4. Extension dengan aggregation=composite dari E4 ke ? "E_CollaborationUse_CollaborationUse1"
R5. Extension dengan aggregation=composite dari E5 ke ? "E_Consumer_Interface1"
R6. Extension dengan aggregation=composite dari E6 ke ? "E_Provider_Interface1"
