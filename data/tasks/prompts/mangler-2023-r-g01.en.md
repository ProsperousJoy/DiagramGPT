Draw the following BPMN diagram in BPMN 2.0 XML. It has 36 elements and 44 relationships.
Title: R_g01

Elements:
E1. textAnnotation "The process is initiated when a hardware issue of a device is detected. To be able to get services, the user needs to have an account. If a user is new, he/she creates an account at the first step. Then, he/she logs in to the system with the provided credentials during the account creation process. If the login was not successful, the user is asked to re-enter the correct credentials until the login is successful. When the user is logged into the system, he/she should enter the model of his/her Smartphone to proceed with the next step. Then, the user is asked to select the type of hardware issue from a drop-down list box. Based on the selected issue, the system prepares and lists the required materials and tools for the reparation process. At the same time, the system offers some ordering options for the listed materials and tools to the user. In this stage, the user has two options. The first option is to skip this process if the user already has all the listed requirements and there is no need to get them through the system. The second option is taken when the user has none or part of the listed tools and materials. In this case, the user could get second-hand tools and materials at a reasonable price from his/her friends existing in his/her contact list within the system and in case of unavailability purchase the rest of them from the offered options by the system. At the next step, the reparation instructions are automatically displayed to the user by the system and the user repair the device accordingly. It is important to mention that Manual has been selected as the type of this task since the user does the reparation task by hand without any interaction with the system. After reparation, if the reparation task was successful, the user could write a review and/or upload a video taken from the reparation steps, or totally skip these two tasks. On the other hand, if the issue was not fixed, the user needs to take or send the device to an expert."
E2. userTask "Contact friends"
E3. userTask "Get second-hand tools and materials from friends"
E4. userTask "purchase online"
E5. userTask "Write review"
E6. userTask "Upload video of reparation steps"
E7. serviceTask "List required materials"
E8. userTask "Create account"
E9. exclusiveGateway "Have intention to get second-hand items?"
E10. exclusiveGateway (no label)
E11. exclusiveGateway "Have intention to purchase new items?"
E12. exclusiveGateway (no label)
E13. exclusiveGateway "Have intention to write a review?"
E14. exclusiveGateway (no label)
E15. exclusiveGateway "Have intention to upload a video of repair steps?"
E16. exclusiveGateway (no label)
E17. userTask "Log into account"
E18. userTask "Select device model"
E19. userTask "Select type of hardware Issue"
E20. serviceTask "List required tools"
E21. serviceTask "Display repair instructions"
E22. manualTask "Repair device"
E23. exclusiveGateway "Have an account?"
E24. exclusiveGateway (no label)
E25. exclusiveGateway (no label)
E26. exclusiveGateway "Is login Successful?"
E27. parallelGateway (no label)
E28. parallelGateway (no label)
E29. exclusiveGateway "Have all required items?"
E30. exclusiveGateway (no label)
E31. exclusiveGateway "Is issue fixed?"
E32. exclusiveGateway (no label)
E33. startEvent "Hardware issue detected"
E34. endEvent "Hardware issue fixed"
E35. serviceTask "Offer ordering choices"
E36. manualTask "Send device to an expert"

Relationships:
R1. sequenceFlow from E27 to E7
R2. sequenceFlow from E27 to E20
R3. sequenceFlow from E27 to E35
R4. sequenceFlow from E7 to E28
R5. sequenceFlow from E20 to E28
R6. sequenceFlow from E35 to E28
R7. sequenceFlow from E18 to E19
R8. sequenceFlow from E19 to E27
R9. sequenceFlow from E21 to E22
R10. sequenceFlow from E22 to E31
R11. sequenceFlow from E36 to E32
R12. sequenceFlow from E32 to E34
R13. sequenceFlow from E30 to E21
R14. sequenceFlow from E5 to E14
R15. sequenceFlow from E14 to E15
R16. sequenceFlow from E6 to E16
R17. sequenceFlow from E15 to E16 "No"
R18. sequenceFlow from E15 to E6 "Yes"
R19. sequenceFlow from E13 to E5 "Yes"
R20. sequenceFlow from E13 to E14 "No"
R21. sequenceFlow from E16 to E32
R22. sequenceFlow from E25 to E17
R23. sequenceFlow from E17 to E26
R24. sequenceFlow from E26 to E18 "Yes"
R25. sequenceFlow from E26 to E25 "No"
R26. sequenceFlow from E24 to E25
R27. sequenceFlow from E3 to E10
R28. sequenceFlow from E11 to E4 "Yes"
R29. sequenceFlow from E4 to E12
R30. sequenceFlow from E9 to E10 "No"
R31. sequenceFlow from E11 to E12 "No"
R32. sequenceFlow from E8 to E24
R33. sequenceFlow from E33 to E23
R34. sequenceFlow from E23 to E8 "No"
R35. sequenceFlow from E23 to E24 "Yes"
R36. sequenceFlow from E29 to E9 "No"
R37. sequenceFlow from E12 to E30
R38. sequenceFlow from E31 to E36 "No"
R39. sequenceFlow from E31 to E13 "Yes"
R40. sequenceFlow from E9 to E2 "Yes"
R41. sequenceFlow from E29 to E30 "Yes"
R42. sequenceFlow from E2 to E3
R43. sequenceFlow from E10 to E11
R44. sequenceFlow from E28 to E29
