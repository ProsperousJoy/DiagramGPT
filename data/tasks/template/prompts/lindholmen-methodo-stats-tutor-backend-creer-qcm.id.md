Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 9 elemen dan 7 hubungan.
Judul: Creer QCM

Elemen:
E1. Interaction "Créer QCM"
E2. Lifeline "Teacher" (di dalam E1)
E3. Lifeline "System" (di dalam E1)
E4. CombinedFragment "CombinedFragment" (di dalam E1)
E5. InteractionOperand "InteractionOperand" (di dalam E4)
E6. InteractionUse "InteractionUse" (di dalam E5)
E7. InteractionOperand "InteractionOperand0" (di dalam E4)
E8. CombinedFragment "CombinedFragment0" (di dalam E1)
E9. InteractionOperand "InteractionOperand" (di dalam E8)

Hubungan:
R1. Message dengan messageSort=asynchCall dari E2 ke E3 "Ajouter un libellé = "choix""
R2. Message dengan messageSort=asynchCall dari E2 ke E3 "Définir si VRAI/FAUX"
R3. Message dengan messageSort=asynchCall dari E2 ke E3 "Écrire une regle SWRL OU selectionner les concepts dans l'arbo"
R4. Message dengan messageSort=asynchCall dari E3 ke E2 "Affiche les labels des résultats = "choix""
R5. Message dengan messageSort=asynchCall dari E2 ke E3 "Valider ou annuler"
R6. Message dengan messageSort=asynchCall dari E2 ke E3 "Ajouter un message d'aide au "choix""
R7. Message dengan messageSort=asynchCall dari E2 ke E3 "Définir VRAI/FAUX"
