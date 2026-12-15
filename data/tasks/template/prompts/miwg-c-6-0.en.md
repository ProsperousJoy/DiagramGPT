Draw the following BPMN diagram in BPMN 2.0 XML. It has 42 elements and 36 relationships.
Title: C.6.0

Elements:
E1. sendTask "Notify Failed Credit Transaction"
E2. endEvent "Failed Credit Transaction"
E3. intermediateThrowEvent with compensateEventDefinition "Booking"
E4. subProcess "Make Booking"
E5. serviceTask "Book Flight" (inside E4)
E6. dataOutput "Itinerary"
E7. boundaryEvent with compensateEventDefinition "Flight" (inside E5)
E8. boundaryEvent with errorEventDefinition (no label) (inside E10)
E9. sendTask "Request Credit Card Information"
E10. serviceTask "Charge Credit Card"
E11. sendTask "Confirm Booking"
E12. serviceTask "Cancel Flight" (inside E4)
E13. parallelGateway (no label) (inside E4)
E14. parallelGateway (no label) (inside E4)
E15. intermediateCatchEvent with messageEventDefinition "Offer Approved"
E16. endEvent "Travel Booked" (inside E4)
E17. startEvent (no label) (inside E4)
E18. dataInput "Travel Request"
E19. endEvent "Booking Confirmed"
E20. boundaryEvent with timerEventDefinition "24 Hours" (inside E9)
E21. serviceTask "Book Hotel" (inside E4)
E22. sendTask "Make Flights and Hotel Offer"
E23. sendTask "Notify Customer Offer Expired"
E24. boundaryEvent with compensateEventDefinition "Hotel" (inside E21)
E25. eventBasedGateway (no label)
E26. serviceTask "Cancel Hotel" (inside E4)
E27. startEvent with messageEventDefinition "Receive Travel Request"
E28. intermediateCatchEvent with timerEventDefinition "24 Hours"
E29. endEvent "Offer Expired"
E30. serviceTask "Update Customer Record"
E31. intermediateCatchEvent with messageEventDefinition "Cancel Request"
E32. endEvent "Request Cancelled"
E33. subProcess "Handle Compensation" (inside E4)
E34. intermediateThrowEvent with compensateEventDefinition "Flight" (inside E33)
E35. parallelGateway (no label) (inside E33)
E36. parallelGateway (no label) (inside E33)
E37. startEvent with compensateEventDefinition "Booking" (inside E33)
E38. endEvent (no label) (inside E33)
E39. intermediateThrowEvent with compensateEventDefinition "Hotel" (inside E33)
E40. sendTask "Notify Failed Booking"
E41. boundaryEvent with errorEventDefinition (no label) (inside E4)
E42. endEvent "Failed Booking"

Relationships:
R1. sequenceFlow from E36 to E38
R2. sequenceFlow from E39 to E36
R3. sequenceFlow from E34 to E36
R4. sequenceFlow from E35 to E39
R5. sequenceFlow from E35 to E34
R6. sequenceFlow from E37 to E35
R7. sequenceFlow from E17 to E13
R8. sequenceFlow from E14 to E16
R9. sequenceFlow from E13 to E5
R10. sequenceFlow from E5 to E14
R11. sequenceFlow from E21 to E14
R12. sequenceFlow from E13 to E21
R13. association from E24 to E26
R14. association from E7 to E12
R15. dataOutputAssociation from E11 to E6
R16. dataInputAssociation from E18 to E22
R17. sequenceFlow from E15 to E9
R18. sequenceFlow from E25 to E28
R19. sequenceFlow from E25 to E15
R20. sequenceFlow from E25 to E31
R21. sequenceFlow from E8 to E3
R22. sequenceFlow from E11 to E19
R23. sequenceFlow from E41 to E40
R24. sequenceFlow from E40 to E42
R25. sequenceFlow from E10 to E11
R26. sequenceFlow from E4 to E10
R27. sequenceFlow from E27 to E22
R28. sequenceFlow from E22 to E25
R29. sequenceFlow from E31 to E30
R30. sequenceFlow from E30 to E32
R31. sequenceFlow from E28 to E23
R32. sequenceFlow from E23 to E29
R33. sequenceFlow from E20 to E23
R34. sequenceFlow from E3 to E1
R35. sequenceFlow from E1 to E2
R36. sequenceFlow from E9 to E4
