Draw the following UML diagram in UML XMI. It has 40 elements and 17 relationships.
Title: ActivityDiagram

Elements:
E1. Activity "Standalone003_Tester$behavior$1"
E2. AcceptEventAction "accept(Start)" (inside E1)
E3. InitialNode "InitialNode1" (inside E1)
E4. ReadSelfAction "this" (inside E1)
E5. OutputPin "tester" (inside E4)
E6. ReadStructuralFeatureAction "read('testable')" (inside E1)
E7. InputPin "object" (inside E6)
E8. OutputPin "target" (inside E6)
E9. ForkNode "ForkNode1" (inside E1)
E10. CallOperationAction "call('or')" (inside E1)
E11. InputPin "left" (inside E10)
E12. InputPin "right" (inside E10)
E13. InputPin "target" (inside E10)
E14. OutputPin "result" (inside E10)
E15. OutputPin "return" (inside E10)
E16. ValueSpecificationAction "true" (inside E1)
E17. OutputPin "value" (inside E16)
E18. ValueSpecificationAction "true" (inside E1)
E19. OutputPin "value" (inside E18)
E20. CallBehaviorAction "call('format')" (inside E1)
E21. InputPin "input" (inside E20)
E22. InputPin "value" (inside E20)
E23. OutputPin (no label) (inside E20)
E24. CallBehaviorAction "call('format')" (inside E1)
E25. InputPin "input" (inside E24)
E26. InputPin "value" (inside E24)
E27. OutputPin (no label) (inside E24)
E28. CallBehaviorAction "call('concat')" (inside E1)
E29. InputPin "x" (inside E28)
E30. InputPin "y" (inside E28)
E31. OutputPin "result" (inside E28)
E32. CallOperationAction "call('trace')" (inside E1)
E33. InputPin "segment" (inside E32)
E34. InputPin "target" (inside E32)
E35. ValueSpecificationAction "false" (inside E1)
E36. OutputPin (no label) (inside E35)
E37. ValueSpecificationAction "false" (inside E1)
E38. OutputPin (no label) (inside E37)
E39. SendSignalAction "Send('Continue')" (inside E1)
E40. InputPin "target" (inside E39)

Relationships:
R1. ControlFlow from E3 to E2
R2. ControlFlow from E2 to E4
R3. ObjectFlow from E5 to E7
R4. ObjectFlow from E8 to E9
R5. ObjectFlow from E9 to E13
R6. ObjectFlow from E17 to E12
R7. ObjectFlow from E19 to E11
R8. ObjectFlow from E15 to E22
R9. ObjectFlow from E14 to E26
R10. ObjectFlow from E23 to E29
R11. ObjectFlow from E27 to E30
R12. ObjectFlow from E31 to E33
R13. ObjectFlow from E9 to E34
R14. ObjectFlow from E36 to E21
R15. ObjectFlow from E38 to E25
R16. ControlFlow from E32 to E39
R17. ObjectFlow from E9 to E40
