Draw the following BPMN diagram in BPMN 2.0 XML. It has 27 elements and 35 relationships.
Title: E_j05

Elements:
E1. sendTask "Request visa"
E2. sendTask "Register at GIS"
E3. userTask "Renew your permit of residence"
E4. exclusiveGateway "Are you going to have a radio or TV?"
E5. exclusiveGateway (no label)
E6. serviceTask "Organise accommodation"
E7. userTask "Check passport validity"
E8. sendTask "Request "Aufenthaltstitel""
E9. sendTask "Inform country of origin about the relocation"
E10. sendTask "Register the new residence with local authorities"
E11. serviceTask "Obtain gas and energy vendor"
E12. userTask "Live and work in Austria"
E13. userTask "Return to country of origin"
E14. exclusiveGateway "How long are you going to stay?"
E15. exclusiveGateway (no label)
E16. parallelGateway (no label)
E17. parallelGateway (no label)
E18. parallelGateway (no label)
E19. parallelGateway (no label)
E20. exclusiveGateway "Is the permit of residence still valid?"
E21. exclusiveGateway (no label)
E22. exclusiveGateway "Do you wish to stay or go back?"
E23. startEvent (no label)
E24. endEvent (no label)
E25. userTask "Open an Austrian bank account"
E26. sendTask "Request "Rot-Weiß-Rot" card"
E27. serviceTask "Take care of internet and mobile communication"

Relationships:
R1. sequenceFlow from E23 to E7
R2. sequenceFlow from E15 to E16
R3. sequenceFlow from E1 to E15
R4. sequenceFlow from E7 to E14
R5. sequenceFlow from E8 to E15
R6. sequenceFlow from E26 to E15
R7. sequenceFlow from E14 to E26 "24 months + working in Austria"
R8. sequenceFlow from E14 to E8 "> 6 months but < 24 months"
R9. sequenceFlow from E16 to E6
R10. sequenceFlow from E16 to E25
R11. sequenceFlow from E6 to E17
R12. sequenceFlow from E25 to E17
R13. sequenceFlow from E17 to E9
R14. sequenceFlow from E9 to E10
R15. sequenceFlow from E10 to E18
R16. sequenceFlow from E18 to E4
R17. sequenceFlow from E2 to E5
R18. sequenceFlow from E4 to E2 "yes"
R19. sequenceFlow from E18 to E11
R20. sequenceFlow from E11 to E19
R21. sequenceFlow from E4 to E5 "no"
R22. sequenceFlow from E5 to E19
R23. sequenceFlow from E18 to E27
R24. sequenceFlow from E27 to E19
R25. sequenceFlow from E13 to E24
R26. sequenceFlow from E20 to E3 "no"
R27. sequenceFlow from E3 to E21
R28. sequenceFlow from E20 to E21 "yes"
R29. sequenceFlow from E19 to E12
R30. sequenceFlow from E12 to E20
R31. sequenceFlow from E21 to E22
R32. sequenceFlow from E22 to E12 "stay in Austria"
R33. sequenceFlow from E22 to E13 "leave Austria"
R34. sequenceFlow from E14 to E1 "< 6 months"
R35. sequenceFlow from E14 to E15 "< 90 days"
