Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 49 elements and 20 relationships.
Title: ESDC EARB EA Assessment (TARGET)

Elements:
E1. Label "ESDC EARB EA Assessment Process (TARGET State)"
E2. Label "DRAFT"
E3. Label "Diagram Audience: EA Team (SAS, ESA, IA) Diagram Purpose: For discussion purposes only (e.g. HOW EARB should be lead by SA)"
E4. Label "v0.1.20210924"
E5. BusinessService "[ESDC-EA] Provide EA Assessment <<ESDC EARB>>"
E6. BusinessInteraction "Facilitated EA Assessment Review & Meeting" (inside E5)
E7. BusinessCollaboration "Business-Focussed Review" (inside E5)
E8. BusinessEvent "EA Requests EA Assessment"
E9. OrJunction "Junction" (inside E5)
E10. BusinessCollaboration "EA Assessment Peer Review By Domains" (inside E5)
E11. BusinessProcess "Pre-Brief Review of EA Assessment" (inside E5)
E12. SystemSoftware "ESDC EA Repository"
E13. BusinessProcess "Draft EA Recommendation, Assessment" (inside E5)
E14. BusinessProcess "Finalize EA Assessment" (inside E5)
E15. Artifact "ESDC Initiative EA Assessment, EARB Deck" (inside E12)
E16. BusinessCollaboration "EA Assessment Review Team"
E17. BusinessCollaboration "EARB Co-Chairs"
E18. Assessment "ESDC EA Assessment Slide (Score, Icons)"
E19. Principle "ESDC EA Assessment Criteria"
E20. BusinessRole "(Lead) EA Assessor" (inside E16)
E21. BusinessRole "Business Architect Assessor" (inside E16)
E22. BusinessRole "Data Architect Assessor" (inside E16)
E23. BusinessRole "ESDC CIO" (inside E17)
E24. BusinessRole "Sr.ADM ISSD" (inside E17)
E25. Principle "GC EA Framework Review Criteria" (inside E19)
E26. Principle "ESDC EA Principles" (inside E19)
E27. Principle "BDM Architecture Principles" (inside E19)
E28. BusinessRole "Technology Architect Assessor" (inside E16)
E29. BusinessRole "Applicaiton Architect Assessor" (inside E16)
E30. BusinessRole "Security Architect Assessor" (inside E16)
E31. Grouping "ESDC 2020-2023 Departmental Information Technology (IT) Plan (PARTIAL)"
E32. Grouping "Digital Operations Strategic Plan - Strategic Actions (PARTIAL)" (inside E31)
E33. Grouping "Digital Operations Strategic Plan - Modernization Priorities (PARTIAL)" (inside E31)
E34. ValueStream "Good governance" (inside E33)
E35. ValueStream "Digitally enabled delivery" (inside E33)
E36. CourseOfAction "Early alignment and review discussions starting at the concept phase, and GCEARB" (inside E34)
E37. CourseOfAction "7 - Shift Culture & Processes Toward Open By Design" (inside E32)
E38. CourseOfAction "11 - Incorporate Digital Principles Into Operations, Programs & Service Design" (inside E32)
E39. CourseOfAction "Departmental Application Strategy, data centre consolidation, and cloud adoption" (inside E35)
E40. CourseOfAction "Data Strategy" (inside E35)
E41. CourseOfAction "Enhancing project oversight" (inside E34)
E42. CourseOfAction "70 - Evolve IM/IT management practices, processes and tools" (inside E32)
E43. CourseOfAction "57 - Promote digital literacy and collaboration" (inside E32)
E44. ValueStream "Service orientation and user-centered" (inside E33)
E45. ValueStream "Open, collaborative and accessible" (inside E33)
E46. CourseOfAction "Improving service delivery and compliance with the new Policy on Service and Digital as well as the OneGC Vision" (inside E44)
E47. CourseOfAction "74 - Introduce stronger project oversight at the concept phase" (inside E32)
E48. CourseOfAction "73 - Rationalize investments" (inside E32)
E49. CourseOfAction "Digital collaboration tools" (inside E45)

Relationships:
R1. Association from E31 to E19
R2. Triggering from E8 to E9
R3. Influence from E5 to E18
R4. Triggering from E6 to E13
R5. Flow from E6 to E7
R6. Triggering from E13 to E10
R7. Triggering from E9 to E6
R8. Triggering from E9 to E13
R9. Triggering from E10 to E11
R10. Flow from E10 to E7
R11. Triggering from E11 to E14
R12. Access with accessType=Write from E14 to E15
R13. Flow from E7 to E10
R14. Flow from E7 to E6
R15. Assignment from E16 to E6
R16. Serving from E16 to E10
R17. Assignment from E20 to E14
R18. Assignment from E20 to E13
R19. Association from E19 to E18
R20. Assignment from E17 to E11
