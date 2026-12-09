Draw the following UML diagram in UML XMI. It has 9 elements and 3 relationships.
Title: Test Architecture

Elements:
E1. Class "Tester"
E2. Activity "Tester$behavior$1" (inside E1)
E3. Class "Target"
E4. Operation "trace" (inside E3)
E5. Activity "Target$behavior$1" (inside E3)
E6. Class "SemanticTest"
E7. Operation "getTestComponent" (inside E6)
E8. Operation "getTestTarget" (inside E6)
E9. Activity "AbstractSemanticTest$behavior$1" (inside E6)

Relationships:
R1. Association from E3 to E1 "A_testable_tester"
R2. Association from E1 to E6 "test_tester"
R3. Association from E3 to E6 "test_target"
