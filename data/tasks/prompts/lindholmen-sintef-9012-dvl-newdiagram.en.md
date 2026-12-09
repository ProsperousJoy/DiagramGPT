Draw the following UML diagram in UML XMI. It has 30 elements and 14 relationships.
Title: NewDiagram

Elements:
E1. Class "Engine"
E2. Interface "IFeatureConfig"
E3. Operation "isConfigurable" (inside E2)
E4. Operation "configure" (inside E2)
E5. Operation "isConfigured" (inside E2)
E6. Class "LaurinFeature"
E7. Operation "doConfiguration" (inside E6)
E8. Interface "IEngine"
E9. Operation "run" (inside E8)
E10. Class "BackingSensor"
E11. Interface "IBackingSensorAPI"
E12. Operation "hasBackingSensor" (inside E11)
E13. Operation "isLaurinCar" (inside E11)
E14. Operation "enableBackingSensor" (inside E11)
E15. Class "BackingSensorUMLAPI"
E16. Package "UML"
E17. Class "Model" (inside E16)
E18. Class "ParkAissist"
E19. Interface "IParkAssistAPI"
E20. Operation "isLaurinCar" (inside E19)
E21. Operation "hasParkAssist" (inside E19)
E22. Operation "enableParkAssist" (inside E19)
E23. Operation "hasBackingSensort" (inside E19)
E24. Class "ParkAssitUMLAPI"
E25. Class "Utilities"
E26. Operation "createClass" (inside E25)
E27. Operation "createProperty" (inside E25)
E28. Operation "findClassIn" (inside E25)
E29. Operation "findBasePackage" (inside E25)
E30. Operation "findLaurinClass" (inside E25)

Relationships:
R1. Association from E1 to E2
R2. InterfaceRealization from E1 to E8
R3. InterfaceRealization from E6 to E2
R4. Generalization from E10 to E6
R5. InterfaceRealization from E15 to E11
R6. Association from E10 to E11 "api"
R7. Generalization from E18 to E6
R8. Association from E18 to E19 "api"
R9. InterfaceRealization from E24 to E19
R10. Usage from E15 to E25 "calls"
R11. Usage from E24 to E25 "calls"
R12. Association from E24 to E17 "model"
R13. Association from E15 to E17 "model"
R14. Usage from E25 to E17 "modifies"
