Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 18 elemen dan 12 hubungan.
Judul: ESDC EARB EA Assessment (CURRENT)

Elemen:
E1. Label "CURRENT STATE Common Process"
E2. BusinessService "[ESDC-EA] Provide EA Assessment <<ESDC EARB>>"
E3. BusinessInteraction "Facilitated EA Assessment Review & Meeting" (di dalam E2)
E4. BusinessEvent "EA Requests EA Assessment"
E5. OrJunction "Junction" (di dalam E2)
E6. Representation "EA Assessment <<EARB Deck Slide(s)>>"
E7. BusinessInteraction "EARB Deck Reviews (N Times)" (di dalam E2)
E8. BusinessProcess "Pre-Brief Review of EA Assessment" (di dalam E2)
E9. BusinessProcess "Finalize EA Assessment" (di dalam E2)
E10. BusinessProcess "Draft EA Assessment" (di dalam E2)
E11. Principle "ESDC EA Assessment Criteria"
E12. BusinessCollaboration "EARB EA Assessment Group"
E13. BusinessCollaboration "EARB Co-Chairs"
E14. Assessment "ESDC EA Assessment"
E15. Goal "Technical Fit For Business Needs" (di dalam E11)
E16. BusinessRole "Lead Enterprise Architect" (di dalam E12)
E17. BusinessCollaboration "EARB Deck Review Attendees" (di dalam E12)
E18. BusinessRole "ESDC CIO" (di dalam E13)

Hubungan:
R1. Triggering dari E4 ke E5
R2. Influence dari E2 ke E14
R3. Triggering dari E3 ke E10
R4. Triggering dari E10 ke E7
R5. Triggering dari E5 ke E3
R6. Triggering dari E5 ke E10
R7. Triggering dari E8 ke E9
R8. Access dengan accessType=Write dari E9 ke E6
R9. Triggering dari E7 ke E8
R10. Association dari E11 ke E10
R11. Assignment dari E13 ke E8
R12. Assignment dari E16 ke E10
