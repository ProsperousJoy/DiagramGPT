Draw the following BPMN diagram in BPMN 2.0 XML. It has 55 elements and 46 relationships.
Title: Tavel Booking

Elements:
E1. subProcess "Booking"
E2. task "Book Flight" (inside E1)
E3. sendTask "Notify Customer to Start Again"
E4. boundaryEvent with compensateEventDefinition "Flight" (inside E2)
E5. task "Cancel Flight" (inside E1)
E6. intermediateCatchEvent with timerEventDefinition "24 hours"
E7. startEvent (no label) (inside E1)
E8. endEvent "Reservation Completed" (inside E1)
E9. subProcess (no label)
E10. task "Book Hotel" (inside E1)
E11. task "Search Flights based on Customer Request" (inside E9)
E12. task "Evaluate Flights within Customer Criteria" (inside E9)
E13. sendTask "Present Flights and Hotel Rooms Alternatives to Customer"
E14. boundaryEvent with compensateEventDefinition "Hotel" (inside E10)
E15. task "Cancel Hotel" (inside E1)
E16. task "Update Customer Record (Request Cancelled)"
E17. task "Package Flights and Hotel Rooms for Customer Review"
E18. task "Charge Credit Card"
E19. eventBasedGateway (no label)
E20. startEvent with messageEventDefinition "Receive Customer Flight and Hotel Room Reservation Request"
E21. intermediateCatchEvent with messageEventDefinition "Cancel Request"
E22. endEvent with messageEventDefinition "Request Cancelled"
E23. endEvent "Booking Successfully Completed"
E24. task "Search Hotel Rooms based on Customer Request" (inside E9)
E25. task "Evaluate Hotel Rooms within Customer Criteria" (inside E9)
E26. boundaryEvent with errorEventDefinition (no label) (inside E18)
E27. subProcess "Update Credit Card Information" (inside E1)
E28. boundaryEvent with timerEventDefinition "24 Hours" (inside E30)
E29. task "Update Credit Card Info" (inside E27)
E30. sendTask "Request Credit Card Information from Customer"
E31. endEvent (no label) (inside E27)
E32. startEvent with messageEventDefinition, isInterrupting=false (no label) (inside E27)
E33. exclusiveGateway (no label)
E34. intermediateCatchEvent with messageEventDefinition "Customer make Selection"
E35. sendTask "Notify Customer Invalid Credit Card"
E36. exclusiveGateway "Retry Limit Exceeded?"
E37. intermediateThrowEvent with compensateEventDefinition "Booking"
E38. endEvent "Booking Not Completed"
E39. subProcess "Handle Compensation" (inside E1)
E40. task "Update Customer Record" (inside E39)
E41. intermediateThrowEvent with compensateEventDefinition "Flight" (inside E39)
E42. intermediateThrowEvent with compensateEventDefinition "Hotel" (inside E39)
E43. endEvent (no label) (inside E39)
E44. startEvent with compensateEventDefinition "Booking" (inside E39)
E45. subProcess "Handle Booking Error" (inside E1)
E46. intermediateThrowEvent with compensateEventDefinition "Flight" (inside E45)
E47. parallelGateway (no label) (inside E45)
E48. parallelGateway (no label) (inside E45)
E49. endEvent with errorEventDefinition "Booking Error 2" (inside E45)
E50. startEvent with errorEventDefinition "Booking Error 1" (inside E45)
E51. sendTask "Notify Customer Failed Booking"
E52. exclusiveGateway "Retry Limit Exceeded?"
E53. boundaryEvent with errorEventDefinition "Booking Error 2" (inside E1)
E54. endEvent (no label)
E55. intermediateThrowEvent with compensateEventDefinition "Hotel" (inside E45)

Relationships:
R1. sequenceFlow from E11 to E12
R2. sequenceFlow from E24 to E25
R3. sequenceFlow from E32 to E29
R4. sequenceFlow from E29 to E31
R5. sequenceFlow from E44 to E41
R6. sequenceFlow from E41 to E42
R7. sequenceFlow from E42 to E40
R8. sequenceFlow from E40 to E43
R9. sequenceFlow from E50 to E47
R10. sequenceFlow from E47 to E46
R11. sequenceFlow from E47 to E55
R12. sequenceFlow from E46 to E48
R13. sequenceFlow from E55 to E48
R14. sequenceFlow from E48 to E49
R15. sequenceFlow from E7 to E2
R16. sequenceFlow from E7 to E10
R17. sequenceFlow from E2 to E8
R18. sequenceFlow from E10 to E8
R19. association from E4 to E5
R20. association from E14 to E15
R21. sequenceFlow from E20 to E9
R22. sequenceFlow from E9 to E17
R23. sequenceFlow from E17 to E13
R24. sequenceFlow from E13 to E19
R25. sequenceFlow from E3 to E16
R26. sequenceFlow from E21 to E16
R27. sequenceFlow from E19 to E21
R28. sequenceFlow from E16 to E22
R29. sequenceFlow from E19 to E6
R30. sequenceFlow from E6 to E3
R31. sequenceFlow from E19 to E34
R32. sequenceFlow from E34 to E30
R33. sequenceFlow from E28 to E3
R34. sequenceFlow from E30 to E33
R35. sequenceFlow from E33 to E1
R36. sequenceFlow from E1 to E18
R37. sequenceFlow from E18 to E23
R38. sequenceFlow from E26 to E37
R39. sequenceFlow from E37 to E36
R40. sequenceFlow from E36 to E30 "No"
R41. sequenceFlow from E53 to E52
R42. sequenceFlow from E52 to E33 "No"
R43. sequenceFlow from E36 to E35 "Yes"
R44. sequenceFlow from E35 to E38
R45. sequenceFlow from E52 to E51 "Yes"
R46. sequenceFlow from E51 to E54
