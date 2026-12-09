Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 27 elemen dan 35 hubungan.
Judul: E_j05

Elemen:
E1. sendTask "Request visa"
E2. sendTask "Register at GIS"
E3. userTask "Renew your permit of residence"
E4. exclusiveGateway "Are you going to have a radio or TV?"
E5. exclusiveGateway (tanpa label)
E6. serviceTask "Organise accommodation"
E7. userTask "Check passport validity"
E8. sendTask "Request "Aufenthaltstitel""
E9. sendTask "Inform country of origin about the relocation"
E10. sendTask "Register the new residence with local authorities"
E11. serviceTask "Obtain gas and energy vendor"
E12. userTask "Live and work in Austria"
E13. userTask "Return to country of origin"
E14. exclusiveGateway "How long are you going to stay?"
E15. exclusiveGateway (tanpa label)
E16. parallelGateway (tanpa label)
E17. parallelGateway (tanpa label)
E18. parallelGateway (tanpa label)
E19. parallelGateway (tanpa label)
E20. exclusiveGateway "Is the permit of residence still valid?"
E21. exclusiveGateway (tanpa label)
E22. exclusiveGateway "Do you wish to stay or go back?"
E23. startEvent (tanpa label)
E24. endEvent (tanpa label)
E25. userTask "Open an Austrian bank account"
E26. sendTask "Request "Rot-Weiß-Rot" card"
E27. serviceTask "Take care of internet and mobile communication"

Hubungan:
R1. sequenceFlow dari E23 ke E7
R2. sequenceFlow dari E15 ke E16
R3. sequenceFlow dari E1 ke E15
R4. sequenceFlow dari E7 ke E14
R5. sequenceFlow dari E8 ke E15
R6. sequenceFlow dari E26 ke E15
R7. sequenceFlow dari E14 ke E26 "24 months + working in Austria"
R8. sequenceFlow dari E14 ke E8 "> 6 months but < 24 months"
R9. sequenceFlow dari E16 ke E6
R10. sequenceFlow dari E16 ke E25
R11. sequenceFlow dari E6 ke E17
R12. sequenceFlow dari E25 ke E17
R13. sequenceFlow dari E17 ke E9
R14. sequenceFlow dari E9 ke E10
R15. sequenceFlow dari E10 ke E18
R16. sequenceFlow dari E18 ke E4
R17. sequenceFlow dari E2 ke E5
R18. sequenceFlow dari E4 ke E2 "yes"
R19. sequenceFlow dari E18 ke E11
R20. sequenceFlow dari E11 ke E19
R21. sequenceFlow dari E4 ke E5 "no"
R22. sequenceFlow dari E5 ke E19
R23. sequenceFlow dari E18 ke E27
R24. sequenceFlow dari E27 ke E19
R25. sequenceFlow dari E13 ke E24
R26. sequenceFlow dari E20 ke E3 "no"
R27. sequenceFlow dari E3 ke E21
R28. sequenceFlow dari E20 ke E21 "yes"
R29. sequenceFlow dari E19 ke E12
R30. sequenceFlow dari E12 ke E20
R31. sequenceFlow dari E21 ke E22
R32. sequenceFlow dari E22 ke E12 "stay in Austria"
R33. sequenceFlow dari E22 ke E13 "leave Austria"
R34. sequenceFlow dari E14 ke E1 "< 6 months"
R35. sequenceFlow dari E14 ke E15 "< 90 days"
