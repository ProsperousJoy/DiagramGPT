Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 31 elemen dan 38 hubungan.
Judul: M_g01

Elemen:
E1. manualTask "put it on your shopping list"
E2. manualTask "tell artist what to change"
E3. manualTask "turn on the printer"
E4. exclusiveGateway "is it under 100 grams?"
E5. exclusiveGateway (tanpa label)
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
E16. exclusiveGateway (tanpa label)
E17. exclusiveGateway "satisfied with the result?"
E18. exclusiveGateway (tanpa label)
E19. exclusiveGateway "have you color at home?"
E20. startEvent "Start"
E21. exclusiveGateway (tanpa label)
E22. exclusiveGateway "enough plastic?"
E23. parallelGateway (tanpa label)
E24. parallelGateway (tanpa label)
E25. exclusiveGateway (tanpa label)
E26. exclusiveGateway "succesefully prepared ?"
E27. endEvent "End"
E28. manualTask "heat up extruder"
E29. serviceTask "extruder send back status"
E30. userTask "import STL file into program and request conversion"
E31. serviceTask "program generates gcode file from STL"

Hubungan:
R1. sequenceFlow dari E1 ke E5
R2. sequenceFlow dari E10 ke E21
R3. sequenceFlow dari E19 ke E4 "Yes"
R4. sequenceFlow dari E3 ke E24
R5. sequenceFlow dari E31 ke E24
R6. sequenceFlow dari E24 ke E26
R7. sequenceFlow dari E19 ke E10 "No"
R8. sequenceFlow dari E8 ke E17
R9. sequenceFlow dari E4 ke E5 "No"
R10. sequenceFlow dari E4 ke E1 "Yes"
R11. sequenceFlow dari E7 ke E8
R12. sequenceFlow dari E5 ke E21
R13. sequenceFlow dari E21 ke E22
R14. sequenceFlow dari E9 ke E19
R15. sequenceFlow dari E18 ke E9
R16. sequenceFlow dari E22 ke E18 "No"
R17. sequenceFlow dari E28 ke E29
R18. sequenceFlow dari E12 ke E23
R19. sequenceFlow dari E25 ke E12
R20. sequenceFlow dari E26 ke E25 "No"
R21. sequenceFlow dari E22 ke E25
R22. sequenceFlow dari E6 ke E24
R23. sequenceFlow dari E30 ke E31
R24. sequenceFlow dari E11 ke E27
R25. sequenceFlow dari E13 ke E11
R26. sequenceFlow dari E26 ke E13 "Yes"
R27. sequenceFlow dari E17 ke E2 "No"
R28. sequenceFlow dari E2 ke E16
R29. sequenceFlow dari E17 ke E18 "Yes"
R30. sequenceFlow dari E23 ke E6
R31. sequenceFlow dari E16 ke E7
R32. sequenceFlow dari E29 ke E24
R33. sequenceFlow dari E23 ke E30
R34. sequenceFlow dari E23 ke E3
R35. sequenceFlow dari E23 ke E28
R36. sequenceFlow dari E15 ke E16
R37. sequenceFlow dari E14 ke E15
R38. sequenceFlow dari E20 ke E14
