Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 42 elemen dan 36 hubungan.
Judul: C.6.0

Elemen:
E1. sendTask "Notify Failed Credit Transaction"
E2. endEvent "Failed Credit Transaction"
E3. intermediateThrowEvent dengan compensateEventDefinition "Booking"
E4. subProcess "Make Booking"
E5. serviceTask "Book Flight" (di dalam E4)
E6. dataOutput "Itinerary"
E7. boundaryEvent dengan compensateEventDefinition "Flight" (di dalam E5)
E8. boundaryEvent dengan errorEventDefinition (tanpa label) (di dalam E10)
E9. sendTask "Request Credit Card Information"
E10. serviceTask "Charge Credit Card"
E11. sendTask "Confirm Booking"
E12. serviceTask "Cancel Flight" (di dalam E4)
E13. parallelGateway (tanpa label) (di dalam E4)
E14. parallelGateway (tanpa label) (di dalam E4)
E15. intermediateCatchEvent dengan messageEventDefinition "Offer Approved"
E16. endEvent "Travel Booked" (di dalam E4)
E17. startEvent (tanpa label) (di dalam E4)
E18. dataInput "Travel Request"
E19. endEvent "Booking Confirmed"
E20. boundaryEvent dengan timerEventDefinition "24 Hours" (di dalam E9)
E21. serviceTask "Book Hotel" (di dalam E4)
E22. sendTask "Make Flights and Hotel Offer"
E23. sendTask "Notify Customer Offer Expired"
E24. boundaryEvent dengan compensateEventDefinition "Hotel" (di dalam E21)
E25. eventBasedGateway (tanpa label)
E26. serviceTask "Cancel Hotel" (di dalam E4)
E27. startEvent dengan messageEventDefinition "Receive Travel Request"
E28. intermediateCatchEvent dengan timerEventDefinition "24 Hours"
E29. endEvent "Offer Expired"
E30. serviceTask "Update Customer Record"
E31. intermediateCatchEvent dengan messageEventDefinition "Cancel Request"
E32. endEvent "Request Cancelled"
E33. subProcess "Handle Compensation" (di dalam E4)
E34. intermediateThrowEvent dengan compensateEventDefinition "Flight" (di dalam E33)
E35. parallelGateway (tanpa label) (di dalam E33)
E36. parallelGateway (tanpa label) (di dalam E33)
E37. startEvent dengan compensateEventDefinition "Booking" (di dalam E33)
E38. endEvent (tanpa label) (di dalam E33)
E39. intermediateThrowEvent dengan compensateEventDefinition "Hotel" (di dalam E33)
E40. sendTask "Notify Failed Booking"
E41. boundaryEvent dengan errorEventDefinition (tanpa label) (di dalam E4)
E42. endEvent "Failed Booking"

Hubungan:
R1. sequenceFlow dari E36 ke E38
R2. sequenceFlow dari E39 ke E36
R3. sequenceFlow dari E34 ke E36
R4. sequenceFlow dari E35 ke E39
R5. sequenceFlow dari E35 ke E34
R6. sequenceFlow dari E37 ke E35
R7. sequenceFlow dari E17 ke E13
R8. sequenceFlow dari E14 ke E16
R9. sequenceFlow dari E13 ke E5
R10. sequenceFlow dari E5 ke E14
R11. sequenceFlow dari E21 ke E14
R12. sequenceFlow dari E13 ke E21
R13. association dari E24 ke E26
R14. association dari E7 ke E12
R15. dataOutputAssociation dari E11 ke E6
R16. dataInputAssociation dari E18 ke E22
R17. sequenceFlow dari E15 ke E9
R18. sequenceFlow dari E25 ke E28
R19. sequenceFlow dari E25 ke E15
R20. sequenceFlow dari E25 ke E31
R21. sequenceFlow dari E8 ke E3
R22. sequenceFlow dari E11 ke E19
R23. sequenceFlow dari E41 ke E40
R24. sequenceFlow dari E40 ke E42
R25. sequenceFlow dari E10 ke E11
R26. sequenceFlow dari E4 ke E10
R27. sequenceFlow dari E27 ke E22
R28. sequenceFlow dari E22 ke E25
R29. sequenceFlow dari E31 ke E30
R30. sequenceFlow dari E30 ke E32
R31. sequenceFlow dari E28 ke E23
R32. sequenceFlow dari E23 ke E29
R33. sequenceFlow dari E20 ke E23
R34. sequenceFlow dari E3 ke E1
R35. sequenceFlow dari E1 ke E2
R36. sequenceFlow dari E9 ke E4
