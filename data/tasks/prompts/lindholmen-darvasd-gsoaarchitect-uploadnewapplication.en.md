Draw the following UML diagram in UML XMI. It has 19 elements and 19 relationships.
Title: UploadNewApplication

Elements:
E1. Activity "AppStore"
E2. OpaqueAction "Start binary uploading" (inside E1)
E3. InitialNode "InitialNode1" (inside E1)
E4. DecisionNode "DecisionNode1" (inside E1)
E5. OpaqueAction "Close upload with errors" (inside E1)
E6. OpaqueAction "Unverified Application uploaded" (inside E1)
E7. OpaqueAction "Start metadata uploading" (inside E1)
E8. DecisionNode "DecisionNode2" (inside E1)
E9. OpaqueAction "ApplicationMetadata Uploaded" (inside E1)
E10. OpaqueAction "Create Application" (inside E1)
E11. CreateObjectAction "Application entity" (inside E1)
E12. ForkNode "ForkNode2" (inside E1)
E13. CreateObjectAction "ApplicationMetadata" (inside E1)
E14. JoinNode "JoinNode2" (inside E1)
E15. CreateObjectAction "ApplicationVersion" (inside E1)
E16. OpaqueAction "Close upload with success" (inside E1)
E17. ActivityFinalNode "ActivityFinalNode1" (inside E1)
E18. ActivityFinalNode "ActivityFinalNode2" (inside E1)
E19. ActivityParameterNode "Upload Application" (inside E1)

Relationships:
R1. ControlFlow from E2 to E4 "upl_con"
R2. ControlFlow from E4 to E6 "[upload successful]"
R3. ControlFlow from E4 to E5 "[upload failed]"
R4. ControlFlow from E8 to E5 "[metadata upload failed]"
R5. ControlFlow from E8 to E9 "[metadata upload successful]"
R6. ControlFlow from E3 to E10 "c1"
R7. ControlFlow from E19 to E10 "c2"
R8. ControlFlow from E10 to E11 "create"
R9. ControlFlow from E7 to E8 "um1"
R10. ControlFlow from E10 to E12 "i9n1"
R11. ControlFlow from E12 to E2 "o1"
R12. ControlFlow from E12 to E7 "o2"
R13. ControlFlow from E9 to E13 "create"
R14. ControlFlow from E9 to E14 "jn1"
R15. ControlFlow from E6 to E14 "jn2"
R16. ControlFlow from E6 to E15 "create"
R17. ControlFlow from E14 to E16 "succlose"
R18. ControlFlow from E5 to E17 "fin1"
R19. ControlFlow from E16 to E18 "fin2"
