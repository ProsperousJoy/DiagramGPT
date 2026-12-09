Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 32 elemen dan 35 hubungan.
Judul: G_g03

Elemen:
E1. group "Account Setup"
E2. group "Character Creation"
E3. manualTask "Select realm of your character"
E4. textAnnotation "Card number Expiring date CVC"
E5. manualTask "Enter credit card information"
E6. textAnnotation "Expansion release note is not necessary to finish this process / independent of this process"
E7. serviceTask "Check existence of battle.net account"
E8. serviceTask "Check WoW subscription"
E9. manualTask "Select payment method"
E10. manualTask "Log into game"
E11. manualTask "Select race of your character"
E12. manualTask "Enter character name"
E13. serviceTask "Check availablity of character name"
E14. serviceTask "Receive confirmation and character selfies"
E15. exclusiveGateway "battle.net account exists?"
E16. exclusiveGateway (tanpa label)
E17. exclusiveGateway "Subscription present?"
E18. exclusiveGateway "Payment Method?"
E19. exclusiveGateway (tanpa label)
E20. exclusiveGateway (tanpa label)
E21. parallelGateway (tanpa label)
E22. parallelGateway (tanpa label)
E23. exclusiveGateway "Character name available?"
E24. exclusiveGateway (tanpa label)
E25. startEvent "New WoW character wanted"
E26. endEvent "Character created"
E27. manualTask "Create new battle.net account"
E28. serviceTask "Receive email with confirmation link"
E29. manualTask "Confirm account information via email link"
E30. manualTask "Enter bank account information"
E31. manualTask "Select class of your character"
E32. textAnnotation "IBAN BIC"

Hubungan:
R1. sequenceFlow dari E7 ke E15
R2. sequenceFlow dari E16 ke E8
R3. sequenceFlow dari E8 ke E17
R4. sequenceFlow dari E9 ke E18
R5. sequenceFlow dari E10 ke E21
R6. sequenceFlow dari E21 ke E3
R7. sequenceFlow dari E21 ke E11
R8. sequenceFlow dari E21 ke E31
R9. sequenceFlow dari E3 ke E22
R10. sequenceFlow dari E11 ke E22
R11. sequenceFlow dari E31 ke E22
R12. sequenceFlow dari E22 ke E24
R13. sequenceFlow dari E12 ke E13
R14. sequenceFlow dari E27 ke E28
R15. sequenceFlow dari E15 ke E27 "no"
R16. sequenceFlow dari E28 ke E29
R17. sequenceFlow dari E17 ke E9 "no"
R18. sequenceFlow dari E18 ke E5 "Credit Card"
R19. sequenceFlow dari E19 ke E20
R20. sequenceFlow dari E20 ke E10
R21. sequenceFlow dari E5 ke E19
R22. sequenceFlow dari E13 ke E23
R23. sequenceFlow dari E15 ke E16 "yes"
R24. sequenceFlow dari E29 ke E16
R25. sequenceFlow dari E25 ke E7
R26. sequenceFlow dari E30 ke E19
R27. sequenceFlow dari E17 ke E20 "yes"
R28. sequenceFlow dari E24 ke E12
R29. sequenceFlow dari E23 ke E24 "no"
R30. sequenceFlow dari E23 ke E14 "yes"
R31. sequenceFlow dari E18 ke E30 "Bank account"
R32. sequenceFlow dari E14 ke E26
R33. association dari E30 ke E32
R34. association dari E5 ke E4
R35. association dari E26 ke E6
