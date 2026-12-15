Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 29 elemen dan 33 hubungan.
Judul: M_j03

Elemen:
E1. manualTask "Select required part"
E2. manualTask "Query webshops for part"
E3. manualTask "Find out delivery details"
E4. manualTask "Save details in list"
E5. serviceTask "Compare prices"
E6. manualTask "Order parts"
E7. manualTask "Update stock"
E8. serviceTask "Generate list of parts with cheapest price"
E9. manualTask "Build item"
E10. manualTask "Check order status"
E11. manualTask "Check quantity of parts"
E12. serviceTask "Compare prices"
E13. manualTask "Order cheapest part"
E14. exclusiveGateway (tanpa label)
E15. exclusiveGateway "All required parts covered?"
E16. exclusiveGateway "part already ordered?"
E17. parallelGateway (tanpa label)
E18. exclusiveGateway (tanpa label)
E19. exclusiveGateway "Part missing?"
E20. parallelGateway (tanpa label)
E21. exclusiveGateway "Quantity?"
E22. exclusiveGateway (tanpa label)
E23. startEvent "Contract Project"
E24. intermediateCatchEvent dengan signalEventDefinition "Part arrived"
E25. manualTask "Close contract project"
E26. serviceTask "Compare delivery time"
E27. manualTask "Order fastest part"
E28. manualTask "Update accounting"
E29. endEvent "contract finished"

Hubungan:
R1. sequenceFlow dari E2 ke E3
R2. sequenceFlow dari E3 ke E4
R3. sequenceFlow dari E23 ke E14
R4. sequenceFlow dari E1 ke E2
R5. sequenceFlow dari E8 ke E6
R6. sequenceFlow dari E5 ke E15
R7. sequenceFlow dari E14 ke E1
R8. sequenceFlow dari E6 ke E18
R9. sequenceFlow dari E4 ke E5
R10. sequenceFlow dari E10 ke E16
R11. sequenceFlow dari E25 ke E29
R12. sequenceFlow dari E9 ke E19
R13. sequenceFlow dari E7 ke E17
R14. sequenceFlow dari E11 ke E21
R15. sequenceFlow dari E26 ke E27
R16. sequenceFlow dari E12 ke E13
R17. sequenceFlow dari E13 ke E22
R18. sequenceFlow dari E27 ke E22
R19. sequenceFlow dari E24 ke E20
R20. sequenceFlow dari E16 ke E11 "no"
R21. sequenceFlow dari E20 ke E7
R22. sequenceFlow dari E17 ke E9
R23. sequenceFlow dari E15 ke E14 "no"
R24. sequenceFlow dari E15 ke E8 "yes"
R25. sequenceFlow dari E20 ke E28
R26. sequenceFlow dari E28 ke E17
R27. sequenceFlow dari E21 ke E26 "Below 3"
R28. sequenceFlow dari E18 ke E24
R29. sequenceFlow dari E19 ke E10 "yes"
R30. sequenceFlow dari E21 ke E12 "Below 5 and above 3"
R31. sequenceFlow dari E19 ke E25 "no"
R32. sequenceFlow dari E16 ke E18 "yes"
R33. sequenceFlow dari E22 ke E18
