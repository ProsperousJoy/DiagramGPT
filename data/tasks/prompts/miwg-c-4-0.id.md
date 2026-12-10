Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 53 elemen dan 54 hubungan.
Judul: C.4.0

Elemen:
E1. participant "Money Bank"
E2. lane "HR Department" (di dalam E1)
E3. userTask "Review terms of contract" (di dalam E2)
E4. participant "Payroll"
E5. participant "Facilities"
E6. userTask "Validate provided information" (di dalam E4)
E7. userTask "Update payroll system" (di dalam E4)
E8. exclusiveGateway "All necessary data available?" (di dalam E4)
E9. startEvent dengan signalEventDefinition "New employee hired" (di dalam E4)
E10. manualTask "Prepare access card" (di dalam E5)
E11. userTask "Configure access details" (di dalam E5)
E12. endEvent dengan messageEventDefinition "Payroll ready" (di dalam E4)
E13. userTask "Get signature on contract and notify responsible department" (di dalam E2)
E14. userTask "Register for medical insurance" (di dalam E2)
E15. userTask "Introduce employee to company Mission, Vision and Values" (di dalam E2)
E16. userTask "Perform training for time reports sick leave and holidays" (di dalam E2)
E17. userTask "Send candidate Contract" (di dalam E2)
E18. userTask "Inform employee of company policies" (di dalam E2)
E19. endEvent dengan messageEventDefinition "Access card ready" (di dalam E5)
E20. startEvent dengan signalEventDefinition "New employee hired" (di dalam E5)
E21. participant "IT"
E22. parallelGateway "Non-exclusive Gateway" (di dalam E2)
E23. exclusiveGateway "Contract terms accepted ?" (di dalam E2)
E24. parallelGateway "Non-exclusive Gateway" (di dalam E2)
E25. startEvent "Candidate accepted offer" (di dalam E2)
E26. manualTask "Clarify missing points" (di dalam E4)
E27. dataStoreReference "Employee Details" (di dalam E4)
E28. userTask "Create domain account" (di dalam E21)
E29. manualTask "Prepare workstation" (di dalam E21)
E30. userTask "Assign required applications and permissions" (di dalam E21)
E31. serviceTask "Configure workstation" (di dalam E21)
E32. userTask "Prepare IT part of welcome package" (di dalam E21)
E33. dataStoreReference "Payroll system" (di dalam E4)
E34. dataStoreReference "Employee Details" (di dalam E5)
E35. endEvent dengan messageEventDefinition "Workstation and permissions ready" (di dalam E21)
E36. startEvent dengan signalEventDefinition "New employee hired" (di dalam E21)
E37. dataStoreReference "Employee Details" (di dalam E1)
E38. dataStoreReference "Employee Details" (di dalam E21)
E39. dataStoreReference "User Management" (di dalam E21)
E40. textAnnotation "With PowerShell" (di dalam E21)
E41. lane "Responsible Department" (di dalam E1)
E42. intermediateCatchEvent dengan messageEventDefinition "Input from IT ready" (di dalam E41)
E43. userTask "Request preparations for a new employee" (di dalam E41)
E44. intermediateThrowEvent dengan signalEventDefinition "New employee in department X" (di dalam E41)
E45. userTask "Perform training for position" (di dalam E41)
E46. userTask "Introduce new employee to the team" (di dalam E41)
E47. userTask "Compile welcome package" (di dalam E41)
E48. userTask "Give employee welcome package" (di dalam E41)
E49. parallelGateway "Non-exclusive Gateway" (di dalam E41)
E50. parallelGateway "Non-exclusive Gateway" (di dalam E41)
E51. endEvent "End Event" (di dalam E41)
E52. intermediateCatchEvent dengan messageEventDefinition "Input from Payroll ready" (di dalam E41)
E53. intermediateCatchEvent dengan messageEventDefinition "Input from Facilities ready" (di dalam E41)

Hubungan:
R1. dataOutputAssociation dari E13 ke E37
R2. dataInputAssociation dari E37 ke E44
R3. sequenceFlow dari E25 ke E17
R4. sequenceFlow dari E17 ke E23
R5. sequenceFlow dari E23 ke E13 "Yes"
R6. sequenceFlow dari E23 ke E3 "No"
R7. sequenceFlow dari E13 ke E24
R8. sequenceFlow dari E24 ke E18
R9. sequenceFlow dari E18 ke E15
R10. sequenceFlow dari E15 ke E16
R11. sequenceFlow dari E16 ke E14
R12. sequenceFlow dari E14 ke E22
R13. sequenceFlow dari E24 ke E43
R14. sequenceFlow dari E43 ke E44
R15. sequenceFlow dari E44 ke E22
R16. sequenceFlow dari E22 ke E46
R17. sequenceFlow dari E46 ke E45
R18. sequenceFlow dari E45 ke E49
R19. sequenceFlow dari E49 ke E42
R20. sequenceFlow dari E49 ke E52
R21. sequenceFlow dari E49 ke E53
R22. sequenceFlow dari E52 ke E50
R23. sequenceFlow dari E42 ke E50
R24. sequenceFlow dari E53 ke E50
R25. sequenceFlow dari E50 ke E47
R26. sequenceFlow dari E47 ke E48
R27. sequenceFlow dari E48 ke E51
R28. sequenceFlow dari E3 ke E17
R29. dataOutputAssociation dari E36 ke E38
R30. dataInputAssociation dari E38 ke E28
R31. dataOutputAssociation dari E28 ke E39
R32. dataOutputAssociation dari E30 ke E39
R33. dataInputAssociation dari E39 ke E31
R34. sequenceFlow dari E36 ke E28
R35. sequenceFlow dari E28 ke E29
R36. sequenceFlow dari E29 ke E30
R37. sequenceFlow dari E30 ke E31
R38. sequenceFlow dari E31 ke E32
R39. sequenceFlow dari E32 ke E35
R40. association dari E31 ke E40
R41. dataOutputAssociation dari E9 ke E27
R42. dataInputAssociation dari E27 ke E6
R43. dataOutputAssociation dari E7 ke E33
R44. sequenceFlow dari E9 ke E6
R45. sequenceFlow dari E6 ke E8
R46. sequenceFlow dari E8 ke E26 "No"
R47. sequenceFlow dari E8 ke E7 "Yes"
R48. sequenceFlow dari E26 ke E7
R49. sequenceFlow dari E7 ke E12
R50. dataOutputAssociation dari E20 ke E34
R51. dataInputAssociation dari E34 ke E11
R52. sequenceFlow dari E20 ke E10
R53. sequenceFlow dari E10 ke E11
R54. sequenceFlow dari E11 ke E19
