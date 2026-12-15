Draw the following BPMN diagram in BPMN 2.0 XML. It has 31 elements and 38 relationships.
Title: M_g01

Elements:
E1. manualTask "put it on your shopping list"
E2. manualTask "tell artist what to change"
E3. manualTask "turn on the printer"
E4. exclusiveGateway "is it under 100 grams?"
E5. exclusiveGateway (no label)
E6. manualTask "heat up the bed"
E7. userTask "artist creates model"
E8. userTask "recieve 3D model from artist"
E9. manualTask "choose a plastic color for model"
E10. userTask "order it"
E11. serviceTask "program executed printing"
E12. userTask "Prepare the model for printing"
E13. userTask "Request print in program"
E14. manualTask "create sketches"
E15. userTask "send sketches to artist"
E16. exclusiveGateway (no label)
E17. exclusiveGateway "satisfied with the result?"
E18. exclusiveGateway (no label)
E19. exclusiveGateway "have you color at home?"
E20. startEvent "Start"
E21. exclusiveGateway (no label)
E22. exclusiveGateway "enough plastic?"
E23. parallelGateway (no label)
E24. parallelGateway (no label)
E25. exclusiveGateway (no label)
E26. exclusiveGateway "succesefully prepared ?"
E27. endEvent "End"
E28. manualTask "heat up extruder"
E29. serviceTask "extruder send back status"
E30. userTask "import STL file into program and request conversion"
E31. serviceTask "program generates gcode file from STL"

Relationships:
R1. sequenceFlow from E1 to E5
R2. sequenceFlow from E10 to E21
R3. sequenceFlow from E19 to E4 "Yes"
R4. sequenceFlow from E3 to E24
R5. sequenceFlow from E31 to E24
R6. sequenceFlow from E24 to E26
R7. sequenceFlow from E19 to E10 "No"
R8. sequenceFlow from E8 to E17
R9. sequenceFlow from E4 to E5 "No"
R10. sequenceFlow from E4 to E1 "Yes"
R11. sequenceFlow from E7 to E8
R12. sequenceFlow from E5 to E21
R13. sequenceFlow from E21 to E22
R14. sequenceFlow from E9 to E19
R15. sequenceFlow from E18 to E9
R16. sequenceFlow from E22 to E18 "No"
R17. sequenceFlow from E28 to E29
R18. sequenceFlow from E12 to E23
R19. sequenceFlow from E25 to E12
R20. sequenceFlow from E26 to E25 "No"
R21. sequenceFlow from E22 to E25
R22. sequenceFlow from E6 to E24
R23. sequenceFlow from E30 to E31
R24. sequenceFlow from E11 to E27
R25. sequenceFlow from E13 to E11
R26. sequenceFlow from E26 to E13 "Yes"
R27. sequenceFlow from E17 to E2 "No"
R28. sequenceFlow from E2 to E16
R29. sequenceFlow from E17 to E18 "Yes"
R30. sequenceFlow from E23 to E6
R31. sequenceFlow from E16 to E7
R32. sequenceFlow from E29 to E24
R33. sequenceFlow from E23 to E30
R34. sequenceFlow from E23 to E3
R35. sequenceFlow from E23 to E28
R36. sequenceFlow from E15 to E16
R37. sequenceFlow from E14 to E15
R38. sequenceFlow from E20 to E14
