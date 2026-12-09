Draw the following BPMN diagram in BPMN 2.0 XML. It has 39 elements and 41 relationships.
Title: Nobel Prize Process

Elements:
E1. participant "Nobel Committee for Medicine"
E2. textAnnotation "Around 3000 invitations/confidential nomination forms are sent to selected Nominators" (inside E1)
E3. dataObjectReference "Report with Recommendations" (inside E1)
E4. sendTask "Send List of Selected Preliminary Candidates" (inside E1)
E5. receiveTask "Collect Candidates Work Assessment Reports" (inside E1)
E6. userTask "Screen & Select Preliminary Candidates" (inside E1)
E7. userTask "Hold Nobel Prize Award Ceremony" (inside E1)
E8. receiveTask "Collect Completed Forms" (inside E1)
E9. sendTask "Send Nomination Form" (inside E1)
E10. userTask "Determine Need for Expert Assistance" (inside E1)
E11. userTask "Select Final Candidates and their works" (inside E1)
E12. subProcess "Write Recommendations Report" (inside E1)
E13. sendTask "Submit Report with Recommendations" (inside E1)
E14. exclusiveGateway "Expert Assistance Required?" (inside E1)
E15. startEvent with timerEventDefinition "September Year n-1" (inside E1)
E16. endEvent (no label) (inside E1)
E17. dataStoreReference "Completed Nomination Forms" (inside E1)
E18. dataStoreReference "Candidates Assessments" (inside E1)
E19. dataStoreReference "Preliminary Candidates" (inside E1)
E20. dataStoreReference "Nominators" (inside E1)
E21. participant "Nominator"
E22. participant "Expert"
E23. participant "Nobel Assembly"
E24. userTask "Identify Potential Nominee(s)" (inside E21)
E25. sendTask "Send Nominee Completed Form(s)" (inside E21)
E26. userTask "Assess Candidates Work" (inside E22)
E27. sendTask "Send Candidates Assessment Report" (inside E22)
E28. userTask "Discuss Nominations (Meeting 1)" (inside E23)
E29. userTask "Select Laureates (Meeting 2)" (inside E23)
E30. userTask "Announce Nobel Prize Laureates" (inside E23)
E31. endEvent "Nomination Form(s) Sent" (inside E21)
E32. endEvent "Assessments Completed" (inside E22)
E33. startEvent with messageEventDefinition (no label) (inside E21)
E34. startEvent with messageEventDefinition (no label) (inside E22)
E35. startEvent with messageEventDefinition (no label) (inside E23)
E36. endEvent "Announcement Made" (inside E23)
E37. textAnnotation "Nominator may nominate one or more Nominees" (inside E21)
E38. textAnnotation "A selected Expert is asked to assess the work of the Preliminary Candidates in the list" (inside E22)
E39. participant "Nobel Prize Laureate"

Relationships:
R1. dataInputAssociation from E20 to E9
R2. dataOutputAssociation from E8 to E17
R3. dataInputAssociation from E17 to E6
R4. dataOutputAssociation from E6 to E19
R5. dataInputAssociation from E19 to E4
R6. dataOutputAssociation from E5 to E18
R7. dataOutputAssociation from E12 to E3
R8. dataInputAssociation from E3 to E13
R9. dataInputAssociation from E18 to E11
R10. sequenceFlow from E15 to E9
R11. sequenceFlow from E5 to E11
R12. sequenceFlow from E13 to E7
R13. sequenceFlow from E7 to E16
R14. sequenceFlow from E12 to E13
R15. sequenceFlow from E9 to E8
R16. sequenceFlow from E8 to E6
R17. sequenceFlow from E6 to E10
R18. sequenceFlow from E14 to E4 "Yes"
R19. sequenceFlow from E4 to E5
R20. sequenceFlow from E14 to E12 "No"
R21. sequenceFlow from E10 to E14
R22. sequenceFlow from E11 to E12
R23. association from E2 to E9
R24. sequenceFlow from E30 to E36
R25. sequenceFlow from E28 to E29
R26. sequenceFlow from E35 to E28
R27. sequenceFlow from E29 to E30
R28. sequenceFlow from E24 to E25
R29. sequenceFlow from E33 to E24
R30. sequenceFlow from E25 to E31
R31. association from E24 to E37
R32. sequenceFlow from E34 to E26
R33. sequenceFlow from E26 to E27
R34. sequenceFlow from E27 to E32
R35. association from E26 to E38
R36. messageFlow from E9 to E33 "Nomination Invitation"
R37. messageFlow from E25 to E8 "Nomination Form"
R38. messageFlow from E4 to E34 "List of Candidates to be Assessed"
R39. messageFlow from E27 to E5 "Assessment"
R40. messageFlow from E30 to E39 "Announcement"
R41. messageFlow from E13 to E35 "Report with Recommendations"
