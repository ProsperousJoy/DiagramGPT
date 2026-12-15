Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 44 elemen dan 16 hubungan.
Judul: ESDC EARB EA Assessment (TARGET) Draft

Elemen:
E1. Label "TARGET STATE DRAFT For Discussion"
E2. BusinessService "[ESDC-EA] Provide EA Assessment <<ESDC EARB>>"
E3. BusinessInteraction "Facilitated EA Assessment Review & Meeting" (di dalam E2)
E4. BusinessEvent "EA Requests EA Assessment"
E5. OrJunction "Junction" (di dalam E2)
E6. BusinessCollaboration "EA Assessment Peer Review By Domains" (di dalam E2)
E7. BusinessProcess "Pre-Brief Review of EA Assessment" (di dalam E2)
E8. SystemSoftware "ESDC EA Repository"
E9. BusinessProcess "Draft EA Assessment" (di dalam E2)
E10. BusinessProcess "Finalize EA Assessment" (di dalam E2)
E11. Artifact "ESDC Initiative EA Assessment" (di dalam E8)
E12. Principle "ESDC EA Assessment Criteria"
E13. BusinessCollaboration "EA Assessment Review Team"
E14. BusinessCollaboration "EARB Co-Chairs"
E15. Principle "GC EA Framework Review Criteria" (di dalam E12)
E16. Principle "ESDC EA Principles" (di dalam E12)
E17. Principle "BDM EA Principles" (di dalam E12)
E18. BusinessRole "(Lead) EA Assessor" (di dalam E13)
E19. BusinessRole "Business Architect Assessor" (di dalam E13)
E20. BusinessRole "Data Architect Assessor" (di dalam E13)
E21. BusinessRole "ESDC CIO" (di dalam E14)
E22. Assessment "ESDC EA Assessment"
E23. BusinessRole "Technology Architect Assessor" (di dalam E13)
E24. BusinessRole "Applicaiton Architect Assessor" (di dalam E13)
E25. BusinessRole "Security Architect Assessor" (di dalam E13)
E26. Grouping "ESDC 2020-2023 Departmental Information Technology (IT) Plan (PARTIAL)"
E27. Grouping "Digital Operations Strategic Plan - Strategic Actions (PARTIAL)" (di dalam E26)
E28. Grouping "Digital Operations Strategic Plan - Modernization Priorities (PARTIAL)" (di dalam E26)
E29. ValueStream "Good governance" (di dalam E28)
E30. ValueStream "Digitally enabled delivery" (di dalam E28)
E31. CourseOfAction "Early alignment and review discussions starting at the concept phase, and GCEARB" (di dalam E29)
E32. CourseOfAction "7 - Shift Culture & Processes Toward Open By Design" (di dalam E27)
E33. CourseOfAction "11 - Incorporate Digital Principles Into Operations, Programs & Service Design" (di dalam E27)
E34. CourseOfAction "Departmental Application Strategy, data centre consolidation, and cloud adoption" (di dalam E30)
E35. CourseOfAction "Data Strategy" (di dalam E30)
E36. CourseOfAction "Enhancing project oversight" (di dalam E29)
E37. CourseOfAction "70 - Evolve IM/IT management practices, processes and tools" (di dalam E27)
E38. CourseOfAction "57 - Promote digital literacy and collaboration" (di dalam E27)
E39. ValueStream "Service orientation and user-centered" (di dalam E28)
E40. ValueStream "Open, collaborative and accessible" (di dalam E28)
E41. CourseOfAction "Improving service delivery and compliance with the new Policy on Service and Digital as well as the OneGC Vision" (di dalam E39)
E42. CourseOfAction "74 - Introduce stronger project oversight at the concept phase" (di dalam E27)
E43. CourseOfAction "73 - Rationalize investments" (di dalam E27)
E44. CourseOfAction "Digital collaboration tools" (di dalam E40)

Hubungan:
R1. Association dari E26 ke E9
R2. Triggering dari E4 ke E5
R3. Influence dari E2 ke E22
R4. Triggering dari E3 ke E9
R5. Triggering dari E9 ke E6
R6. Triggering dari E5 ke E3
R7. Triggering dari E5 ke E9
R8. Triggering dari E6 ke E7
R9. Triggering dari E7 ke E10
R10. Access dengan accessType=Write dari E10 ke E11
R11. Assignment dari E13 ke E3
R12. Serving dari E13 ke E6
R13. Assignment dari E18 ke E9
R14. Assignment dari E18 ke E10
R15. Association dari E12 ke E9
R16. Assignment dari E14 ke E7
