Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 19 elemen dan 19 hubungan.
Judul: UploadNewApplication

Elemen:
E1. Activity "AppStore"
E2. OpaqueAction "Start binary uploading" (di dalam E1)
E3. InitialNode "InitialNode1" (di dalam E1)
E4. DecisionNode "DecisionNode1" (di dalam E1)
E5. OpaqueAction "Close upload with errors" (di dalam E1)
E6. OpaqueAction "Unverified Application uploaded" (di dalam E1)
E7. OpaqueAction "Start metadata uploading" (di dalam E1)
E8. DecisionNode "DecisionNode2" (di dalam E1)
E9. OpaqueAction "ApplicationMetadata Uploaded" (di dalam E1)
E10. OpaqueAction "Create Application" (di dalam E1)
E11. CreateObjectAction "Application entity" (di dalam E1)
E12. ForkNode "ForkNode2" (di dalam E1)
E13. CreateObjectAction "ApplicationMetadata" (di dalam E1)
E14. JoinNode "JoinNode2" (di dalam E1)
E15. CreateObjectAction "ApplicationVersion" (di dalam E1)
E16. OpaqueAction "Close upload with success" (di dalam E1)
E17. ActivityFinalNode "ActivityFinalNode1" (di dalam E1)
E18. ActivityFinalNode "ActivityFinalNode2" (di dalam E1)
E19. ActivityParameterNode "Upload Application" (di dalam E1)

Hubungan:
R1. ControlFlow dari E2 ke E4 "upl_con"
R2. ControlFlow dari E4 ke E6 "[upload successful]"
R3. ControlFlow dari E4 ke E5 "[upload failed]"
R4. ControlFlow dari E8 ke E5 "[metadata upload failed]"
R5. ControlFlow dari E8 ke E9 "[metadata upload successful]"
R6. ControlFlow dari E3 ke E10 "c1"
R7. ControlFlow dari E19 ke E10 "c2"
R8. ControlFlow dari E10 ke E11 "create"
R9. ControlFlow dari E7 ke E8 "um1"
R10. ControlFlow dari E10 ke E12 "i9n1"
R11. ControlFlow dari E12 ke E2 "o1"
R12. ControlFlow dari E12 ke E7 "o2"
R13. ControlFlow dari E9 ke E13 "create"
R14. ControlFlow dari E9 ke E14 "jn1"
R15. ControlFlow dari E6 ke E14 "jn2"
R16. ControlFlow dari E6 ke E15 "create"
R17. ControlFlow dari E14 ke E16 "succlose"
R18. ControlFlow dari E5 ke E17 "fin1"
R19. ControlFlow dari E16 ke E18 "fin2"
