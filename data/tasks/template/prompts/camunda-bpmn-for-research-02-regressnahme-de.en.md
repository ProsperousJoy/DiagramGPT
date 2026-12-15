Draw the following BPMN diagram in BPMN 2.0 XML. It has 21 elements and 20 relationships.
Title: 02-Regressnahme-de

Elements:
E1. participant "Regressnahme Sachbearbeiter"
E2. task "Widerspruch prüfen" (inside E1)
E3. task "Vorgang schließen" (inside E1)
E4. exclusiveGateway "Gerechtfertigt?" (inside E1)
E5. intermediateCatchEvent with messageEventDefinition "Widerspruch erhalten" (inside E1)
E6. endEvent "Vorgang geschlossen" (inside E1)
E7. task "Fall prüfen" (inside E1)
E8. task "Zahlungsaufforderung an VN schicken" (inside E1)
E9. task "Vorgang auf Wiedervorlage setzen" (inside E1)
E10. task "Vorgang an Inkasso-Dienstleister geben" (inside E1)
E11. exclusiveGateway "Regress möglich?" (inside E1)
E12. eventBasedGateway (no label) (inside E1)
E13. startEvent with messageEventDefinition "Regressverdacht gemeldet" (inside E1)
E14. intermediateCatchEvent with timerEventDefinition "Wiedervorlage fällig" (inside E1)
E15. endEvent "Vorgang offen" (inside E1)
E16. task "Vorgang schließen" (inside E1)
E17. task "Geldeingang verbuchen" (inside E1)
E18. task "Vorgang schließen" (inside E1)
E19. endEvent "Vorgang geschlossen" (inside E1)
E20. intermediateCatchEvent with messageEventDefinition "Geld eingegangen" (inside E1)
E21. endEvent "Vorgang geschlossen" (inside E1)

Relationships:
R1. sequenceFlow from E13 to E7
R2. sequenceFlow from E7 to E11
R3. sequenceFlow from E11 to E8 "Ja"
R4. sequenceFlow from E11 to E16 "Nein"
R5. sequenceFlow from E16 to E19
R6. sequenceFlow from E8 to E9
R7. sequenceFlow from E9 to E12
R8. sequenceFlow from E12 to E5
R9. sequenceFlow from E5 to E2
R10. sequenceFlow from E2 to E4
R11. sequenceFlow from E4 to E3 "Ja"
R12. sequenceFlow from E3 to E6
R13. sequenceFlow from E12 to E14
R14. sequenceFlow from E14 to E10
R15. sequenceFlow from E4 to E10 "Nein"
R16. sequenceFlow from E10 to E15
R17. sequenceFlow from E12 to E20
R18. sequenceFlow from E20 to E17
R19. sequenceFlow from E17 to E18
R20. sequenceFlow from E18 to E21
