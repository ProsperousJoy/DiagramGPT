Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 23 elemen dan 27 hubungan.
Judul: 03-Schufascoring-de

Elemen:
E1. participant "Kreditvergabe Frontend (Bank)"
E2. participant "Schufascoring (Bank)"
E3. task "Verzögerung melden" (di dalam E2)
E4. intermediateCatchEvent dengan messageEventDefinition "Schufascore verzögert" (di dalam E2)
E5. intermediateCatchEvent dengan messageEventDefinition "Schufascore ermittelt" (di dalam E2)
E6. task "Scoring-anfrage senden" (di dalam E2)
E7. task "Schufascore zurückmelden" (di dalam E2)
E8. eventBasedGateway (tanpa label) (di dalam E2)
E9. exclusiveGateway (tanpa label) (di dalam E2)
E10. startEvent dengan messageEventDefinition "Schufascoring angefragt" (di dalam E2)
E11. endEvent "Schufascore vorhanden" (di dalam E2)
E12. intermediateCatchEvent dengan messageEventDefinition "Schufascore sofort ermittelt" (di dalam E2)
E13. participant "Scoringservice (Schufa)"
E14. task "Schufascore senden" (di dalam E13)
E15. task "Scoring durchführen (level 1)" (di dalam E13)
E16. exclusiveGateway "Schufascore verfügbar?" (di dalam E13)
E17. exclusiveGateway (tanpa label) (di dalam E13)
E18. startEvent dengan messageEventDefinition "Scoringanfrage gestellt" (di dalam E13)
E19. endEvent "Scoringanfrage bearbeitet" (di dalam E13)
E20. task "Verzögerung melden" (di dalam E13)
E21. task "Scoring durchführen (level 2)" (di dalam E13)
E22. task "Schufascore senden" (di dalam E13)
E23. textAnnotation "inkl. ID für message queueing" (di dalam E13)

Hubungan:
R1. messageFlow dari E1 ke E10
R2. messageFlow dari E3 ke E1
R3. messageFlow dari E7 ke E1
R4. messageFlow dari E6 ke E18
R5. messageFlow dari E14 ke E12
R6. messageFlow dari E22 ke E5
R7. messageFlow dari E20 ke E4
R8. sequenceFlow dari E10 ke E6
R9. sequenceFlow dari E3 ke E5
R10. sequenceFlow dari E5 ke E9
R11. sequenceFlow dari E9 ke E7
R12. sequenceFlow dari E7 ke E11
R13. sequenceFlow dari E12 ke E9
R14. sequenceFlow dari E4 ke E3
R15. sequenceFlow dari E6 ke E8
R16. sequenceFlow dari E8 ke E4
R17. sequenceFlow dari E8 ke E12
R18. sequenceFlow dari E18 ke E15
R19. sequenceFlow dari E15 ke E16
R20. sequenceFlow dari E20 ke E21
R21. sequenceFlow dari E21 ke E22
R22. sequenceFlow dari E14 ke E17
R23. sequenceFlow dari E22 ke E17
R24. sequenceFlow dari E17 ke E19
R25. sequenceFlow dari E16 ke E14 "ja"
R26. sequenceFlow dari E16 ke E20 "nein"
R27. association dari E20 ke E23
