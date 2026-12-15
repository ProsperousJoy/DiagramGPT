Draw the following BPMN diagram in BPMN 2.0 XML. It has 35 elements and 38 relationships.
Title: X_g03

Elements:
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
E17. exclusiveGateway (no label)
E18. parallelGateway (no label)
E19. parallelGateway (no label)
E20. endEvent "Run finished"
E21. task "Select starting block"
E22. task "Stop to measure the time"
E23. task "Get total running time"
E24. task "Drink iso sport"
E25. parallelGateway (no label)
E26. parallelGateway (no label)
E27. exclusiveGateway "Took less than 25 minutes?"
E28. startEvent "Participate Night Run"
E29. task "Go to the run from home"
E30. task "Do Training"
E31. textAnnotation "Runner"
E32. textAnnotation "Runner"
E33. textAnnotation "Runner"
E34. task "Start to measure time"
E35. textAnnotation "Fitness gadget"

Relationships:
R1. sequenceFlow from E28 to E21
R2. sequenceFlow from E21 to E25
R3. sequenceFlow from E25 to E11
R4. sequenceFlow from E25 to E34
R5. sequenceFlow from E34 to E26
R6. sequenceFlow from E11 to E26
R7. sequenceFlow from E26 to E22
R8. sequenceFlow from E22 to E23
R9. sequenceFlow from E23 to E27
R10. sequenceFlow from E12 to E13
R11. sequenceFlow from E13 to E16
R12. sequenceFlow from E29 to E17
R13. sequenceFlow from E4 to E17
R14. sequenceFlow from E17 to E18
R15. sequenceFlow from E18 to E8
R16. sequenceFlow from E18 to E24
R17. sequenceFlow from E24 to E19
R18. sequenceFlow from E8 to E19
R19. sequenceFlow from E27 to E30 "no"
R20. sequenceFlow from E27 to E12 "yes"
R21. sequenceFlow from E19 to E14
R22. sequenceFlow from E14 to E20
R23. sequenceFlow from E16 to E29 "yes"
R24. sequenceFlow from E16 to E4 "no"
R25. sequenceFlow from E30 to E21
R26. association from E21 to E15
R27. association from E11 to E7
R28. association from E23 to E10
R29. association from E34 to E35
R30. association from E22 to E9
R31. association from E13 to E6
R32. association from E1 to E4
R33. association from E2 to E8
R34. association from E33 to E29
R35. association from E32 to E24
R36. association from E14 to E3
R37. association from E5 to E12
R38. association from E31 to E30
