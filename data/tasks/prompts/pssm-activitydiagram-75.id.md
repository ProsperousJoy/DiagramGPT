Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 40 elemen dan 17 hubungan.
Judul: ActivityDiagram

Elemen:
E1. Activity "Standalone003_Tester$behavior$1"
E2. AcceptEventAction "accept(Start)" (di dalam E1)
E3. InitialNode "InitialNode1" (di dalam E1)
E4. ReadSelfAction "this" (di dalam E1)
E5. OutputPin "tester" (di dalam E4)
E6. ReadStructuralFeatureAction "read('testable')" (di dalam E1)
E7. InputPin "object" (di dalam E6)
E8. OutputPin "target" (di dalam E6)
E9. ForkNode "ForkNode1" (di dalam E1)
E10. CallOperationAction "call('or')" (di dalam E1)
E11. InputPin "left" (di dalam E10)
E12. InputPin "right" (di dalam E10)
E13. InputPin "target" (di dalam E10)
E14. OutputPin "result" (di dalam E10)
E15. OutputPin "return" (di dalam E10)
E16. ValueSpecificationAction "true" (di dalam E1)
E17. OutputPin "value" (di dalam E16)
E18. ValueSpecificationAction "true" (di dalam E1)
E19. OutputPin "value" (di dalam E18)
E20. CallBehaviorAction "call('format')" (di dalam E1)
E21. InputPin "input" (di dalam E20)
E22. InputPin "value" (di dalam E20)
E23. OutputPin (tanpa label) (di dalam E20)
E24. CallBehaviorAction "call('format')" (di dalam E1)
E25. InputPin "input" (di dalam E24)
E26. InputPin "value" (di dalam E24)
E27. OutputPin (tanpa label) (di dalam E24)
E28. CallBehaviorAction "call('concat')" (di dalam E1)
E29. InputPin "x" (di dalam E28)
E30. InputPin "y" (di dalam E28)
E31. OutputPin "result" (di dalam E28)
E32. CallOperationAction "call('trace')" (di dalam E1)
E33. InputPin "segment" (di dalam E32)
E34. InputPin "target" (di dalam E32)
E35. ValueSpecificationAction "false" (di dalam E1)
E36. OutputPin (tanpa label) (di dalam E35)
E37. ValueSpecificationAction "false" (di dalam E1)
E38. OutputPin (tanpa label) (di dalam E37)
E39. SendSignalAction "Send('Continue')" (di dalam E1)
E40. InputPin "target" (di dalam E39)

Hubungan:
R1. ControlFlow dari E3 ke E2
R2. ControlFlow dari E2 ke E4
R3. ObjectFlow dari E5 ke E7
R4. ObjectFlow dari E8 ke E9
R5. ObjectFlow dari E9 ke E13
R6. ObjectFlow dari E17 ke E12
R7. ObjectFlow dari E19 ke E11
R8. ObjectFlow dari E15 ke E22
R9. ObjectFlow dari E14 ke E26
R10. ObjectFlow dari E23 ke E29
R11. ObjectFlow dari E27 ke E30
R12. ObjectFlow dari E31 ke E33
R13. ObjectFlow dari E9 ke E34
R14. ObjectFlow dari E36 ke E21
R15. ObjectFlow dari E38 ke E25
R16. ControlFlow dari E32 ke E39
R17. ObjectFlow dari E9 ke E40
