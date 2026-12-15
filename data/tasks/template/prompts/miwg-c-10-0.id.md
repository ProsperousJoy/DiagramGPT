Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 37 elemen dan 39 hubungan.
Judul: C.10.0

Elemen:
E1. participant "Client"
E2. dataOutput "Hotel reservation"
E3. dataInput "Client request"
E4. dataObjectReference "Preferred hotel and travel means"
E5. dataOutput "Tickets"
E6. userTask "Book trip"
E7. userTask "Request employee preferences"
E8. endEvent (tanpa label)
E9. startEvent (tanpa label)
E10. participant "Travel Planning"
E11. lane "Project Office" (di dalam E10)
E12. intermediateThrowEvent dengan messageEventDefinition "Answer client directly" (di dalam E11)
E13. endEvent "Client answered" (di dalam E11)
E14. dataObjectReference "Identified employee" (di dalam E10)
E15. dataObjectReference "On-site meeting" (di dalam E10)
E16. userTask "Check client request" (di dalam E11)
E17. userTask "Check employee's availability" (di dalam E11)
E18. startEvent dengan messageEventDefinition "E-mail received" (di dalam E11)
E19. exclusiveGateway "On-site Meeting?" (di dalam E11)
E20. exclusiveGateway "Employee available?" (di dalam E11)
E21. intermediateThrowEvent dengan messageEventDefinition "Notify client personel not available" (di dalam E11)
E22. endEvent "No personnel available" (di dalam E11)
E23. dataInput "Client request" (di dalam E10)
E24. dataStoreReference "Calendar" (di dalam E10)
E25. lane "Employee" (di dalam E10)
E26. userTask "Prepare confirmation email" (di dalam E25)
E27. sendTask "Send confirmation email" (di dalam E25)
E28. serviceTask "Update employee's calendar" (di dalam E25)
E29. callActivity "Plan trip" (di dalam E25)
E30. userTask "Record meeting details" (di dalam E25)
E31. intermediateCatchEvent dengan messageEventDefinition "Recieve meeting details" (di dalam E25)
E32. endEvent "Trip planned" (di dalam E25)
E33. dataObjectReference "Hotel reservation" (di dalam E10)
E34. dataOutput "Hotel reservation" (di dalam E10)
E35. dataStoreReference "HR system" (di dalam E10)
E36. dataObjectReference "Tickets" (di dalam E10)
E37. dataOutput "Tickets" (di dalam E10)

Hubungan:
R1. messageFlow dari E1 ke E18
R2. messageFlow dari E1 ke E31
R3. messageFlow dari E27 ke E1
R4. messageFlow dari E12 ke E1
R5. messageFlow dari E21 ke E1
R6. dataInputAssociation dari E35 ke E30
R7. dataInputAssociation dari E36 ke E26
R8. dataInputAssociation dari E33 ke E26
R9. dataInputAssociation dari E23 ke E29
R10. dataOutputAssociation dari E29 ke E34
R11. dataOutputAssociation dari E29 ke E37
R12. dataOutputAssociation dari E28 ke E24
R13. dataInputAssociation dari E23 ke E16
R14. dataOutputAssociation dari E16 ke E15
R15. dataInputAssociation dari E24 ke E17
R16. dataOutputAssociation dari E17 ke E14
R17. sequenceFlow dari E12 ke E13
R18. sequenceFlow dari E28 ke E26
R19. sequenceFlow dari E17 ke E20
R20. sequenceFlow dari E19 ke E17 "Yes"
R21. sequenceFlow dari E29 ke E28
R22. sequenceFlow dari E20 ke E21 "No"
R23. sequenceFlow dari E18 ke E16
R24. sequenceFlow dari E21 ke E22
R25. sequenceFlow dari E31 ke E30
R26. sequenceFlow dari E30 ke E32
R27. sequenceFlow dari E20 ke E29 "Yes"
R28. sequenceFlow dari E19 ke E12 "No"
R29. sequenceFlow dari E26 ke E27
R30. sequenceFlow dari E27 ke E31
R31. sequenceFlow dari E16 ke E19
R32. dataInputAssociation dari E3 ke E7
R33. dataOutputAssociation dari E7 ke E4
R34. dataInputAssociation dari E4 ke E6
R35. dataOutputAssociation dari E6 ke E2
R36. dataOutputAssociation dari E6 ke E5
R37. sequenceFlow dari E9 ke E7
R38. sequenceFlow dari E7 ke E6
R39. sequenceFlow dari E6 ke E8
