Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 5 hubungan.
Judul: Metamodelo

Elemen:
E1. Label "METAMODELO v2.0"
E2. Label "La figura Business Service es utilizada para representar los Servicios ofertados. Por ejemplo: Docencia Virtual o Supercomputación"
E3. Container "Grupo"
E4. BusinessService "Servicio"
E5. Label "Un Group se puede utilizar para agrupar varios Business Service, que comparten alguna caracteristica, como podría ser su nivel de Criticidad"
E6. BusinessService "Servicio 1" (di dalam E3)
E7. BusinessService "Servicio 2" (di dalam E3)
E8. Label "La figura Business Role es utilizada para mostrar los roles de los usuarios. Por ejemplo, Estudiantes o PDI"
E9. BusinessRole "Rol" (di dalam E12)
E10. BusinessService "Servicio 3" (di dalam E3)
E11. Container "Grupo"
E12. Container "Grupo"
E13. Label "La figura Group se utiliza para realizar agrupaciones de Servicios, Roles, o ambas."
E14. Label "En un Group, pueden aparecer Business Role y Business Service, lo que permite asociar grandes cantidades de Roles y Servicios de una forma más visual que a través de Relaciones"

Hubungan:
R1. Line dari E2 ke E4
R2. Line dari E9 ke E8
R3. Line dari E11 ke E13
R4. Line dari E5 ke E3
R5. Line dari E12 ke E14
