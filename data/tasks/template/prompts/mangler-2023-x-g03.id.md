Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 35 elemen dan 38 hubungan.
Judul: X_g03

Elemen:
E1. textAnnotation "Runner"
E2. textAnnotation "Runner"
E3. textAnnotation "App"
E4. task "Go directly after work to the run"
E5. textAnnotation "Runner"
E6. textAnnotation "App"
E7. textAnnotation "Runner"
E8. task "Run the night run"
E9. textAnnotation "Fitness gadget"
E10. textAnnotation "Fitness gadget"
E11. task "Run 5 km"
E12. task "Satisfied with the result"
E13. task "Get starting number"
E14. task "Receive final running time"
E15. textAnnotation "Runner"
E16. exclusiveGateway "Ends workday >1h before starting time?"
E17. exclusiveGateway (tanpa label)
E18. parallelGateway (tanpa label)
E19. parallelGateway (tanpa label)
E20. endEvent "Run finished"
E21. task "Select starting block"
E22. task "Stop to measure the time"
E23. task "Get total running time"
E24. task "Drink iso sport"
E25. parallelGateway (tanpa label)
E26. parallelGateway (tanpa label)
E27. exclusiveGateway "Took less than 25 minutes?"
E28. startEvent "Participate Night Run"
E29. task "Go to the run from home"
E30. task "Do Training"
E31. textAnnotation "Runner"
E32. textAnnotation "Runner"
E33. textAnnotation "Runner"
E34. task "Start to measure time"
E35. textAnnotation "Fitness gadget"

Hubungan:
R1. sequenceFlow dari E28 ke E21
R2. sequenceFlow dari E21 ke E25
R3. sequenceFlow dari E25 ke E11
R4. sequenceFlow dari E25 ke E34
R5. sequenceFlow dari E34 ke E26
R6. sequenceFlow dari E11 ke E26
R7. sequenceFlow dari E26 ke E22
R8. sequenceFlow dari E22 ke E23
R9. sequenceFlow dari E23 ke E27
R10. sequenceFlow dari E12 ke E13
R11. sequenceFlow dari E13 ke E16
R12. sequenceFlow dari E29 ke E17
R13. sequenceFlow dari E4 ke E17
R14. sequenceFlow dari E17 ke E18
R15. sequenceFlow dari E18 ke E8
R16. sequenceFlow dari E18 ke E24
R17. sequenceFlow dari E24 ke E19
R18. sequenceFlow dari E8 ke E19
R19. sequenceFlow dari E27 ke E30 "no"
R20. sequenceFlow dari E27 ke E12 "yes"
R21. sequenceFlow dari E19 ke E14
R22. sequenceFlow dari E14 ke E20
R23. sequenceFlow dari E16 ke E29 "yes"
R24. sequenceFlow dari E16 ke E4 "no"
R25. sequenceFlow dari E30 ke E21
R26. association dari E21 ke E15
R27. association dari E11 ke E7
R28. association dari E23 ke E10
R29. association dari E34 ke E35
R30. association dari E22 ke E9
R31. association dari E13 ke E6
R32. association dari E1 ke E4
R33. association dari E2 ke E8
R34. association dari E33 ke E29
R35. association dari E32 ke E24
R36. association dari E14 ke E3
R37. association dari E5 ke E12
R38. association dari E31 ke E30
