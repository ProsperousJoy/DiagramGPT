Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 49 elemen dan 20 hubungan.
Judul: ESDC EARB EA Assessment (TARGET)

Elemen:
E1. Label "ESDC EARB EA Assessment Process (TARGET State)"
E2. Label "DRAFT"
E3. Label "Diagram Audience: EA Team (SAS, ESA, IA) Diagram Purpose: For discussion purposes only (e.g. HOW EARB should be lead by SA)"
E4. Label "v0.1.20210924"
E5. BusinessService "[ESDC-EA] Provide EA Assessment <<ESDC EARB>>"
E6. BusinessInteraction "Facilitated EA Assessment Review & Meeting" (di dalam E5)
E7. BusinessCollaboration "Business-Focussed Review" (di dalam E5)
E8. BusinessEvent "EA Requests EA Assessment"
E9. OrJunction "Junction" (di dalam E5)
E10. BusinessCollaboration "EA Assessment Peer Review By Domains" (di dalam E5)
E11. BusinessProcess "Pre-Brief Review of EA Assessment" (di dalam E5)
E12. SystemSoftware "ESDC EA Repository"
E13. BusinessProcess "Draft EA Recommendation, Assessment" (di dalam E5)
E14. BusinessProcess "Finalize EA Assessment" (di dalam E5)
E15. Artifact "ESDC Initiative EA Assessment, EARB Deck" (di dalam E12)
E16. BusinessCollaboration "EA Assessment Review Team"
E17. BusinessCollaboration "EARB Co-Chairs"
E18. Assessment "ESDC EA Assessment Slide (Score, Icons)"
E19. Principle "ESDC EA Assessment Criteria"
E20. BusinessRole "(Lead) EA Assessor" (di dalam E16)
E21. BusinessRole "Business Architect Assessor" (di dalam E16)
E22. BusinessRole "Data Architect Assessor" (di dalam E16)
E23. BusinessRole "ESDC CIO" (di dalam E17)
E24. BusinessRole "Sr.ADM ISSD" (di dalam E17)
E25. Principle "GC EA Framework Review Criteria" (di dalam E19)
E26. Principle "ESDC EA Principles" (di dalam E19)
E27. Principle "BDM Architecture Principles" (di dalam E19)
E28. BusinessRole "Technology Architect Assessor" (di dalam E16)
E29. BusinessRole "Applicaiton Architect Assessor" (di dalam E16)
E30. BusinessRole "Security Architect Assessor" (di dalam E16)
E31. Grouping "ESDC 2020-2023 Departmental Information Technology (IT) Plan (PARTIAL)"
E32. Grouping "Digital Operations Strategic Plan - Strategic Actions (PARTIAL)" (di dalam E31)
E33. Grouping "Digital Operations Strategic Plan - Modernization Priorities (PARTIAL)" (di dalam E31)
E34. ValueStream "Good governance" (di dalam E33)
E35. ValueStream "Digitally enabled delivery" (di dalam E33)
E36. CourseOfAction "Early alignment and review discussions starting at the concept phase, and GCEARB" (di dalam E34)
E37. CourseOfAction "7 - Shift Culture & Processes Toward Open By Design" (di dalam E32)
E38. CourseOfAction "11 - Incorporate Digital Principles Into Operations, Programs & Service Design" (di dalam E32)
E39. CourseOfAction "Departmental Application Strategy, data centre consolidation, and cloud adoption" (di dalam E35)
E40. CourseOfAction "Data Strategy" (di dalam E35)
E41. CourseOfAction "Enhancing project oversight" (di dalam E34)
E42. CourseOfAction "70 - Evolve IM/IT management practices, processes and tools" (di dalam E32)
E43. CourseOfAction "57 - Promote digital literacy and collaboration" (di dalam E32)
E44. ValueStream "Service orientation and user-centered" (di dalam E33)
E45. ValueStream "Open, collaborative and accessible" (di dalam E33)
E46. CourseOfAction "Improving service delivery and compliance with the new Policy on Service and Digital as well as the OneGC Vision" (di dalam E44)
E47. CourseOfAction "74 - Introduce stronger project oversight at the concept phase" (di dalam E32)
E48. CourseOfAction "73 - Rationalize investments" (di dalam E32)
E49. CourseOfAction "Digital collaboration tools" (di dalam E45)

Hubungan:
R1. Association dari E31 ke E19
R2. Triggering dari E8 ke E9
R3. Influence dari E5 ke E18
R4. Triggering dari E6 ke E13
R5. Flow dari E6 ke E7
R6. Triggering dari E13 ke E10
R7. Triggering dari E9 ke E6
R8. Triggering dari E9 ke E13
R9. Triggering dari E10 ke E11
R10. Flow dari E10 ke E7
R11. Triggering dari E11 ke E14
R12. Access dengan accessType=Write dari E14 ke E15
R13. Flow dari E7 ke E10
R14. Flow dari E7 ke E6
R15. Assignment dari E16 ke E6
R16. Serving dari E16 ke E10
R17. Assignment dari E20 ke E14
R18. Assignment dari E20 ke E13
R19. Association dari E19 ke E18
R20. Assignment dari E17 ke E11
