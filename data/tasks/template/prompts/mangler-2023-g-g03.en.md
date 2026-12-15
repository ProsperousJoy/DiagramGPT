Draw the following BPMN diagram in BPMN 2.0 XML. It has 32 elements and 35 relationships.
Title: G_g03

Elements:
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
E16. exclusiveGateway (no label)
E17. exclusiveGateway "Subscription present?"
E18. exclusiveGateway "Payment Method?"
E19. exclusiveGateway (no label)
E20. exclusiveGateway (no label)
E21. parallelGateway (no label)
E22. parallelGateway (no label)
E23. exclusiveGateway "Character name available?"
E24. exclusiveGateway (no label)
E25. startEvent "New WoW character wanted"
E26. endEvent "Character created"
E27. manualTask "Create new battle.net account"
E28. serviceTask "Receive email with confirmation link"
E29. manualTask "Confirm account information via email link"
E30. manualTask "Enter bank account information"
E31. manualTask "Select class of your character"
E32. textAnnotation "IBAN BIC"

Relationships:
R1. sequenceFlow from E7 to E15
R2. sequenceFlow from E16 to E8
R3. sequenceFlow from E8 to E17
R4. sequenceFlow from E9 to E18
R5. sequenceFlow from E10 to E21
R6. sequenceFlow from E21 to E3
R7. sequenceFlow from E21 to E11
R8. sequenceFlow from E21 to E31
R9. sequenceFlow from E3 to E22
R10. sequenceFlow from E11 to E22
R11. sequenceFlow from E31 to E22
R12. sequenceFlow from E22 to E24
R13. sequenceFlow from E12 to E13
R14. sequenceFlow from E27 to E28
R15. sequenceFlow from E15 to E27 "no"
R16. sequenceFlow from E28 to E29
R17. sequenceFlow from E17 to E9 "no"
R18. sequenceFlow from E18 to E5 "Credit Card"
R19. sequenceFlow from E19 to E20
R20. sequenceFlow from E20 to E10
R21. sequenceFlow from E5 to E19
R22. sequenceFlow from E13 to E23
R23. sequenceFlow from E15 to E16 "yes"
R24. sequenceFlow from E29 to E16
R25. sequenceFlow from E25 to E7
R26. sequenceFlow from E30 to E19
R27. sequenceFlow from E17 to E20 "yes"
R28. sequenceFlow from E24 to E12
R29. sequenceFlow from E23 to E24 "no"
R30. sequenceFlow from E23 to E14 "yes"
R31. sequenceFlow from E18 to E30 "Bank account"
R32. sequenceFlow from E14 to E26
R33. association from E30 to E32
R34. association from E5 to E4
R35. association from E26 to E6
