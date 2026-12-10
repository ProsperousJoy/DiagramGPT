Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 21 elements and 17 relationships.
Title: Inkomsten

Elements:
E1. Grouping "Inkomsten"
E2. BusinessObject "Heffingskorting" (inside E1)
E3. BusinessObject "Kostencomponent" (inside E1)
E4. BusinessObject "Vakantiegeld" (inside E1)
E5. BusinessObject "Secundair inkomstencomponent" (inside E1)
E6. BusinessObject "Vergoeding" (inside E1)
E7. BusinessObject "Inkomstenvermindering" (inside E1)
E8. BusinessObject "Dertiende maand - eindejaarsuitkering" (inside E1)
E9. BusinessObject "Uitkering" (inside E1)
E10. BusinessObject "Inkomstencomponent" (inside E1)
E11. BusinessObject "Betaald werk" (inside E1)
E12. BusinessObject "Stage" (inside E1)
E13. BusinessObject "Alimentatie" (inside E1)
E14. BusinessObject "Primair inkomstencomponent" (inside E1)
E15. BusinessObject "Studiefinanciering" (inside E1)
E16. BusinessObject "Pensioen" (inside E1)
E17. BusinessObject "Ander inkomen" (inside E1)
E18. BusinessObject "Hobby" (inside E1)
E19. BusinessObject "Eigen bedrijf" (inside E1)
E20. BusinessObject "Inkomstenverhouding" (inside E1)
E21. BusinessObject "Profiel"

Relationships:
R1. Specialization from E9 to E14 "Primair inkomstencomponent veralgemeniseert Uitkering"
R2. Specialization from E14 to E10 "Inkomstencomponent veralgemeniseert Primair inkomstencomponent"
R3. Specialization from E2 to E5 "Secundair inkomstencomponent veralgemeniseert Heffingskorting"
R4. Specialization from E5 to E10 "Inkomstencomponent veralgemeniseert Secundair inkomstencomponent"
R5. Specialization from E11 to E14 "Primair inkomstencomponent veralgemeniseert Betaald werk"
R6. Specialization from E12 to E14 "Primair inkomstencomponent veralgemeniseert Stage"
R7. Specialization from E13 to E14 "Primair inkomstencomponent veralgemeniseert Alimentatie"
R8. Specialization from E15 to E14 "Primair inkomstencomponent veralgemeniseert Studiefinanciering"
R9. Specialization from E4 to E5 "Secundair inkomstencomponent veralgemeniseert Vakantiegeld"
R10. Specialization from E6 to E5 "Secundair inkomstencomponent veralgemeniseert Vergoeding"
R11. Specialization from E7 to E5 "Secundair inkomstencomponent veralgemeniseert Inkomstenvermindering"
R12. Specialization from E16 to E14 "Primair inkomstencomponent veralgemeniseert Pensioen"
R13. Specialization from E17 to E14 "Primair inkomstencomponent veralgemeniseert Ander inkomen"
R14. Specialization from E8 to E5 "Secundair inkomstencomponent veralgemeniseert Dertiende maand - eindejaarsuitkering"
R15. Specialization from E18 to E14 "Primair inkomstencomponent veralgemeniseert Hobby"
R16. Specialization from E19 to E14 "Primair inkomstencomponent veralgemeniseert Eigen bedrijf"
R17. Association with isDirected=true from E21 to E20 "bevat"
