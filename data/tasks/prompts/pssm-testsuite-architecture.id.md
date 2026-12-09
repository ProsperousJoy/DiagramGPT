Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 10 elemen dan 4 hubungan.
Judul: TestSuite Architecture

Elemen:
E1. Class "SemanticTest"
E2. Class "SemanticTestSuite"
E3. Activity "SemanticTestSuite$behavior$1" (di dalam E2)
E4. Class "Target"
E5. Operation "Target" (di dalam E4)
E6. Operation "trace" (di dalam E4)
E7. Activity "Target$behavior$1" (di dalam E4)
E8. Class "Tester"
E9. Operation "Tester" (di dalam E8)
E10. Activity "Tester$behavior$1" (di dalam E8)

Hubungan:
R1. Association dengan aggregation=composite dari E1 ke E2 "A_tests_testSuite"
R2. Association dari E4 ke E8 "A_testable_tester"
R3. Association dari E4 ke E1 "test_target"
R4. Association dari E8 ke E1 "test_tester"
