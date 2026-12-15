Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 11 hubungan.
Judul: isa-toop-eid-interactions

Elemen:
E1. DataObject "User Identity"
E2. DataObject "Local User Identity"
E3. DataObject "User Explicit Request"
E4. DataObject "User Approval"
E5. ApplicationFunction "User Identification"
E6. ApplicationFunction "Record Matching"
E7. ApplicationFunction "User Request Management"
E8. ApplicationFunction "Authentication Provision"
E9. ApplicationFunction "Attribute Provision"
E10. DataObject "SAML Token"

Hubungan:
R1. Access dengan accessType=Write dari E5 ke E1
R2. Access dengan accessType=Write dari E7 ke E3
R3. Access dengan accessType=Write dari E7 ke E4
R4. Access dengan accessType=Read dari E6 ke E1
R5. Access dengan accessType=Write dari E6 ke E2
R6. Access dengan accessType=Read dari E6 ke E3
R7. Serving dari E9 ke E5
R8. Access dengan accessType=Write dari E9 ke E10
R9. Serving dari E8 ke E5
R10. Access dengan accessType=Write dari E8 ke E10
R11. Specialization dari E10 ke E1
