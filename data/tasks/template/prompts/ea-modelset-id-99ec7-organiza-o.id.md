Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 7 elemen dan 7 hubungan.
Judul: Organização

Elemen:
E1. BusinessActor "PICK"
E2. BusinessActor "Departamento de Vendas"
E3. BusinessActor "Departamento de Operações"
E4. BusinessActor "Departamento de Projetos"
E5. BusinessActor "Unidade de Hardware"
E6. BusinessActor "Unidade de Software"
E7. BusinessCollaboration "Equipa de Hardware e Software"

Hubungan:
R1. Aggregation dari E1 ke E2
R2. Aggregation dari E1 ke E4
R3. Aggregation dari E1 ke E3
R4. Aggregation dari E3 ke E5
R5. Aggregation dari E3 ke E6
R6. Aggregation dari E7 ke E5
R7. Aggregation dari E7 ke E6
