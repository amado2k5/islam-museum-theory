# Método

## Cómo se hizo

1. **El Corán se leyó entero en busca de sus argumentos.** Seis lectores recorrieron los 6,236 versículos en la traducción de Pickthall y
   registraron cada lugar donde el texto da una razón para una afirmación: 333 argumentos, cada uno con sus premisas, enunciadas y supuestas.
   Más tarde se añadieron otros cuarenta y cuatro: para pasos que tenían demasiado poco detrás, y de dos libros árabes sobre los argumentos del Corán. Con 66
   del hadiz suman 443.
2. **Hadiz.** Los registros de pasajes del museo y los Cuarenta de al-Nawawi dieron la primera capa. Luego se buscó con programas en los seis libros y el Muwatta (35,982
   relatos con texto), y los autores leyeron los capítulos que atañen a sus pasos.
3. **Pasos y vías.** Los argumentos con la misma conclusión pasaron a ser un solo paso. A cada paso se le dieron sus vías: lo que una vía enumera
   se necesita en conjunto, y una vía basta.
4. **Pruebas.** El primer dibujo se puso a prueba con comentarios árabes, obras de credo, un segundo etiquetado a ciegas y un
   intento independiente de otro modelo de IA ([independent-check.md](independent-check.md)). Se redibujó varias veces.
   La mayoría de las flechas originales cambiaron.
5. **Los propios libros de las escuelas** se leyeron en los puntos donde la cadena se divide: los registros están en `data/checks/`.
6. **Los capítulos** se escribieron a partir de las fuentes, y corrigieron de nuevo el dibujo donde la evidencia lo exigía.
7. **Revisión.** El texto terminado se atacó en su lógica, sus citas se auditaron frente a las fuentes, y se
   leyó como lo leería un erudito tradicional, un erudito chií y un historiador escéptico.

La escritura nunca se teclea ni se genera. Los versículos se citan por número, se comprueban con el texto congelado del repositorio de islam.museum
y se parafrasean.

## Qué se comprobó y qué no

| Comprobado | No comprobado |
|---|---|
| Todo número de versículo y de hadiz citado existe (con programas) | Que toda cita de versículo y de hadiz esté bien leída: se auditaron 270 por muestreo. Las citas de libros de eruditos se comprobaron una por una donde el libro pudo abrirse |
| Ningún círculo en ninguna lectura (con programas) | Si un erudito trazaría estas flechas |
| Coincidencia con un segundo etiquetado a ciegas en 80 argumentos: 78 % en la raíz principal (kappa 0.69), 81 % en necesitar otra premisa (kappa 0.55) | Coincidencia con lectores humanos |
| Versículos clave frente a comentarios árabes | Cada versículo frente a un comentario |
| Capítulos que atañen a los pasos, en los libros de hadiz | Todo el corpus del hadiz, línea por línea |

Muchos libros árabes se leyeron a través de escaneos leídos por máquina, que contienen errores. Los capítulos dicen dónde una fuente se vio solo a través de
otro autor, y marcan las pocas afirmaciones para las que no se halló fuente.

## Qué lo mejoraría más

- **La revisión de eruditos**, de más de una escuela. Nada más importa tanto.
- Una lectura chií sacada de sus propias obras, con el imamato en su sitio.
- Los argumentos releídos desde el árabe.
- El árabe y los demás idiomas del museo.

El sitio se publica en theory.islam.museum cuando el fundador inicia un despliegue.
