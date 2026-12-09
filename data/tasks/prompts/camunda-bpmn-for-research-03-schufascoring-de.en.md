Draw the following BPMN diagram in BPMN 2.0 XML. It has 23 elements and 27 relationships.
Title: 03-Schufascoring-de

Elements:
E1. participant "Kreditvergabe Frontend (Bank)"
E2. participant "Schufascoring (Bank)"
E3. task "Verzögerung melden" (inside E2)
E4. intermediateCatchEvent with messageEventDefinition "Schufascore verzögert" (inside E2)
E5. intermediateCatchEvent with messageEventDefinition "Schufascore ermittelt" (inside E2)
E6. task "Scoring-anfrage senden" (inside E2)
E7. task "Schufascore zurückmelden" (inside E2)
E8. eventBasedGateway (no label) (inside E2)
E9. exclusiveGateway (no label) (inside E2)
E10. startEvent with messageEventDefinition "Schufascoring angefragt" (inside E2)
E11. endEvent "Schufascore vorhanden" (inside E2)
E12. intermediateCatchEvent with messageEventDefinition "Schufascore sofort ermittelt" (inside E2)
E13. participant "Scoringservice (Schufa)"
E14. task "Schufascore senden" (inside E13)
E15. task "Scoring durchführen (level 1)" (inside E13)
E16. exclusiveGateway "Schufascore verfügbar?" (inside E13)
E17. exclusiveGateway (no label) (inside E13)
E18. startEvent with messageEventDefinition "Scoringanfrage gestellt" (inside E13)
E19. endEvent "Scoringanfrage bearbeitet" (inside E13)
E20. task "Verzögerung melden" (inside E13)
E21. task "Scoring durchführen (level 2)" (inside E13)
E22. task "Schufascore senden" (inside E13)
E23. textAnnotation "inkl. ID für message queueing" (inside E13)

Relationships:
R1. messageFlow from E1 to E10
R2. messageFlow from E3 to E1
R3. messageFlow from E7 to E1
R4. messageFlow from E6 to E18
R5. messageFlow from E14 to E12
R6. messageFlow from E22 to E5
R7. messageFlow from E20 to E4
R8. sequenceFlow from E10 to E6
R9. sequenceFlow from E3 to E5
R10. sequenceFlow from E5 to E9
R11. sequenceFlow from E9 to E7
R12. sequenceFlow from E7 to E11
R13. sequenceFlow from E12 to E9
R14. sequenceFlow from E4 to E3
R15. sequenceFlow from E6 to E8
R16. sequenceFlow from E8 to E4
R17. sequenceFlow from E8 to E12
R18. sequenceFlow from E18 to E15
R19. sequenceFlow from E15 to E16
R20. sequenceFlow from E20 to E21
R21. sequenceFlow from E21 to E22
R22. sequenceFlow from E14 to E17
R23. sequenceFlow from E22 to E17
R24. sequenceFlow from E17 to E19
R25. sequenceFlow from E16 to E14 "ja"
R26. sequenceFlow from E16 to E20 "nein"
R27. association from E20 to E23
