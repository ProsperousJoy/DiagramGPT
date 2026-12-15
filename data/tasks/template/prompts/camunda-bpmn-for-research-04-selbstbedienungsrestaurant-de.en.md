Draw the following BPMN diagram in BPMN 2.0 XML. It has 34 elements and 39 relationships.
Title: 04-Selbstbedienungsrestaurant-de

Elements:
E1. participant "Gast Nahrungsaufnahme"
E2. task "Restaurant betreten" (inside E1)
E3. task "Gericht auswählen" (inside E1)
E4. task "Bestellung aufgeben" (inside E1)
E5. task "Betrag bezahlen" (inside E1)
E6. task "Pieper entgegen-nehmen" (inside E1)
E7. task "Essen abholen" (inside E1)
E8. task "Mahlzeit verzehren" (inside E1)
E9. startEvent with conditionalEventDefinition "Hunger festgestellt" (inside E1)
E10. intermediateCatchEvent with conditionalEventDefinition "an der Reihe" (inside E1)
E11. intermediateCatchEvent with messageEventDefinition "Essen abholbereit" (inside E1)
E12. endEvent "Hunger gestillt" (inside E1)
E13. participant "Angestellter Bestellungsbearbeitung"
E14. task "Essen übergeben" (inside E13)
E15. intermediateCatchEvent with messageEventDefinition "Kunde erscheint" (inside E13)
E16. endEvent "Bestellung bearbeitet" (inside E13)
E17. task "Bestellung eingeben" (inside E13)
E18. task "Geld kassieren" (inside E13)
E19. task "Pieper einstellen" (inside E13)
E20. task "Pieper übergeben" (inside E13)
E21. task "Koch informieren" (inside E13)
E22. task "Pieper auslösen" (inside E13)
E23. eventBasedGateway (no label) (inside E13)
E24. startEvent with messageEventDefinition "Bestellung erhalten" (inside E13)
E25. intermediateCatchEvent with messageEventDefinition "Essen fertig" (inside E13)
E26. task "Kunden ausrufen" (inside E13)
E27. intermediateCatchEvent with timerEventDefinition "5 Minuten" (inside E13)
E28. textAnnotation "Kassensystem" (inside E13)
E29. participant "Koch Mahlzeitzubereitung"
E30. task "Mahlzeit zubereiten" (inside E29)
E31. task "Essen in Durchreiche stellen" (inside E29)
E32. task "Angestellten informieren" (inside E29)
E33. startEvent with messageEventDefinition "Mahlzeit zuzubereiten" (inside E29)
E34. endEvent "Mahlzeit zubereitet" (inside E29)

Relationships:
R1. messageFlow from E4 to E24
R2. messageFlow from E18 to E5
R3. messageFlow from E5 to E18
R4. messageFlow from E20 to E6
R5. messageFlow from E22 to E11
R6. messageFlow from E7 to E15
R7. messageFlow from E14 to E7
R8. messageFlow from E21 to E33
R9. messageFlow from E32 to E25
R10. messageFlow from E26 to E1
R11. sequenceFlow from E9 to E2
R12. sequenceFlow from E2 to E3
R13. sequenceFlow from E3 to E10
R14. sequenceFlow from E10 to E4
R15. sequenceFlow from E4 to E5
R16. sequenceFlow from E5 to E6
R17. sequenceFlow from E6 to E11
R18. sequenceFlow from E11 to E7
R19. sequenceFlow from E7 to E8
R20. sequenceFlow from E8 to E12
R21. sequenceFlow from E24 to E17
R22. sequenceFlow from E17 to E18
R23. sequenceFlow from E18 to E19
R24. sequenceFlow from E19 to E20
R25. sequenceFlow from E20 to E21
R26. sequenceFlow from E21 to E25
R27. sequenceFlow from E25 to E22
R28. sequenceFlow from E22 to E23
R29. sequenceFlow from E23 to E15
R30. sequenceFlow from E15 to E14
R31. sequenceFlow from E14 to E16
R32. sequenceFlow from E23 to E27
R33. sequenceFlow from E27 to E26
R34. sequenceFlow from E26 to E23
R35. association from E17 to E28
R36. sequenceFlow from E33 to E30
R37. sequenceFlow from E30 to E31
R38. sequenceFlow from E31 to E32
R39. sequenceFlow from E32 to E34
