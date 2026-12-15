Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 9 hubungan.
Judul: Deploy contract

Elemen:
E1. Artifact "Contract.json"
E2. ApplicationComponent "Ethereum blockchain"
E3. Artifact "Bytecode"
E4. ApplicationComponent "Compiler"
E5. ApplicationCollaboration "Contract registry"
E6. Artifact "Function signature"
E7. ApplicationComponent "Addtional services"
E8. ApplicationCollaboration "Contract source"
E9. Artifact "Contract.sol"

Hubungan:
R1. Composition dari E7 ke E5
R2. Composition dari E7 ke E8
R3. Serving dari E9 ke E4
R4. Flow dari E9 ke E8
R5. Association dari E4 ke E6
R6. Association dari E4 ke E3
R7. Association dari E4 ke E1
R8. Flow dari E6 ke E5
R9. Flow dari E3 ke E2
