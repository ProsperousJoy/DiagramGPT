Draw the following BPMN diagram in BPMN 2.0 XML. It has 39 elements and 46 relationships.
Title: E_j02

Elements:
E1. userTask "Employee sends parent information to Social Security"
E2. userTask "The employee reject parental leave request"
E3. serviceTask "Social Security receives Info und updates the data"
E4. userTask "The employer receives info and checks it"
E5. serviceTask "Social Security checks the Parents Information"
E6. userTask "choose the employment type"
E7. userTask "select a parent type"
E8. manualTask "take protection period"
E9. userTask "send all the neccesarry Info to employer"
E10. userTask "The employer sends parents information to the Social Security"
E11. serviceTask "Social Security sends back Parents Information to employee"
E12. userTask "extend the parental leave"
E13. exclusiveGateway "initially looks after children?"
E14. exclusiveGateway "mother?"
E15. exclusiveGateway (no label)
E16. exclusiveGateway (no label)
E17. exclusiveGateway "approved?"
E18. exclusiveGateway "is other parent taking a parental leave?"
E19. exclusiveGateway (no label)
E20. parallelGateway (no label)
E21. startEvent "Start"
E22. parallelGateway (no label)
E23. exclusiveGateway (no label)
E24. endEvent "End"
E25. userTask "The employee approve parental leave request"
E26. userTask "notify to the employer"
E27. userTask "check the if the request informed in last 3 month"
E28. userTask "notify to the parent"
E29. exclusiveGateway "in time?"
E30. exclusiveGateway (no label)
E31. manualTask "go back to your work"
E32. manualTask "enjoy the parental leave"
E33. manualTask "decide about parental leave extension"
E34. userTask "reject the extension"
E35. exclusiveGateway (no label)
E36. exclusiveGateway "takes extension?"
E37. userTask "notify to the parent"
E38. exclusiveGateway "parental leave approved?"
E39. exclusiveGateway (no label)

Relationships:
R1. sequenceFlow from E21 to E6
R2. sequenceFlow from E6 to E13
R3. sequenceFlow from E7 to E14
R4. sequenceFlow from E14 to E8
R5. sequenceFlow from E8 to E15
R6. sequenceFlow from E2 to E19
R7. sequenceFlow from E25 to E19
R8. sequenceFlow from E18 to E2 "yes"
R9. sequenceFlow from E18 to E25 "no"
R10. sequenceFlow from E12 to E30
R11. sequenceFlow from E34 to E30
R12. sequenceFlow from E27 to E29
R13. sequenceFlow from E26 to E27
R14. sequenceFlow from E5 to E11
R15. sequenceFlow from E11 to E18
R16. sequenceFlow from E20 to E1
R17. sequenceFlow from E1 to E3
R18. sequenceFlow from E20 to E37
R19. sequenceFlow from E19 to E20
R20. sequenceFlow from E3 to E22
R21. sequenceFlow from E37 to E38
R22. sequenceFlow from E32 to E33
R23. sequenceFlow from E33 to E36
R24. sequenceFlow from E35 to E31
R25. sequenceFlow from E38 to E32 "yes"
R26. sequenceFlow from E39 to E22
R27. sequenceFlow from E22 to E23
R28. sequenceFlow from E30 to E28
R29. sequenceFlow from E28 to E35
R30. sequenceFlow from E38 to E39 "no"
R31. sequenceFlow from E23 to E24
R32. sequenceFlow from E29 to E34 "no"
R33. sequenceFlow from E29 to E12 "yes"
R34. sequenceFlow from E36 to E26 "yes"
R35. sequenceFlow from E36 to E35 "no"
R36. sequenceFlow from E31 to E39
R37. sequenceFlow from E14 to E15 "father?"
R38. sequenceFlow from E13 to E23 "yes"
R39. sequenceFlow from E13 to E7 "no"
R40. sequenceFlow from E9 to E4
R41. sequenceFlow from E4 to E17
R42. sequenceFlow from E15 to E16
R43. sequenceFlow from E16 to E9
R44. sequenceFlow from E17 to E16 "no"
R45. sequenceFlow from E17 to E10 "yes"
R46. sequenceFlow from E10 to E5
