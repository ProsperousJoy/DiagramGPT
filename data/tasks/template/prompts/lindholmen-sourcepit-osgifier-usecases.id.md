Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 15 elemen dan 8 hubungan.
Judul: UseCases

Elemen:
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

Hubungan:
R1. Dependency dari E4 ke E5 "precedes"
R2. Realization dari E1 ke E10
R3. Realization dari E2 ke E10
R4. Association dari ? ke ?
R5. Association dari ? ke ?
R6. Association dari ? ke ?
R7. Association dari ? ke ?
R8. Association dari ? ke ?
