Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 44 elements and 16 relationships.
Title: ESDC EARB EA Assessment (TARGET) Draft

Elements:
E1. Label "TARGET STATE DRAFT For Discussion"
E2. BusinessService "[ESDC-EA] Provide EA Assessment <<ESDC EARB>>"
E3. BusinessInteraction "Facilitated EA Assessment Review & Meeting" (inside E2)
E4. BusinessEvent "EA Requests EA Assessment"
E5. OrJunction "Junction" (inside E2)
E6. BusinessCollaboration "EA Assessment Peer Review By Domains" (inside E2)
E7. BusinessProcess "Pre-Brief Review of EA Assessment" (inside E2)
E8. SystemSoftware "ESDC EA Repository"
E9. BusinessProcess "Draft EA Assessment" (inside E2)
E10. BusinessProcess "Finalize EA Assessment" (inside E2)
E11. Artifact "ESDC Initiative EA Assessment" (inside E8)
E12. Principle "ESDC EA Assessment Criteria"
E13. BusinessCollaboration "EA Assessment Review Team"
E14. BusinessCollaboration "EARB Co-Chairs"
E15. Principle "GC EA Framework Review Criteria" (inside E12)
E16. Principle "ESDC EA Principles" (inside E12)
E17. Principle "BDM EA Principles" (inside E12)
E18. BusinessRole "(Lead) EA Assessor" (inside E13)
E19. BusinessRole "Business Architect Assessor" (inside E13)
E20. BusinessRole "Data Architect Assessor" (inside E13)
E21. BusinessRole "ESDC CIO" (inside E14)
E22. Assessment "ESDC EA Assessment"
E23. BusinessRole "Technology Architect Assessor" (inside E13)
E24. BusinessRole "Applicaiton Architect Assessor" (inside E13)
E25. BusinessRole "Security Architect Assessor" (inside E13)
E26. Grouping "ESDC 2020-2023 Departmental Information Technology (IT) Plan (PARTIAL)"
E27. Grouping "Digital Operations Strategic Plan - Strategic Actions (PARTIAL)" (inside E26)
E28. Grouping "Digital Operations Strategic Plan - Modernization Priorities (PARTIAL)" (inside E26)
E29. ValueStream "Good governance" (inside E28)
E30. ValueStream "Digitally enabled delivery" (inside E28)
E31. CourseOfAction "Early alignment and review discussions starting at the concept phase, and GCEARB" (inside E29)
E32. CourseOfAction "7 - Shift Culture & Processes Toward Open By Design" (inside E27)
E33. CourseOfAction "11 - Incorporate Digital Principles Into Operations, Programs & Service Design" (inside E27)
E34. CourseOfAction "Departmental Application Strategy, data centre consolidation, and cloud adoption" (inside E30)
E35. CourseOfAction "Data Strategy" (inside E30)
E36. CourseOfAction "Enhancing project oversight" (inside E29)
E37. CourseOfAction "70 - Evolve IM/IT management practices, processes and tools" (inside E27)
E38. CourseOfAction "57 - Promote digital literacy and collaboration" (inside E27)
E39. ValueStream "Service orientation and user-centered" (inside E28)
E40. ValueStream "Open, collaborative and accessible" (inside E28)
E41. CourseOfAction "Improving service delivery and compliance with the new Policy on Service and Digital as well as the OneGC Vision" (inside E39)
E42. CourseOfAction "74 - Introduce stronger project oversight at the concept phase" (inside E27)
E43. CourseOfAction "73 - Rationalize investments" (inside E27)
E44. CourseOfAction "Digital collaboration tools" (inside E40)

Relationships:
R1. Association from E26 to E9
R2. Triggering from E4 to E5
R3. Influence from E2 to E22
R4. Triggering from E3 to E9
R5. Triggering from E9 to E6
R6. Triggering from E5 to E3
R7. Triggering from E5 to E9
R8. Triggering from E6 to E7
R9. Triggering from E7 to E10
R10. Access with accessType=Write from E10 to E11
R11. Assignment from E13 to E3
R12. Serving from E13 to E6
R13. Assignment from E18 to E9
R14. Assignment from E18 to E10
R15. Association from E12 to E9
R16. Assignment from E14 to E7
