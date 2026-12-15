Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 8 elemen dan 3 hubungan.
Judul: Examples - DI - Lanes and Nested Lanes

Elemen:
E1. lane "Lane 1"
E2. manualTask "Manual Task" (di dalam E1)
E3. lane "Lane 2"
E4. lane "Lane 2 - 1" (di dalam E3)
E5. subProcess "Sub Process" (di dalam E4)
E6. lane "Lane 2 - 2" (di dalam E3)
E7. userTask "User Task" (di dalam E6)
E8. dataObjectReference "Document" (di dalam E6)

Hubungan:
R1. dataInputAssociation dari E8 ke E7
R2. sequenceFlow dari E2 ke E5 "a"
R3. sequenceFlow dari E5 ke E7 "b"
