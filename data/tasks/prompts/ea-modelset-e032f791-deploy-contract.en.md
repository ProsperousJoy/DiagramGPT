Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 9 relationships.
Title: Deploy contract

Elements:
E1. Artifact "Contract.json"
E2. ApplicationComponent "Ethereum blockchain"
E3. Artifact "Bytecode"
E4. ApplicationComponent "Compiler"
E5. ApplicationCollaboration "Contract registry"
E6. Artifact "Function signature"
E7. ApplicationComponent "Addtional services"
E8. ApplicationCollaboration "Contract source"
E9. Artifact "Contract.sol"

Relationships:
R1. Composition from E7 to E5
R2. Composition from E7 to E8
R3. Serving from E9 to E4
R4. Flow from E9 to E8
R5. Association from E4 to E6
R6. Association from E4 to E3
R7. Association from E4 to E1
R8. Flow from E6 to E5
R9. Flow from E3 to E2
