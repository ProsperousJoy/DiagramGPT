Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 36 elemen dan 44 hubungan.
Judul: R_g01

Elemen:
E1. textAnnotation "The process is initiated when a hardware issue of a device is detected. To be able to get services, the user needs to have an account. If a user is new, he/she creates an account at the first step. Then, he/she logs in to the system with the provided credentials during the account creation process. If the login was not successful, the user is asked to re-enter the correct credentials until the login is successful. When the user is logged into the system, he/she should enter the model of his/her Smartphone to proceed with the next step. Then, the user is asked to select the type of hardware issue from a drop-down list box. Based on the selected issue, the system prepares and lists the required materials and tools for the reparation process. At the same time, the system offers some ordering options for the listed materials and tools to the user. In this stage, the user has two options. The first option is to skip this process if the user already has all the listed requirements and there is no need to get them through the system. The second option is taken when the user has none or part of the listed tools and materials. In this case, the user could get second-hand tools and materials at a reasonable price from his/her friends existing in his/her contact list within the system and in case of unavailability purchase the rest of them from the offered options by the system. At the next step, the reparation instructions are automatically displayed to the user by the system and the user repair the device accordingly. It is important to mention that Manual has been selected as the type of this task since the user does the reparation task by hand without any interaction with the system. After reparation, if the reparation task was successful, the user could write a review and/or upload a video taken from the reparation steps, or totally skip these two tasks. On the other hand, if the issue was not fixed, the user needs to take or send the device to an expert."
E2. userTask "Contact friends"
E3. userTask "Get second-hand tools and materials from friends"
E4. userTask "purchase online"
E5. userTask "Write review"
E6. userTask "Upload video of reparation steps"
E7. serviceTask "List required materials"
E8. userTask "Create account"
E9. exclusiveGateway "Have intention to get second-hand items?"
E10. exclusiveGateway (tanpa label)
E11. exclusiveGateway "Have intention to purchase new items?"
E12. exclusiveGateway (tanpa label)
E13. exclusiveGateway "Have intention to write a review?"
E14. exclusiveGateway (tanpa label)
E15. exclusiveGateway "Have intention to upload a video of repair steps?"
E16. exclusiveGateway (tanpa label)
E17. userTask "Log into account"
E18. userTask "Select device model"
E19. userTask "Select type of hardware Issue"
E20. serviceTask "List required tools"
E21. serviceTask "Display repair instructions"
E22. manualTask "Repair device"
E23. exclusiveGateway "Have an account?"
E24. exclusiveGateway (tanpa label)
E25. exclusiveGateway (tanpa label)
E26. exclusiveGateway "Is login Successful?"
E27. parallelGateway (tanpa label)
E28. parallelGateway (tanpa label)
E29. exclusiveGateway "Have all required items?"
E30. exclusiveGateway (tanpa label)
E31. exclusiveGateway "Is issue fixed?"
E32. exclusiveGateway (tanpa label)
E33. startEvent "Hardware issue detected"
E34. endEvent "Hardware issue fixed"
E35. serviceTask "Offer ordering choices"
E36. manualTask "Send device to an expert"

Hubungan:
R1. sequenceFlow dari E27 ke E7
R2. sequenceFlow dari E27 ke E20
R3. sequenceFlow dari E27 ke E35
R4. sequenceFlow dari E7 ke E28
R5. sequenceFlow dari E20 ke E28
R6. sequenceFlow dari E35 ke E28
R7. sequenceFlow dari E18 ke E19
R8. sequenceFlow dari E19 ke E27
R9. sequenceFlow dari E21 ke E22
R10. sequenceFlow dari E22 ke E31
R11. sequenceFlow dari E36 ke E32
R12. sequenceFlow dari E32 ke E34
R13. sequenceFlow dari E30 ke E21
R14. sequenceFlow dari E5 ke E14
R15. sequenceFlow dari E14 ke E15
R16. sequenceFlow dari E6 ke E16
R17. sequenceFlow dari E15 ke E16 "No"
R18. sequenceFlow dari E15 ke E6 "Yes"
R19. sequenceFlow dari E13 ke E5 "Yes"
R20. sequenceFlow dari E13 ke E14 "No"
R21. sequenceFlow dari E16 ke E32
R22. sequenceFlow dari E25 ke E17
R23. sequenceFlow dari E17 ke E26
R24. sequenceFlow dari E26 ke E18 "Yes"
R25. sequenceFlow dari E26 ke E25 "No"
R26. sequenceFlow dari E24 ke E25
R27. sequenceFlow dari E3 ke E10
R28. sequenceFlow dari E11 ke E4 "Yes"
R29. sequenceFlow dari E4 ke E12
R30. sequenceFlow dari E9 ke E10 "No"
R31. sequenceFlow dari E11 ke E12 "No"
R32. sequenceFlow dari E8 ke E24
R33. sequenceFlow dari E33 ke E23
R34. sequenceFlow dari E23 ke E8 "No"
R35. sequenceFlow dari E23 ke E24 "Yes"
R36. sequenceFlow dari E29 ke E9 "No"
R37. sequenceFlow dari E12 ke E30
R38. sequenceFlow dari E31 ke E36 "No"
R39. sequenceFlow dari E31 ke E13 "Yes"
R40. sequenceFlow dari E9 ke E2 "Yes"
R41. sequenceFlow dari E29 ke E30 "Yes"
R42. sequenceFlow dari E2 ke E3
R43. sequenceFlow dari E10 ke E11
R44. sequenceFlow dari E28 ke E29
