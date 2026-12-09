Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 13 elemen dan 12 hubungan.
Judul: Action

Elemen:
E1. Class "Action"
E2. Class "AfficherEcran"
E3. Class "Affichage"
E4. Class "RafraichirElément"
E5. Class "Elément"
E6. Class "ExécuterScript"
E7. Class "ValeurCalculée"
E8. Class "Valeur"
E9. Class "Paramètre"
E10. Class "Script"
E11. Class "ScriptLocal"
E12. Class "ScriptGlobal"
E13. Class "Ecouteur"

Hubungan:
R1. Generalization dari E2 ke E1
R2. Association dengan aggregation=shared dari E2 ke E3
R3. Association dengan aggregation=shared dari E4 ke E5
R4. Generalization dari E4 ke E1
R5. Generalization dari E6 ke E1
R6. Association dengan aggregation=shared dari E6 ke E7
R7. Association dengan aggregation=shared dari E6 ke E8
R8. Association dengan aggregation=composite dari E10 ke E9
R9. Association dengan aggregation=shared dari E6 ke E10
R10. Generalization dari E11 ke E10
R11. Generalization dari E12 ke E10
R12. Generalization dari E13 ke E11
