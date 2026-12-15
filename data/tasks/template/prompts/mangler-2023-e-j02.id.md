Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 39 elemen dan 46 hubungan.
Judul: E_j02

Elemen:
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
E15. exclusiveGateway (tanpa label)
E16. exclusiveGateway (tanpa label)
E17. exclusiveGateway "approved?"
E18. exclusiveGateway "is other parent taking a parental leave?"
E19. exclusiveGateway (tanpa label)
E20. parallelGateway (tanpa label)
E21. startEvent "Start"
E22. parallelGateway (tanpa label)
E23. exclusiveGateway (tanpa label)
E24. endEvent "End"
E25. userTask "The employee approve parental leave request"
E26. userTask "notify to the employer"
E27. userTask "check the if the request informed in last 3 month"
E28. userTask "notify to the parent"
E29. exclusiveGateway "in time?"
E30. exclusiveGateway (tanpa label)
E31. manualTask "go back to your work"
E32. manualTask "enjoy the parental leave"
E33. manualTask "decide about parental leave extension"
E34. userTask "reject the extension"
E35. exclusiveGateway (tanpa label)
E36. exclusiveGateway "takes extension?"
E37. userTask "notify to the parent"
E38. exclusiveGateway "parental leave approved?"
E39. exclusiveGateway (tanpa label)

Hubungan:
R1. sequenceFlow dari E21 ke E6
R2. sequenceFlow dari E6 ke E13
R3. sequenceFlow dari E7 ke E14
R4. sequenceFlow dari E14 ke E8
R5. sequenceFlow dari E8 ke E15
R6. sequenceFlow dari E2 ke E19
R7. sequenceFlow dari E25 ke E19
R8. sequenceFlow dari E18 ke E2 "yes"
R9. sequenceFlow dari E18 ke E25 "no"
R10. sequenceFlow dari E12 ke E30
R11. sequenceFlow dari E34 ke E30
R12. sequenceFlow dari E27 ke E29
R13. sequenceFlow dari E26 ke E27
R14. sequenceFlow dari E5 ke E11
R15. sequenceFlow dari E11 ke E18
R16. sequenceFlow dari E20 ke E1
R17. sequenceFlow dari E1 ke E3
R18. sequenceFlow dari E20 ke E37
R19. sequenceFlow dari E19 ke E20
R20. sequenceFlow dari E3 ke E22
R21. sequenceFlow dari E37 ke E38
R22. sequenceFlow dari E32 ke E33
R23. sequenceFlow dari E33 ke E36
R24. sequenceFlow dari E35 ke E31
R25. sequenceFlow dari E38 ke E32 "yes"
R26. sequenceFlow dari E39 ke E22
R27. sequenceFlow dari E22 ke E23
R28. sequenceFlow dari E30 ke E28
R29. sequenceFlow dari E28 ke E35
R30. sequenceFlow dari E38 ke E39 "no"
R31. sequenceFlow dari E23 ke E24
R32. sequenceFlow dari E29 ke E34 "no"
R33. sequenceFlow dari E29 ke E12 "yes"
R34. sequenceFlow dari E36 ke E26 "yes"
R35. sequenceFlow dari E36 ke E35 "no"
R36. sequenceFlow dari E31 ke E39
R37. sequenceFlow dari E14 ke E15 "father?"
R38. sequenceFlow dari E13 ke E23 "yes"
R39. sequenceFlow dari E13 ke E7 "no"
R40. sequenceFlow dari E9 ke E4
R41. sequenceFlow dari E4 ke E17
R42. sequenceFlow dari E15 ke E16
R43. sequenceFlow dari E16 ke E9
R44. sequenceFlow dari E17 ke E16 "no"
R45. sequenceFlow dari E17 ke E10 "yes"
R46. sequenceFlow dari E10 ke E5
