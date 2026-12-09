Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 42 elements and 30 relationships.
Title: API Guardrails

Elements:
E1. BusinessObject "Architecture Standards"
E2. BusinessObject "Architecture Guardrails"
E3. BusinessObject "API Architecture Guardrails"
E4. Container "API Guardrails"
E5. BusinessActor "Interoperability Service Division (ISD)."
E6. BusinessRole "Platform Stewards"
E7. BusinessCollaboration "ESDC Interoperability Platform (EIP)"
E8. Value "Digital Standards"
E9. Value "API Value" (inside E4)
E10. BusinessRole "Business Architecture"
E11. Principle "API Design Principles" (inside E4)
E12. Principle "Principles Catalog"
E13. BusinessRole "Enterprise Architecture"
E14. BusinessRole "Application Architecture"
E15. BusinessActor "Chief Architect"
E16. Constraint "API Design Patterns" (inside E4)
E17. Constraint "Constraints and Assumptions (copy)"
E18. BusinessRole "Data Architecture"
E19. Requirement "Requirement Catalog"
E20. Requirement "API Security" (inside E4)
E21. BusinessRole "Technology Architecture"
E22. Requirement "High Level Reqirements" (inside E19)
E23. Requirement "API Encoding and Metadata" (inside E4)
E24. BusinessRole "Security Architecture"
E25. Requirement "Business Requirements" (inside E19)
E26. Requirement "API Documentation" (inside E4)
E27. Representation "API Guardrail Document Representation"
E28. Product "API Guardrail Specification"
E29. Requirement "Functional Requirement" (inside E19)
E30. Requirement "API Consumption" (inside E4)
E31. Requirement "Non - Functional Requirement" (inside E19)
E32. Product "Developer View"
E33. BusinessRole "Developer"
E34. Node "EA Repository"
E35. Requirement "API Lifecycle Management" (inside E4)
E36. Requirement "Security Requirement" (inside E19)
E37. Product "Operator View"
E38. BusinessRole "Operator"
E39. Requirement "API Performance Management" (inside E4)
E40. Requirement "Accessibility Requirement" (inside E19)
E41. Product "Executive View"
E42. Representation "ARC Presentation"

Relationships:
R1. Specialization from E2 to E3
R2. Line from E3 to E4
R3. Association from E1 to E2
R4. Composition from E12 to E11
R5. Line from E22 to E4
R6. Composition from E17 to E16
R7. Line from E10 to E4
R8. Line from E14 to E4
R9. Line from E18 to E4
R10. Line from E21 to E4
R11. Line from E24 to E4
R12. Serving from E6 to E7
R13. Association from E34 to E28
R14. Association from E34 to E32
R15. Association from E34 to E37
R16. Association from E34 to E41
R17. Line from E34 to E4
R18. Access with accessType=Write from E28 to E27
R19. Serving from E32 to E33
R20. Serving from E37 to E38
R21. Access with accessType=Write from E41 to E42
R22. Assignment from E5 to E6
R23. Line from E5 to E4
R24. Composition from E8 to E9
R25. Specialization from E13 to E10
R26. Specialization from E13 to E14
R27. Specialization from E13 to E18
R28. Specialization from E13 to E21
R29. Specialization from E13 to E24
R30. Assignment from E15 to E13
