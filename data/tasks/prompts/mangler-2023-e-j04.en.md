Draw the following BPMN diagram in BPMN 2.0 XML. It has 27 elements and 32 relationships.
Title: E_j04

Elements:
E1. userTask "Update the status"
E2. textAnnotation "Assumption: The internship applicants registration should be checked"
E3. serviceTask "Checking applicants status updates"
E4. exclusiveGateway (no label)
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
E15. exclusiveGateway (no label)
E16. exclusiveGateway "Did the applicant accept an offer?"
E17. parallelGateway (no label)
E18. parallelGateway (no label)
E19. exclusiveGateway (no label)
E20. endEvent "End"
E21. startEvent "Internship application"
E22. serviceTask "Checking companies status updates"
E23. exclusiveGateway (no label)
E24. exclusiveGateway "Did the company update her/his status 3 times?"
E25. serviceTask "Report E-Government"
E26. textAnnotation "Assumption: The application can not be done if the applicant is not registered"
E27. userTask "Notify the company"

Relationships:
R1. sequenceFlow from E21 to E6
R2. sequenceFlow from E6 to E14
R3. sequenceFlow from E10 to E16
R4. sequenceFlow from E17 to E23
R5. sequenceFlow from E17 to E4
R6. sequenceFlow from E4 to E3
R7. sequenceFlow from E9 to E10
R8. sequenceFlow from E14 to E25 "No"
R9. sequenceFlow from E5 to E18
R10. sequenceFlow from E7 to E9
R11. sequenceFlow from E16 to E11
R12. sequenceFlow from E12 to E19
R13. sequenceFlow from E3 to E5
R14. sequenceFlow from E23 to E22
R15. sequenceFlow from E22 to E24
R16. sequenceFlow from E25 to E19
R17. sequenceFlow from E1 to E4
R18. sequenceFlow from E5 to E1 "no"
R19. sequenceFlow from E27 to E23
R20. sequenceFlow from E24 to E27 "no"
R21. sequenceFlow from E24 to E18
R22. sequenceFlow from E8 to E12
R23. sequenceFlow from E13 to E8
R24. sequenceFlow from E13 to E19 "No"
R25. sequenceFlow from E11 to E17
R26. sequenceFlow from E16 to E15 "No"
R27. sequenceFlow from E15 to E7
R28. sequenceFlow from E14 to E15
R29. sequenceFlow from E18 to E13
R30. sequenceFlow from E19 to E20
R31. association from E2 to E6
R32. association from E26 to E25
