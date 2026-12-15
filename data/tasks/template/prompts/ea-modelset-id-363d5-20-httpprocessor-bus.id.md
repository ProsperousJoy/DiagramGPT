Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 11 hubungan.
Judul: 20-HTTPProcessor & Bus

Elemen:
E1. Label (tanpa label)
E2. TechnologyFunction "HTTPProcessor"
E3. Path "<owner>/<app>/c"
E4. TechnologyFunction "CommandProcessor"
E5. TechnologyFunction "AppPartition"
E6. Path "<owner>/<app>/q"
E7. TechnologyFunction "QueryProcessor"
E8. Path "HTTPProcessorSender"
E9. TechnologyFunction "IBus"
E10. TechnologyFunction "HTTPProcessorController"

Hubungan:
R1. Flow dari E2 ke E3 "[]"
R2. Flow dari E2 ke E6 "[]"
R3. Flow dari E10 ke E8
R4. Association dari E9 ke E6 "[]"
R5. Association dari E9 ke E3 "[]"
R6. Flow dari E8 ke E2
R7. Flow dari E3 ke E4
R8. Flow dari E6 ke E7 "[]"
R9. Aggregation dari E5 ke E7 "[]"
R10. Flow dari E5 ke E9
R11. Aggregation dari E5 ke E4
