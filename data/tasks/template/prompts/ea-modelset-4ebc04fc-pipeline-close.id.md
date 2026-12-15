Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 4 elemen dan 3 hubungan.
Judul: Pipeline - Close()

Elemen:
E1. TechnologyFunction "Pipeline.Close()"
E2. Requirement "Greacefull Shutdown"
E3. Path "stdin"
E4. Path "stdout: last"

Hubungan:
R1. Triggering dari E1 ke E3 "1. close"
R2. Triggering dari E1 ke E4 "2. range"
R3. Realization dari E1 ke E2
