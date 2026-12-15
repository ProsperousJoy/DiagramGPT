Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 39 elemen dan 41 hubungan.
Judul: Nobel Prize Process

Elemen:
E1. participant "Nobel Committee for Medicine"
E2. textAnnotation "Around 3000 invitations/confidential nomination forms are sent to selected Nominators" (di dalam E1)
E3. dataObjectReference "Report with Recommendations" (di dalam E1)
E4. sendTask "Send List of Selected Preliminary Candidates" (di dalam E1)
E5. receiveTask "Collect Candidates Work Assessment Reports" (di dalam E1)
E6. userTask "Screen & Select Preliminary Candidates" (di dalam E1)
E7. userTask "Hold Nobel Prize Award Ceremony" (di dalam E1)
E8. receiveTask "Collect Completed Forms" (di dalam E1)
E9. sendTask "Send Nomination Form" (di dalam E1)
E10. userTask "Determine Need for Expert Assistance" (di dalam E1)
E11. userTask "Select Final Candidates and their works" (di dalam E1)
E12. subProcess "Write Recommendations Report" (di dalam E1)
E13. sendTask "Submit Report with Recommendations" (di dalam E1)
E14. exclusiveGateway "Expert Assistance Required?" (di dalam E1)
E15. startEvent dengan timerEventDefinition "September Year n-1" (di dalam E1)
E16. endEvent (tanpa label) (di dalam E1)
E17. dataStoreReference "Completed Nomination Forms" (di dalam E1)
E18. dataStoreReference "Candidates Assessments" (di dalam E1)
E19. dataStoreReference "Preliminary Candidates" (di dalam E1)
E20. dataStoreReference "Nominators" (di dalam E1)
E21. participant "Nominator"
E22. participant "Expert"
E23. participant "Nobel Assembly"
E24. userTask "Identify Potential Nominee(s)" (di dalam E21)
E25. sendTask "Send Nominee Completed Form(s)" (di dalam E21)
E26. userTask "Assess Candidates Work" (di dalam E22)
E27. sendTask "Send Candidates Assessment Report" (di dalam E22)
E28. userTask "Discuss Nominations (Meeting 1)" (di dalam E23)
E29. userTask "Select Laureates (Meeting 2)" (di dalam E23)
E30. userTask "Announce Nobel Prize Laureates" (di dalam E23)
E31. endEvent "Nomination Form(s) Sent" (di dalam E21)
E32. endEvent "Assessments Completed" (di dalam E22)
E33. startEvent dengan messageEventDefinition (tanpa label) (di dalam E21)
E34. startEvent dengan messageEventDefinition (tanpa label) (di dalam E22)
E35. startEvent dengan messageEventDefinition (tanpa label) (di dalam E23)
E36. endEvent "Announcement Made" (di dalam E23)
E37. textAnnotation "Nominator may nominate one or more Nominees" (di dalam E21)
E38. textAnnotation "A selected Expert is asked to assess the work of the Preliminary Candidates in the list" (di dalam E22)
E39. participant "Nobel Prize Laureate"

Hubungan:
R1. dataInputAssociation dari E20 ke E9
R2. dataOutputAssociation dari E8 ke E17
R3. dataInputAssociation dari E17 ke E6
R4. dataOutputAssociation dari E6 ke E19
R5. dataInputAssociation dari E19 ke E4
R6. dataOutputAssociation dari E5 ke E18
R7. dataOutputAssociation dari E12 ke E3
R8. dataInputAssociation dari E3 ke E13
R9. dataInputAssociation dari E18 ke E11
R10. sequenceFlow dari E15 ke E9
R11. sequenceFlow dari E5 ke E11
R12. sequenceFlow dari E13 ke E7
R13. sequenceFlow dari E7 ke E16
R14. sequenceFlow dari E12 ke E13
R15. sequenceFlow dari E9 ke E8
R16. sequenceFlow dari E8 ke E6
R17. sequenceFlow dari E6 ke E10
R18. sequenceFlow dari E14 ke E4 "Yes"
R19. sequenceFlow dari E4 ke E5
R20. sequenceFlow dari E14 ke E12 "No"
R21. sequenceFlow dari E10 ke E14
R22. sequenceFlow dari E11 ke E12
R23. association dari E2 ke E9
R24. sequenceFlow dari E30 ke E36
R25. sequenceFlow dari E28 ke E29
R26. sequenceFlow dari E35 ke E28
R27. sequenceFlow dari E29 ke E30
R28. sequenceFlow dari E24 ke E25
R29. sequenceFlow dari E33 ke E24
R30. sequenceFlow dari E25 ke E31
R31. association dari E24 ke E37
R32. sequenceFlow dari E34 ke E26
R33. sequenceFlow dari E26 ke E27
R34. sequenceFlow dari E27 ke E32
R35. association dari E26 ke E38
R36. messageFlow dari E9 ke E33 "Nomination Invitation"
R37. messageFlow dari E25 ke E8 "Nomination Form"
R38. messageFlow dari E4 ke E34 "List of Candidates to be Assessed"
R39. messageFlow dari E27 ke E5 "Assessment"
R40. messageFlow dari E30 ke E39 "Announcement"
R41. messageFlow dari E13 ke E35 "Report with Recommendations"
