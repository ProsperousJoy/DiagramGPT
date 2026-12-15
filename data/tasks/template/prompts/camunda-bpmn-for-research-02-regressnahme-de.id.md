Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 21 elemen dan 20 hubungan.
Judul: 02-Regressnahme-de

Elemen:
E1. participant "Regressnahme Sachbearbeiter"
E2. task "Widerspruch prüfen" (di dalam E1)
E3. task "Vorgang schließen" (di dalam E1)
E4. exclusiveGateway "Gerechtfertigt?" (di dalam E1)
E5. intermediateCatchEvent dengan messageEventDefinition "Widerspruch erhalten" (di dalam E1)
E6. endEvent "Vorgang geschlossen" (di dalam E1)
E7. task "Fall prüfen" (di dalam E1)
E8. task "Zahlungsaufforderung an VN schicken" (di dalam E1)
E9. task "Vorgang auf Wiedervorlage setzen" (di dalam E1)
E10. task "Vorgang an Inkasso-Dienstleister geben" (di dalam E1)
E11. exclusiveGateway "Regress möglich?" (di dalam E1)
E12. eventBasedGateway (tanpa label) (di dalam E1)
E13. startEvent dengan messageEventDefinition "Regressverdacht gemeldet" (di dalam E1)
E14. intermediateCatchEvent dengan timerEventDefinition "Wiedervorlage fällig" (di dalam E1)
E15. endEvent "Vorgang offen" (di dalam E1)
E16. task "Vorgang schließen" (di dalam E1)
E17. task "Geldeingang verbuchen" (di dalam E1)
E18. task "Vorgang schließen" (di dalam E1)
E19. endEvent "Vorgang geschlossen" (di dalam E1)
E20. intermediateCatchEvent dengan messageEventDefinition "Geld eingegangen" (di dalam E1)
E21. endEvent "Vorgang geschlossen" (di dalam E1)

Hubungan:
R1. sequenceFlow dari E13 ke E7
R2. sequenceFlow dari E7 ke E11
R3. sequenceFlow dari E11 ke E8 "Ja"
R4. sequenceFlow dari E11 ke E16 "Nein"
R5. sequenceFlow dari E16 ke E19
R6. sequenceFlow dari E8 ke E9
R7. sequenceFlow dari E9 ke E12
R8. sequenceFlow dari E12 ke E5
R9. sequenceFlow dari E5 ke E2
R10. sequenceFlow dari E2 ke E4
R11. sequenceFlow dari E4 ke E3 "Ja"
R12. sequenceFlow dari E3 ke E6
R13. sequenceFlow dari E12 ke E14
R14. sequenceFlow dari E14 ke E10
R15. sequenceFlow dari E4 ke E10 "Nein"
R16. sequenceFlow dari E10 ke E15
R17. sequenceFlow dari E12 ke E20
R18. sequenceFlow dari E20 ke E17
R19. sequenceFlow dari E17 ke E18
R20. sequenceFlow dari E18 ke E21
