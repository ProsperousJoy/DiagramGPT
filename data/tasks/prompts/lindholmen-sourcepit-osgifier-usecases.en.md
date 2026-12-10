Draw the following UML diagram in UML XMI. It has 15 elements and 8 relationships.
Title: UseCases

Elements:
E1. UseCase "create Fat-Bundle from Project"
E2. UseCase "create Fat-Bundle from Artifact"
E3. UseCase "generate MANIFEST.MF"
E4. UseCase "osgify project"
E5. UseCase "prepare project"
E6. UseCase "re-package non-bundle artifact"
E7. UseCase "osgify artifact"
E8. UseCase "adjust POM"
E9. UseCase "resolve artifact dependencies"
E10. UseCase "create Fat-Bundle"
E11. Actor "Actor"
E12. UseCase "create UpdateSite"
E13. UseCase "create UpdateSite from Project"
E14. UseCase "create UpdateSite from Artifacts"
E15. UseCase "deploy artifact as Bundle"

Relationships:
R1. Dependency from E4 to E5 "precedes"
R2. Realization from E1 to E10
R3. Realization from E2 to E10
R4. Association from ? to ?
R5. Association from ? to ?
R6. Association from ? to ?
R7. Association from ? to ?
R8. Association from ? to ?
