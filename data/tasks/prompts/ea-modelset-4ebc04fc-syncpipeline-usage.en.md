Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 17 elements and 19 relationships.
Title: SyncPipeline - Usage

Elements:
E1. Principle "SyncPipeline: one work in -> one item out"
E2. Constraint "SyncPipeline must have only one workpiece inside"
E3. Principle "SyncPipeline operator MUST NOT return anything DoSync()"
E4. Principle "SyncPipeline operators MUST NOT ask for flush"
E5. Requirement "Pipeline as Operator"
E6. Artifact "Operators"
E7. Path "ctxext"
E8. TechnologyProcess "Build Sync Pipeline"
E9. TechnologyProcess "Call Send()"
E10. TechnologyEvent "err == nil"
E11. TechnologyEvent "err != nil"
E12. Label "Outwork - that's the difference with Async"
E13. TechnologyProcess "Process outWork"
E14. TechnologyProcess "Has more items for pipe"
E15. TechnologyEvent "Want to quit"
E16. TechnologyProcess "Call Close()"
E17. Label "Pipeline - Close()" (inside E16)

Relationships:
R1. Triggering from E9 to E11
R2. Triggering from E9 to E10
R3. Triggering from E11 to E16
R4. Triggering from E13 to E14
R5. Triggering from E13 to E15
R6. Triggering from E14 to E9
R7. Triggering from E8 to E9
R8. Access with accessType=Read from E8 to E6
R9. Triggering from E15 to E16
R10. Line from E12 to E13
R11. Association from E7 to E8
R12. Association from E4 to E6
R13. Association from E4 to E2
R14. Association from E3 to E6
R15. Association from E3 to E2
R16. Influence from E5 to E2
R17. Influence from E5 to E1
R18. Influence from E1 to E2
R19. Triggering from E10 to E13
