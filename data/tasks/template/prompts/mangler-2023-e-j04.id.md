Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 27 elemen dan 32 hubungan.
Judul: E_j04

Elemen:
E1. userTask "Update the status"
E2. textAnnotation "Assumption: The internship applicants registration should be checked"
E3. serviceTask "Checking applicants status updates"
E4. exclusiveGateway (tanpa label)
E5. exclusiveGateway "Did the applicant update her/his status at least 3 times in last week?"
E6. serviceTask "Check registration"
E7. userTask "Enter desired topic and amount of money."
E8. userTask "Enter all friends twitter accounts"
E9. userTask "Enter experiences and hobbies."
E10. serviceTask "Offers arrival"
E11. serviceTask "Invalid other offers"
E12. sendTask "Tweets will be sent"
E13. exclusiveGateway "Does the applicant want to recommend it to her/his friends?"
E14. exclusiveGateway "Is Registered?"
E15. exclusiveGateway (tanpa label)
E16. exclusiveGateway "Did the applicant accept an offer?"
E17. parallelGateway (tanpa label)
E18. parallelGateway (tanpa label)
E19. exclusiveGateway (tanpa label)
E20. endEvent "End"
E21. startEvent "Internship application"
E22. serviceTask "Checking companies status updates"
E23. exclusiveGateway (tanpa label)
E24. exclusiveGateway "Did the company update her/his status 3 times?"
E25. serviceTask "Report E-Government"
E26. textAnnotation "Assumption: The application can not be done if the applicant is not registered"
E27. userTask "Notify the company"

Hubungan:
R1. sequenceFlow dari E21 ke E6
R2. sequenceFlow dari E6 ke E14
R3. sequenceFlow dari E10 ke E16
R4. sequenceFlow dari E17 ke E23
R5. sequenceFlow dari E17 ke E4
R6. sequenceFlow dari E4 ke E3
R7. sequenceFlow dari E9 ke E10
R8. sequenceFlow dari E14 ke E25 "No"
R9. sequenceFlow dari E5 ke E18
R10. sequenceFlow dari E7 ke E9
R11. sequenceFlow dari E16 ke E11
R12. sequenceFlow dari E12 ke E19
R13. sequenceFlow dari E3 ke E5
R14. sequenceFlow dari E23 ke E22
R15. sequenceFlow dari E22 ke E24
R16. sequenceFlow dari E25 ke E19
R17. sequenceFlow dari E1 ke E4
R18. sequenceFlow dari E5 ke E1 "no"
R19. sequenceFlow dari E27 ke E23
R20. sequenceFlow dari E24 ke E27 "no"
R21. sequenceFlow dari E24 ke E18
R22. sequenceFlow dari E8 ke E12
R23. sequenceFlow dari E13 ke E8
R24. sequenceFlow dari E13 ke E19 "No"
R25. sequenceFlow dari E11 ke E17
R26. sequenceFlow dari E16 ke E15 "No"
R27. sequenceFlow dari E15 ke E7
R28. sequenceFlow dari E14 ke E15
R29. sequenceFlow dari E18 ke E13
R30. sequenceFlow dari E19 ke E20
R31. association dari E2 ke E6
R32. association dari E26 ke E25
