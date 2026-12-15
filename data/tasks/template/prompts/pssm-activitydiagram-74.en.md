Draw the following UML diagram in UML XMI. It has 57 elements and 27 relationships.
Title: ActivityDiagram

Elements:
E1. Activity "entry"
E2. CallBehaviorAction "call('format')" (inside E1)
E3. InputPin "input" (inside E2)
E4. InputPin "value" (inside E2)
E5. OutputPin (no label) (inside E2)
E6. ValueSpecificationAction "true" (inside E1)
E7. OutputPin "value" (inside E6)
E8. ForkNode "ForkNode1" (inside E1)
E9. CallBehaviorAction "call('format')" (inside E1)
E10. InputPin "input" (inside E9)
E11. InputPin "value" (inside E9)
E12. OutputPin (no label) (inside E9)
E13. CallBehaviorAction "call('or')" (inside E1)
E14. InputPin "x" (inside E13)
E15. InputPin "y" (inside E13)
E16. OutputPin "result" (inside E13)
E17. ForkNode "ForkNode2" (inside E1)
E18. ForkNode "ForkNode3" (inside E1)
E19. ForkNode "ForkNode4" (inside E1)
E20. ReadSelfAction "this" (inside E1)
E21. OutputPin (no label) (inside E20)
E22. CallOperationAction "call('trace')" (inside E1)
E23. InputPin "segment" (inside E22)
E24. InputPin "target" (inside E22)
E25. CallBehaviorAction "call('concat')" (inside E1)
E26. InputPin "x" (inside E25)
E27. InputPin "y" (inside E25)
E28. OutputPin "result" (inside E25)
E29. CallBehaviorAction "call('concat')" (inside E1)
E30. InputPin "x" (inside E29)
E31. InputPin "y" (inside E29)
E32. OutputPin "result" (inside E29)
E33. CallBehaviorAction "call('format')" (inside E1)
E34. InputPin "input" (inside E33)
E35. InputPin "value" (inside E33)
E36. OutputPin (no label) (inside E33)
E37. CallBehaviorAction "call('format')" (inside E1)
E38. InputPin "input" (inside E37)
E39. InputPin "value" (inside E37)
E40. OutputPin (no label) (inside E37)
E41. CallBehaviorAction "call('concat')" (inside E1)
E42. InputPin "x" (inside E41)
E43. InputPin "y" (inside E41)
E44. OutputPin "result" (inside E41)
E45. ValueSpecificationAction "S1.1(entry)" (inside E1)
E46. OutputPin "value" (inside E45)
E47. CallBehaviorAction "call('concat')" (inside E1)
E48. InputPin "x" (inside E47)
E49. InputPin "y" (inside E47)
E50. OutputPin "result" (inside E47)
E51. ValueSpecificationAction "false" (inside E1)
E52. OutputPin "value" (inside E51)
E53. ForkNode "ForkNode5" (inside E1)
E54. ActivityParameterNode "left" (inside E1)
E55. ActivityParameterNode "right" (inside E1)
E56. ActivityParameterNode "result" (inside E1)
E57. ActivityParameterNode "return" (inside E1)

Relationships:
R1. ObjectFlow from E54 to E18
R2. ObjectFlow from E7 to E8
R3. ObjectFlow from E8 to E3
R4. ObjectFlow from E8 to E10
R5. ObjectFlow from E55 to E17
R6. ObjectFlow from E17 to E11
R7. ObjectFlow from E17 to E15
R8. ObjectFlow from E18 to E4
R9. ObjectFlow from E18 to E14
R10. ObjectFlow from E19 to E57
R11. ObjectFlow from E19 to E56
R12. ObjectFlow from E16 to E19
R13. ObjectFlow from E21 to E24
R14. ObjectFlow from E5 to E26
R15. ObjectFlow from E12 to E27
R16. ObjectFlow from E28 to E30
R17. ObjectFlow from E53 to E34
R18. ObjectFlow from E53 to E38
R19. ObjectFlow from E40 to E43
R20. ObjectFlow from E36 to E42
R21. ObjectFlow from E44 to E31
R22. ObjectFlow from E32 to E49
R23. ObjectFlow from E46 to E48
R24. ObjectFlow from E50 to E23
R25. ObjectFlow from E52 to E53
R26. ObjectFlow from E19 to E39
R27. ObjectFlow from E19 to E35
