Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 21 elemen dan 17 hubungan.
Judul: Inkomsten

Elemen:
E1. Grouping "Inkomsten"
E2. BusinessObject "Heffingskorting" (di dalam E1)
E3. BusinessObject "Kostencomponent" (di dalam E1)
E4. BusinessObject "Vakantiegeld" (di dalam E1)
E5. BusinessObject "Secundair inkomstencomponent" (di dalam E1)
E6. BusinessObject "Vergoeding" (di dalam E1)
E7. BusinessObject "Inkomstenvermindering" (di dalam E1)
E8. BusinessObject "Dertiende maand - eindejaarsuitkering" (di dalam E1)
E9. BusinessObject "Uitkering" (di dalam E1)
E10. BusinessObject "Inkomstencomponent" (di dalam E1)
E11. BusinessObject "Betaald werk" (di dalam E1)
E12. BusinessObject "Stage" (di dalam E1)
E13. BusinessObject "Alimentatie" (di dalam E1)
E14. BusinessObject "Primair inkomstencomponent" (di dalam E1)
E15. BusinessObject "Studiefinanciering" (di dalam E1)
E16. BusinessObject "Pensioen" (di dalam E1)
E17. BusinessObject "Ander inkomen" (di dalam E1)
E18. BusinessObject "Hobby" (di dalam E1)
E19. BusinessObject "Eigen bedrijf" (di dalam E1)
E20. BusinessObject "Inkomstenverhouding" (di dalam E1)
E21. BusinessObject "Profiel"

Hubungan:
R1. Specialization dari E9 ke E14 "Primair inkomstencomponent veralgemeniseert Uitkering"
R2. Specialization dari E14 ke E10 "Inkomstencomponent veralgemeniseert Primair inkomstencomponent"
R3. Specialization dari E2 ke E5 "Secundair inkomstencomponent veralgemeniseert Heffingskorting"
R4. Specialization dari E5 ke E10 "Inkomstencomponent veralgemeniseert Secundair inkomstencomponent"
R5. Specialization dari E11 ke E14 "Primair inkomstencomponent veralgemeniseert Betaald werk"
R6. Specialization dari E12 ke E14 "Primair inkomstencomponent veralgemeniseert Stage"
R7. Specialization dari E13 ke E14 "Primair inkomstencomponent veralgemeniseert Alimentatie"
R8. Specialization dari E15 ke E14 "Primair inkomstencomponent veralgemeniseert Studiefinanciering"
R9. Specialization dari E4 ke E5 "Secundair inkomstencomponent veralgemeniseert Vakantiegeld"
R10. Specialization dari E6 ke E5 "Secundair inkomstencomponent veralgemeniseert Vergoeding"
R11. Specialization dari E7 ke E5 "Secundair inkomstencomponent veralgemeniseert Inkomstenvermindering"
R12. Specialization dari E16 ke E14 "Primair inkomstencomponent veralgemeniseert Pensioen"
R13. Specialization dari E17 ke E14 "Primair inkomstencomponent veralgemeniseert Ander inkomen"
R14. Specialization dari E8 ke E5 "Secundair inkomstencomponent veralgemeniseert Dertiende maand - eindejaarsuitkering"
R15. Specialization dari E18 ke E14 "Primair inkomstencomponent veralgemeniseert Hobby"
R16. Specialization dari E19 ke E14 "Primair inkomstencomponent veralgemeniseert Eigen bedrijf"
R17. Association dengan isDirected=true dari E21 ke E20 "bevat"
