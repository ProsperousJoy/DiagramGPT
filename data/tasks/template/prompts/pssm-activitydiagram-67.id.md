Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 57 elemen dan 27 hubungan.
Judul: ActivityDiagram

Elemen:
E1. Activity "entry"
E2. CallBehaviorAction "call('format')" (di dalam E1)
E3. InputPin "input" (di dalam E2)
E4. InputPin "value" (di dalam E2)
E5. OutputPin (tanpa label) (di dalam E2)
E6. ValueSpecificationAction "true" (di dalam E1)
E7. OutputPin "value" (di dalam E6)
E8. ForkNode "ForkNode1" (di dalam E1)
E9. CallBehaviorAction "call('format')" (di dalam E1)
E10. InputPin "input" (di dalam E9)
E11. InputPin "value" (di dalam E9)
E12. OutputPin (tanpa label) (di dalam E9)
E13. CallBehaviorAction "call('or')" (di dalam E1)
E14. InputPin "x" (di dalam E13)
E15. InputPin "y" (di dalam E13)
E16. OutputPin "result" (di dalam E13)
E17. ForkNode "ForkNode2" (di dalam E1)
E18. ForkNode "ForkNode3" (di dalam E1)
E19. ForkNode "ForkNode4" (di dalam E1)
E20. ReadSelfAction "this" (di dalam E1)
E21. OutputPin (tanpa label) (di dalam E20)
E22. CallOperationAction "call('trace')" (di dalam E1)
E23. InputPin "segment" (di dalam E22)
E24. InputPin "target" (di dalam E22)
E25. CallBehaviorAction "call('concat')" (di dalam E1)
E26. InputPin "x" (di dalam E25)
E27. InputPin "y" (di dalam E25)
E28. OutputPin "result" (di dalam E25)
E29. CallBehaviorAction "call('concat')" (di dalam E1)
E30. InputPin "x" (di dalam E29)
E31. InputPin "y" (di dalam E29)
E32. OutputPin "result" (di dalam E29)
E33. CallBehaviorAction "call('format')" (di dalam E1)
E34. InputPin "input" (di dalam E33)
E35. InputPin "value" (di dalam E33)
E36. OutputPin (tanpa label) (di dalam E33)
E37. CallBehaviorAction "call('format')" (di dalam E1)
E38. InputPin "input" (di dalam E37)
E39. InputPin "value" (di dalam E37)
E40. OutputPin (tanpa label) (di dalam E37)
E41. CallBehaviorAction "call('concat')" (di dalam E1)
E42. InputPin "x" (di dalam E41)
E43. InputPin "y" (di dalam E41)
E44. OutputPin "result" (di dalam E41)
E45. ValueSpecificationAction "S1.1(entry)" (di dalam E1)
E46. OutputPin "value" (di dalam E45)
E47. CallBehaviorAction "call('concat')" (di dalam E1)
E48. InputPin "x" (di dalam E47)
E49. InputPin "y" (di dalam E47)
E50. OutputPin "result" (di dalam E47)
E51. ValueSpecificationAction "false" (di dalam E1)
E52. OutputPin "value" (di dalam E51)
E53. ForkNode "ForkNode5" (di dalam E1)
E54. ActivityParameterNode "left" (di dalam E1)
E55. ActivityParameterNode "right" (di dalam E1)
E56. ActivityParameterNode "result" (di dalam E1)
E57. ActivityParameterNode "return" (di dalam E1)

Hubungan:
R1. ObjectFlow dari E54 ke E18
R2. ObjectFlow dari E7 ke E8
R3. ObjectFlow dari E8 ke E3
R4. ObjectFlow dari E8 ke E10
R5. ObjectFlow dari E55 ke E17
R6. ObjectFlow dari E17 ke E11
R7. ObjectFlow dari E17 ke E15
R8. ObjectFlow dari E18 ke E4
R9. ObjectFlow dari E18 ke E14
R10. ObjectFlow dari E19 ke E57
R11. ObjectFlow dari E19 ke E56
R12. ObjectFlow dari E16 ke E19
R13. ObjectFlow dari E21 ke E24
R14. ObjectFlow dari E5 ke E26
R15. ObjectFlow dari E12 ke E27
R16. ObjectFlow dari E28 ke E30
R17. ObjectFlow dari E53 ke E34
R18. ObjectFlow dari E53 ke E38
R19. ObjectFlow dari E40 ke E43
R20. ObjectFlow dari E36 ke E42
R21. ObjectFlow dari E44 ke E31
R22. ObjectFlow dari E32 ke E49
R23. ObjectFlow dari E46 ke E48
R24. ObjectFlow dari E50 ke E23
R25. ObjectFlow dari E52 ke E53
R26. ObjectFlow dari E19 ke E39
R27. ObjectFlow dari E19 ke E35
