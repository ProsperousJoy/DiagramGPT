Draw the following BPMN diagram in BPMN 2.0 XML. It has 53 elements and 54 relationships.
Title: C.4.0

Elements:
E1. participant "Money Bank"
E2. lane "HR Department" (inside E1)
E3. userTask "Review terms of contract" (inside E2)
E4. participant "Payroll"
E5. participant "Facilities"
E6. userTask "Validate provided information" (inside E4)
E7. userTask "Update payroll system" (inside E4)
E8. exclusiveGateway "All necessary data available?" (inside E4)
E9. startEvent with signalEventDefinition "New employee hired" (inside E4)
E10. manualTask "Prepare access card" (inside E5)
E11. userTask "Configure access details" (inside E5)
E12. endEvent with messageEventDefinition "Payroll ready" (inside E4)
E13. userTask "Get signature on contract and notify responsible department" (inside E2)
E14. userTask "Register for medical insurance" (inside E2)
E15. userTask "Introduce employee to company Mission, Vision and Values" (inside E2)
E16. userTask "Perform training for time reports sick leave and holidays" (inside E2)
E17. userTask "Send candidate Contract" (inside E2)
E18. userTask "Inform employee of company policies" (inside E2)
E19. endEvent with messageEventDefinition "Access card ready" (inside E5)
E20. startEvent with signalEventDefinition "New employee hired" (inside E5)
E21. participant "IT"
E22. parallelGateway "Non-exclusive Gateway" (inside E2)
E23. exclusiveGateway "Contract terms accepted ?" (inside E2)
E24. parallelGateway "Non-exclusive Gateway" (inside E2)
E25. startEvent "Candidate accepted offer" (inside E2)
E26. manualTask "Clarify missing points" (inside E4)
E27. dataStoreReference "Employee Details" (inside E4)
E28. userTask "Create domain account" (inside E21)
E29. manualTask "Prepare workstation" (inside E21)
E30. userTask "Assign required applications and permissions" (inside E21)
E31. serviceTask "Configure workstation" (inside E21)
E32. userTask "Prepare IT part of welcome package" (inside E21)
E33. dataStoreReference "Payroll system" (inside E4)
E34. dataStoreReference "Employee Details" (inside E5)
E35. endEvent with messageEventDefinition "Workstation and permissions ready" (inside E21)
E36. startEvent with signalEventDefinition "New employee hired" (inside E21)
E37. dataStoreReference "Employee Details" (inside E1)
E38. dataStoreReference "Employee Details" (inside E21)
E39. dataStoreReference "User Management" (inside E21)
E40. textAnnotation "With PowerShell" (inside E21)
E41. lane "Responsible Department" (inside E1)
E42. intermediateCatchEvent with messageEventDefinition "Input from IT ready" (inside E41)
E43. userTask "Request preparations for a new employee" (inside E41)
E44. intermediateThrowEvent with signalEventDefinition "New employee in department X" (inside E41)
E45. userTask "Perform training for position" (inside E41)
E46. userTask "Introduce new employee to the team" (inside E41)
E47. userTask "Compile welcome package" (inside E41)
E48. userTask "Give employee welcome package" (inside E41)
E49. parallelGateway "Non-exclusive Gateway" (inside E41)
E50. parallelGateway "Non-exclusive Gateway" (inside E41)
E51. endEvent "End Event" (inside E41)
E52. intermediateCatchEvent with messageEventDefinition "Input from Payroll ready" (inside E41)
E53. intermediateCatchEvent with messageEventDefinition "Input from Facilities ready" (inside E41)

Relationships:
R1. dataOutputAssociation from E13 to E37
R2. dataInputAssociation from E37 to E44
R3. sequenceFlow from E25 to E17
R4. sequenceFlow from E17 to E23
R5. sequenceFlow from E23 to E13 "Yes"
R6. sequenceFlow from E23 to E3 "No"
R7. sequenceFlow from E13 to E24
R8. sequenceFlow from E24 to E18
R9. sequenceFlow from E18 to E15
R10. sequenceFlow from E15 to E16
R11. sequenceFlow from E16 to E14
R12. sequenceFlow from E14 to E22
R13. sequenceFlow from E24 to E43
R14. sequenceFlow from E43 to E44
R15. sequenceFlow from E44 to E22
R16. sequenceFlow from E22 to E46
R17. sequenceFlow from E46 to E45
R18. sequenceFlow from E45 to E49
R19. sequenceFlow from E49 to E42
R20. sequenceFlow from E49 to E52
R21. sequenceFlow from E49 to E53
R22. sequenceFlow from E52 to E50
R23. sequenceFlow from E42 to E50
R24. sequenceFlow from E53 to E50
R25. sequenceFlow from E50 to E47
R26. sequenceFlow from E47 to E48
R27. sequenceFlow from E48 to E51
R28. sequenceFlow from E3 to E17
R29. dataOutputAssociation from E36 to E38
R30. dataInputAssociation from E38 to E28
R31. dataOutputAssociation from E28 to E39
R32. dataOutputAssociation from E30 to E39
R33. dataInputAssociation from E39 to E31
R34. sequenceFlow from E36 to E28
R35. sequenceFlow from E28 to E29
R36. sequenceFlow from E29 to E30
R37. sequenceFlow from E30 to E31
R38. sequenceFlow from E31 to E32
R39. sequenceFlow from E32 to E35
R40. association from E31 to E40
R41. dataOutputAssociation from E9 to E27
R42. dataInputAssociation from E27 to E6
R43. dataOutputAssociation from E7 to E33
R44. sequenceFlow from E9 to E6
R45. sequenceFlow from E6 to E8
R46. sequenceFlow from E8 to E26 "No"
R47. sequenceFlow from E8 to E7 "Yes"
R48. sequenceFlow from E26 to E7
R49. sequenceFlow from E7 to E12
R50. dataOutputAssociation from E20 to E34
R51. dataInputAssociation from E34 to E11
R52. sequenceFlow from E20 to E10
R53. sequenceFlow from E10 to E11
R54. sequenceFlow from E11 to E19
