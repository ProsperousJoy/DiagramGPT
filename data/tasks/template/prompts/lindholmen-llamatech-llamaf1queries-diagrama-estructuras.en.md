Draw the following UML diagram in UML XMI. It has 129 elements and 16 relationships.
Title: Diagrama Estructuras

Elements:
E1. Class "ListaDoblementeEnlazada"
E2. Operation "addAlFinal" (inside E1)
E3. Operation "addAlPrincipio" (inside E1)
E4. Operation "add" (inside E1)
E5. Operation "add" (inside E1)
E6. Operation "clear" (inside E1)
E7. Operation "contains" (inside E1)
E8. Operation "buscar" (inside E1)
E9. Operation "get" (inside E1)
E10. Operation "getLast" (inside E1)
E11. Operation "indexOf" (inside E1)
E12. Operation "lastIndexOf" (inside E1)
E13. Operation "isEmpty" (inside E1)
E14. Operation "iterator" (inside E1)
E15. Operation "iterator" (inside E1)
E16. Operation "reverseIterator" (inside E1)
E17. Operation "remove" (inside E1)
E18. Operation "removeFirst" (inside E1)
E19. Operation "removeLast" (inside E1)
E20. Operation "remove" (inside E1)
E21. Operation "set" (inside E1)
E22. Operation "size" (inside E1)
E23. Operation "verificarInvariante" (inside E1)
E24. Operation "elementosBienEncadenados" (inside E1)
E25. Operation "getPrimero" (inside E1)
E26. Class "ElementoDoblementeEnlazado<ClaseGenerica>"
E27. Operation "ElementoDoblementeEnlazado" (inside E26)
E28. Operation "getValor" (inside E26)
E29. Operation "setValor" (inside E26)
E30. Operation "getSiguiente" (inside E26)
E31. Operation "getAnterior" (inside E26)
E32. Operation "setSiguiente" (inside E26)
E33. Operation "setAnterior" (inside E26)
E34. Operation "setSiguiente" (inside E26)
E35. Operation "setAnterior" (inside E26)
E36. Operation "reinicializarAnterior" (inside E26)
E37. Operation "reinicializarSiguiente" (inside E26)
E38. Class "IteradorListaDoblementeEnlazada<ClaseGenerica>"
E39. Operation "IteradorListaDoblementeEnlazada" (inside E38)
E40. Operation "hasNext" (inside E38)
E41. Operation "next" (inside E38)
E42. Class "IteradorReversoListaDoblementeEnlazada"
E43. Operation "IteradorReversoListaDoblementeEnlazada" (inside E42)
E44. Operation "hasNext" (inside E42)
E45. Operation "next" (inside E42)
E46. Interface "Lista"
E47. Operation "addAlFinal" (inside E46)
E48. Operation "addAlPrincipio" (inside E46)
E49. Operation "add" (inside E46)
E50. Operation "add" (inside E46)
E51. Operation "clear" (inside E46)
E52. Operation "contains" (inside E46)
E53. Operation "buscar" (inside E46)
E54. Operation "get" (inside E46)
E55. Operation "getLast" (inside E46)
E56. Operation "indexOf" (inside E46)
E57. Operation "lastIndexOf" (inside E46)
E58. Operation "isEmpty" (inside E46)
E59. Operation "iterator" (inside E46)
E60. Operation "iterator" (inside E46)
E61. Operation "remove" (inside E46)
E62. Operation "removeFirst" (inside E46)
E63. Operation "removeLast" (inside E46)
E64. Operation "remove" (inside E46)
E65. Operation "set" (inside E46)
E66. Operation "size" (inside E46)
E67. Interface "Iterator<ClaseGenerica>"
E68. Operation "hasNext" (inside E67)
E69. Operation "next" (inside E67)
E70. Operation "hasPrevious" (inside E67)
E71. Operation "previous" (inside E67)
E72. Class "ListaSimplementeEnlazada"
E73. Operation "addAlFinal" (inside E72)
E74. Operation "addAlPrincipio" (inside E72)
E75. Operation "add" (inside E72)
E76. Operation "add" (inside E72)
E77. Operation "clear" (inside E72)
E78. Operation "contains" (inside E72)
E79. Operation "buscar" (inside E72)
E80. Operation "get" (inside E72)
E81. Operation "getLast" (inside E72)
E82. Operation "indexOf" (inside E72)
E83. Operation "lastIndexOf" (inside E72)
E84. Operation "isEmpty" (inside E72)
E85. Operation "iterator" (inside E72)
E86. Operation "iterator" (inside E72)
E87. Operation "remove" (inside E72)
E88. Operation "removeFirst" (inside E72)
E89. Operation "removeLast" (inside E72)
E90. Operation "remove" (inside E72)
E91. Operation "set" (inside E72)
E92. Operation "size" (inside E72)
E93. Operation "verificarInvariante" (inside E72)
E94. Operation "elementosBienEncadenados" (inside E72)
E95. Operation "getPrimero" (inside E72)
E96. Class "ElementoSimplementeEnlazado<ClaseGenerica>"
E97. Operation "ElementoSimplementeEnlazado" (inside E96)
E98. Operation "getValor" (inside E96)
E99. Operation "setValor" (inside E96)
E100. Operation "getSiguiente" (inside E96)
E101. Operation "setSiguiente" (inside E96)
E102. Operation "setSiguiente" (inside E96)
E103. Operation "reinicializarSiguiente" (inside E96)
E104. Class "IteradorListaSimplementeEnlazada"
E105. Operation "IteradorListaDoblementeEnlazada" (inside E104)
E106. Operation "hasNext" (inside E104)
E107. Operation "next" (inside E104)
E108. Class "LlamaArrayList"
E109. Operation "addAlFinal" (inside E108)
E110. Operation "addAlPrincipio" (inside E108)
E111. Operation "add" (inside E108)
E112. Operation "add" (inside E108)
E113. Operation "clear" (inside E108)
E114. Operation "contains" (inside E108)
E115. Operation "buscar" (inside E108)
E116. Operation "get" (inside E108)
E117. Operation "getLast" (inside E108)
E118. Operation "indexOf" (inside E108)
E119. Operation "lastIndexOf" (inside E108)
E120. Operation "isEmpty" (inside E108)
E121. Operation "iterator" (inside E108)
E122. Operation "iterator" (inside E108)
E123. Operation "remove" (inside E108)
E124. Operation "removeFirst" (inside E108)
E125. Operation "removeLast" (inside E108)
E126. Operation "remove" (inside E108)
E127. Operation "set" (inside E108)
E128. Operation "size" (inside E108)
E129. Class "My Iterator" (inside E108)

Relationships:
R1. Association from E26 to E26 "siguiente"
R2. Association from E26 to E26 "anterior"
R3. Association from E42 to E26 "elemento actual"
R4. Association from E38 to E26 "elemento actual"
R5. Association from E1 to E26 "primero"
R6. Association from E1 to E26 "ultimo"
R7. InterfaceRealization from E38 to E67
R8. InterfaceRealization from E42 to E67
R9. InterfaceRealization from E104 to E67
R10. Association from E104 to E96 "elemento actual"
R11. Association from E72 to E96 "primero"
R12. Association from E72 to E96 "ultimo"
R13. InterfaceRealization from E72 to E46
R14. InterfaceRealization from E1 to E46
R15. Association from E96 to E96 "Siguiente"
R16. InterfaceRealization from E108 to E46
