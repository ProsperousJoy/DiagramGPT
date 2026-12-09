Draw the following UML diagram in UML XMI. It has 10 elements and 4 relationships.
Title: TestSuite Architecture

Elements:
E1. Class "SemanticTest"
E2. Class "SemanticTestSuite"
E3. Activity "SemanticTestSuite$behavior$1" (inside E2)
E4. Class "Target"
E5. Operation "Target" (inside E4)
E6. Operation "trace" (inside E4)
E7. Activity "Target$behavior$1" (inside E4)
E8. Class "Tester"
E9. Operation "Tester" (inside E8)
E10. Activity "Tester$behavior$1" (inside E8)

Relationships:
R1. Association with aggregation=composite from E1 to E2 "A_tests_testSuite"
R2. Association from E4 to E8 "A_testable_tester"
R3. Association from E4 to E1 "test_target"
R4. Association from E8 to E1 "test_tester"
