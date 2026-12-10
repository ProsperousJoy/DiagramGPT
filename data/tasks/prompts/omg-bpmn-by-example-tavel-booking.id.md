Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 55 elemen dan 46 hubungan.
Judul: Tavel Booking

Elemen:
E1. subProcess "Booking"
E2. task "Book Flight" (di dalam E1)
E3. sendTask "Notify Customer to Start Again"
E4. boundaryEvent dengan compensateEventDefinition "Flight" (di dalam E2)
E5. task "Cancel Flight" (di dalam E1)
E6. intermediateCatchEvent dengan timerEventDefinition "24 hours"
E7. startEvent (tanpa label) (di dalam E1)
E8. endEvent "Reservation Completed" (di dalam E1)
E9. subProcess (tanpa label)
E10. task "Book Hotel" (di dalam E1)
E11. task "Search Flights based on Customer Request" (di dalam E9)
E12. task "Evaluate Flights within Customer Criteria" (di dalam E9)
E13. sendTask "Present Flights and Hotel Rooms Alternatives to Customer"
E14. boundaryEvent dengan compensateEventDefinition "Hotel" (di dalam E10)
E15. task "Cancel Hotel" (di dalam E1)
E16. task "Update Customer Record (Request Cancelled)"
E17. task "Package Flights and Hotel Rooms for Customer Review"
E18. task "Charge Credit Card"
E19. eventBasedGateway (tanpa label)
E20. startEvent dengan messageEventDefinition "Receive Customer Flight and Hotel Room Reservation Request"
E21. intermediateCatchEvent dengan messageEventDefinition "Cancel Request"
E22. endEvent dengan messageEventDefinition "Request Cancelled"
E23. endEvent "Booking Successfully Completed"
E24. task "Search Hotel Rooms based on Customer Request" (di dalam E9)
E25. task "Evaluate Hotel Rooms within Customer Criteria" (di dalam E9)
E26. boundaryEvent dengan errorEventDefinition (tanpa label) (di dalam E18)
E27. subProcess "Update Credit Card Information" (di dalam E1)
E28. boundaryEvent dengan timerEventDefinition "24 Hours" (di dalam E30)
E29. task "Update Credit Card Info" (di dalam E27)
E30. sendTask "Request Credit Card Information from Customer"
E31. endEvent (tanpa label) (di dalam E27)
E32. startEvent dengan messageEventDefinition, isInterrupting=false (tanpa label) (di dalam E27)
E33. exclusiveGateway (tanpa label)
E34. intermediateCatchEvent dengan messageEventDefinition "Customer make Selection"
E35. sendTask "Notify Customer Invalid Credit Card"
E36. exclusiveGateway "Retry Limit Exceeded?"
E37. intermediateThrowEvent dengan compensateEventDefinition "Booking"
E38. endEvent "Booking Not Completed"
E39. subProcess "Handle Compensation" (di dalam E1)
E40. task "Update Customer Record" (di dalam E39)
E41. intermediateThrowEvent dengan compensateEventDefinition "Flight" (di dalam E39)
E42. intermediateThrowEvent dengan compensateEventDefinition "Hotel" (di dalam E39)
E43. endEvent (tanpa label) (di dalam E39)
E44. startEvent dengan compensateEventDefinition "Booking" (di dalam E39)
E45. subProcess "Handle Booking Error" (di dalam E1)
E46. intermediateThrowEvent dengan compensateEventDefinition "Flight" (di dalam E45)
E47. parallelGateway (tanpa label) (di dalam E45)
E48. parallelGateway (tanpa label) (di dalam E45)
E49. endEvent dengan errorEventDefinition "Booking Error 2" (di dalam E45)
E50. startEvent dengan errorEventDefinition "Booking Error 1" (di dalam E45)
E51. sendTask "Notify Customer Failed Booking"
E52. exclusiveGateway "Retry Limit Exceeded?"
E53. boundaryEvent dengan errorEventDefinition "Booking Error 2" (di dalam E1)
E54. endEvent (tanpa label)
E55. intermediateThrowEvent dengan compensateEventDefinition "Hotel" (di dalam E45)

Hubungan:
R1. sequenceFlow dari E11 ke E12
R2. sequenceFlow dari E24 ke E25
R3. sequenceFlow dari E32 ke E29
R4. sequenceFlow dari E29 ke E31
R5. sequenceFlow dari E44 ke E41
R6. sequenceFlow dari E41 ke E42
R7. sequenceFlow dari E42 ke E40
R8. sequenceFlow dari E40 ke E43
R9. sequenceFlow dari E50 ke E47
R10. sequenceFlow dari E47 ke E46
R11. sequenceFlow dari E47 ke E55
R12. sequenceFlow dari E46 ke E48
R13. sequenceFlow dari E55 ke E48
R14. sequenceFlow dari E48 ke E49
R15. sequenceFlow dari E7 ke E2
R16. sequenceFlow dari E7 ke E10
R17. sequenceFlow dari E2 ke E8
R18. sequenceFlow dari E10 ke E8
R19. association dari E4 ke E5
R20. association dari E14 ke E15
R21. sequenceFlow dari E20 ke E9
R22. sequenceFlow dari E9 ke E17
R23. sequenceFlow dari E17 ke E13
R24. sequenceFlow dari E13 ke E19
R25. sequenceFlow dari E3 ke E16
R26. sequenceFlow dari E21 ke E16
R27. sequenceFlow dari E19 ke E21
R28. sequenceFlow dari E16 ke E22
R29. sequenceFlow dari E19 ke E6
R30. sequenceFlow dari E6 ke E3
R31. sequenceFlow dari E19 ke E34
R32. sequenceFlow dari E34 ke E30
R33. sequenceFlow dari E28 ke E3
R34. sequenceFlow dari E30 ke E33
R35. sequenceFlow dari E33 ke E1
R36. sequenceFlow dari E1 ke E18
R37. sequenceFlow dari E18 ke E23
R38. sequenceFlow dari E26 ke E37
R39. sequenceFlow dari E37 ke E36
R40. sequenceFlow dari E36 ke E30 "No"
R41. sequenceFlow dari E53 ke E52
R42. sequenceFlow dari E52 ke E33 "No"
R43. sequenceFlow dari E36 ke E35 "Yes"
R44. sequenceFlow dari E35 ke E38
R45. sequenceFlow dari E52 ke E51 "Yes"
R46. sequenceFlow dari E51 ke E54
