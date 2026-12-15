Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 10 relationships.
Title: AsyncPipeline - Usage

Elements:
E1. Artifact "Operators"
E2. Path "ctxext"
E3. TechnologyProcess "Build Async Pipeline"
E4. Principle "AsyncPipeline: work does not come out, errs only"
E5. TechnologyProcess "Call Send()"
E6. Label "AsyncPipeline - Send()" (inside E5)
E7. TechnologyEvent "err == nil"
E8. TechnologyEvent "err != nil"
E9. TechnologyEvent "Has more items"
E10. TechnologyEvent "Want to quit"
E11. TechnologyProcess "Call Close()"

Relationships:
R1. Triggering from E3 to E5
R2. Access with accessType=Read from E3 to E1
R3. Triggering from E5 to E8
R4. Triggering from E5 to E7
R5. Triggering from E8 to E11
R6. Triggering from E9 to E5
R7. Triggering from E10 to E11
R8. Association from E2 to E3
R9. Triggering from E7 to E10
R10. Triggering from E7 to E9
