Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 6 elemen dan 2 hubungan.
Judul: Examples - DI - Vertical Collaboration

Elemen:
E1. participant "Pool A"
E2. participant "Pool B"
E3. lane "Lane 1" (di dalam E1)
E4. lane "Lane 2" (di dalam E1)
E5. sendTask "Sending" (di dalam E4)
E6. receiveTask "Receiving" (di dalam E3)

Hubungan:
R1. messageFlow dari E2 ke E6 "b"
R2. messageFlow dari E5 ke E2 "a"
