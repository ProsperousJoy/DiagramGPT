Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 9 elemen dan 3 hubungan.
Judul: Test Architecture

Elemen:
E1. Class "Tester"
E2. Activity "Tester$behavior$1" (di dalam E1)
E3. Class "Target"
E4. Operation "trace" (di dalam E3)
E5. Activity "Target$behavior$1" (di dalam E3)
E6. Class "SemanticTest"
E7. Operation "getTestComponent" (di dalam E6)
E8. Operation "getTestTarget" (di dalam E6)
E9. Activity "AbstractSemanticTest$behavior$1" (di dalam E6)

Hubungan:
R1. Association dari E3 ke E1 "A_testable_tester"
R2. Association dari E1 ke E6 "test_tester"
R3. Association dari E3 ke E6 "test_target"
