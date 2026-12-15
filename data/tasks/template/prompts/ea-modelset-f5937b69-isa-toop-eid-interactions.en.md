Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 11 relationships.
Title: isa-toop-eid-interactions

Elements:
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

Relationships:
R1. Access with accessType=Write from E5 to E1
R2. Access with accessType=Write from E7 to E3
R3. Access with accessType=Write from E7 to E4
R4. Access with accessType=Read from E6 to E1
R5. Access with accessType=Write from E6 to E2
R6. Access with accessType=Read from E6 to E3
R7. Serving from E9 to E5
R8. Access with accessType=Write from E9 to E10
R9. Serving from E8 to E5
R10. Access with accessType=Write from E8 to E10
R11. Specialization from E10 to E1
