Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 42 elemen dan 30 hubungan.
Judul: API Guardrails

Elemen:
E1. BusinessObject "Architecture Standards"
E2. BusinessObject "Architecture Guardrails"
E3. BusinessObject "API Architecture Guardrails"
E4. Container "API Guardrails"
E5. BusinessActor "Interoperability Service Division (ISD)."
E6. BusinessRole "Platform Stewards"
E7. BusinessCollaboration "ESDC Interoperability Platform (EIP)"
E8. Value "Digital Standards"
E9. Value "API Value" (di dalam E4)
E10. BusinessRole "Business Architecture"
E11. Principle "API Design Principles" (di dalam E4)
E12. Principle "Principles Catalog"
E13. BusinessRole "Enterprise Architecture"
E14. BusinessRole "Application Architecture"
E15. BusinessActor "Chief Architect"
E16. Constraint "API Design Patterns" (di dalam E4)
E17. Constraint "Constraints and Assumptions (copy)"
E18. BusinessRole "Data Architecture"
E19. Requirement "Requirement Catalog"
E20. Requirement "API Security" (di dalam E4)
E21. BusinessRole "Technology Architecture"
E22. Requirement "High Level Reqirements" (di dalam E19)
E23. Requirement "API Encoding and Metadata" (di dalam E4)
E24. BusinessRole "Security Architecture"
E25. Requirement "Business Requirements" (di dalam E19)
E26. Requirement "API Documentation" (di dalam E4)
E27. Representation "API Guardrail Document Representation"
E28. Product "API Guardrail Specification"
E29. Requirement "Functional Requirement" (di dalam E19)
E30. Requirement "API Consumption" (di dalam E4)
E31. Requirement "Non - Functional Requirement" (di dalam E19)
E32. Product "Developer View"
E33. BusinessRole "Developer"
E34. Node "EA Repository"
E35. Requirement "API Lifecycle Management" (di dalam E4)
E36. Requirement "Security Requirement" (di dalam E19)
E37. Product "Operator View"
E38. BusinessRole "Operator"
E39. Requirement "API Performance Management" (di dalam E4)
E40. Requirement "Accessibility Requirement" (di dalam E19)
E41. Product "Executive View"
E42. Representation "ARC Presentation"

Hubungan:
R1. Specialization dari E2 ke E3
R2. Line dari E3 ke E4
R3. Association dari E1 ke E2
R4. Composition dari E12 ke E11
R5. Line dari E22 ke E4
R6. Composition dari E17 ke E16
R7. Line dari E10 ke E4
R8. Line dari E14 ke E4
R9. Line dari E18 ke E4
R10. Line dari E21 ke E4
R11. Line dari E24 ke E4
R12. Serving dari E6 ke E7
R13. Association dari E34 ke E28
R14. Association dari E34 ke E32
R15. Association dari E34 ke E37
R16. Association dari E34 ke E41
R17. Line dari E34 ke E4
R18. Access dengan accessType=Write dari E28 ke E27
R19. Serving dari E32 ke E33
R20. Serving dari E37 ke E38
R21. Access dengan accessType=Write dari E41 ke E42
R22. Assignment dari E5 ke E6
R23. Line dari E5 ke E4
R24. Composition dari E8 ke E9
R25. Specialization dari E13 ke E10
R26. Specialization dari E13 ke E14
R27. Specialization dari E13 ke E18
R28. Specialization dari E13 ke E21
R29. Specialization dari E13 ke E24
R30. Assignment dari E15 ke E13
