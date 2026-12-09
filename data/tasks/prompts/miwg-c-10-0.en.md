Draw the following BPMN diagram in BPMN 2.0 XML. It has 37 elements and 39 relationships.
Title: C.10.0

Elements:
E1. participant "Client"
E2. dataOutput "Hotel reservation"
E3. dataInput "Client request"
E4. dataObjectReference "Preferred hotel and travel means"
E5. dataOutput "Tickets"
E6. userTask "Book trip"
E7. userTask "Request employee preferences"
E8. endEvent (no label)
E9. startEvent (no label)
E10. participant "Travel Planning"
E11. lane "Project Office" (inside E10)
E12. intermediateThrowEvent with messageEventDefinition "Answer client directly" (inside E11)
E13. endEvent "Client answered" (inside E11)
E14. dataObjectReference "Identified employee" (inside E10)
E15. dataObjectReference "On-site meeting" (inside E10)
E16. userTask "Check client request" (inside E11)
E17. userTask "Check employee's availability" (inside E11)
E18. startEvent with messageEventDefinition "E-mail received" (inside E11)
E19. exclusiveGateway "On-site Meeting?" (inside E11)
E20. exclusiveGateway "Employee available?" (inside E11)
E21. intermediateThrowEvent with messageEventDefinition "Notify client personel not available" (inside E11)
E22. endEvent "No personnel available" (inside E11)
E23. dataInput "Client request" (inside E10)
E24. dataStoreReference "Calendar" (inside E10)
E25. lane "Employee" (inside E10)
E26. userTask "Prepare confirmation email" (inside E25)
E27. sendTask "Send confirmation email" (inside E25)
E28. serviceTask "Update employee's calendar" (inside E25)
E29. callActivity "Plan trip" (inside E25)
E30. userTask "Record meeting details" (inside E25)
E31. intermediateCatchEvent with messageEventDefinition "Recieve meeting details" (inside E25)
E32. endEvent "Trip planned" (inside E25)
E33. dataObjectReference "Hotel reservation" (inside E10)
E34. dataOutput "Hotel reservation" (inside E10)
E35. dataStoreReference "HR system" (inside E10)
E36. dataObjectReference "Tickets" (inside E10)
E37. dataOutput "Tickets" (inside E10)

Relationships:
R1. messageFlow from E1 to E18
R2. messageFlow from E1 to E31
R3. messageFlow from E27 to E1
R4. messageFlow from E12 to E1
R5. messageFlow from E21 to E1
R6. dataInputAssociation from E35 to E30
R7. dataInputAssociation from E36 to E26
R8. dataInputAssociation from E33 to E26
R9. dataInputAssociation from E23 to E29
R10. dataOutputAssociation from E29 to E34
R11. dataOutputAssociation from E29 to E37
R12. dataOutputAssociation from E28 to E24
R13. dataInputAssociation from E23 to E16
R14. dataOutputAssociation from E16 to E15
R15. dataInputAssociation from E24 to E17
R16. dataOutputAssociation from E17 to E14
R17. sequenceFlow from E12 to E13
R18. sequenceFlow from E28 to E26
R19. sequenceFlow from E17 to E20
R20. sequenceFlow from E19 to E17 "Yes"
R21. sequenceFlow from E29 to E28
R22. sequenceFlow from E20 to E21 "No"
R23. sequenceFlow from E18 to E16
R24. sequenceFlow from E21 to E22
R25. sequenceFlow from E31 to E30
R26. sequenceFlow from E30 to E32
R27. sequenceFlow from E20 to E29 "Yes"
R28. sequenceFlow from E19 to E12 "No"
R29. sequenceFlow from E26 to E27
R30. sequenceFlow from E27 to E31
R31. sequenceFlow from E16 to E19
R32. dataInputAssociation from E3 to E7
R33. dataOutputAssociation from E7 to E4
R34. dataInputAssociation from E4 to E6
R35. dataOutputAssociation from E6 to E2
R36. dataOutputAssociation from E6 to E5
R37. sequenceFlow from E9 to E7
R38. sequenceFlow from E7 to E6
R39. sequenceFlow from E6 to E8
