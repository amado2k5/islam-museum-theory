# Experimentos

```bash
python3 scripts/check.py --museum ../islam-museum     # structure, circles, verses; writes layers.md and the figures
python3 scripts/check_text.py --museum ../islam-museum --hadith <folder of hadith data>   # every citation in the chapters
python3 scripts/analyse.py                            # what every reading needs; how much rests on single arrows
./.venv/bin/python scripts/logic.py                   # do key steps follow from their premises? (Z3 solver)
```

## Estructura (81 pasos, 443 argumentos, seis lecturas)

- **Ningún círculo** en ninguna lectura, y todo paso es alcanzable en todas las lecturas.
- **Necesario para la bisagra en todas las lecturas:** la percepción, un mundo ordenado que podría haber sido de otro modo, un Hacedor con el
  saber y el poder para hacerlo, que tiene voluntad y puede dirigirse a las personas, que recitó el texto e hizo la afirmación, que el texto puede
  entenderse y que ningún otro agente oculto lo produjo.
- **Los dos troncos son independientes.** Rechazar al Hacedor no toca el hecho de que recitó el texto e hizo la afirmación,
  y a la inversa. Rechazar el primero derriba 51 de los otros 80 pasos, el segundo 37; 32 necesitan ambos.
- **Sensibilidad.** Se quitó cada paso necesario de cada vía por turno (de 181 a 198 ensayos en cada lectura). El Hacedor sigue
  sosteniendo al menos 43 pasos en cuatro de las seis lecturas. En la lectura asharí y para un lector de hoy, una sola supresión puede reducir
  su peso a 10 o 13, porque entonces otras pruebas ocupan su lugar. Las cifras del texto y de la bisagra son más frágiles: una
  sola flecha quitada en el punto estrecho, de *fue enviado* a *lo que entregó es verdadero*, las deja cerca de nada. Eso es lo que significa una bisagra.

## Lógica

Siete inferencias clave se escribieron como proposiciones y se pusieron a prueba. Todas son válidas, y en cada una toda premisa es necesaria. Eso no dice
nada sobre si las premisas son verdaderas. Muestra cuáles tiene que negar quien objeta.

| Inferencia | La premisa bajo más presión |
|---|---|
| Un Hacedor (52:35) | nada surge de la nada |
| Un solo Hacedor (21:22) | dos dioses entrarían en conflicto |
| Un ajuste de cuentas, desde la justicia (45:21) | un Hacedor justo que deja cuentas sin saldar debe saldarlas después |
| Un ajuste de cuentas, desde el propósito (23:115) | sin un retorno, la creación no tendría rumbo |
| La bisagra, por el signo (2:23, 17:88) | no es de ningún otro agente oculto |
| De enviado a verdadero (4:87) | transmitió el mensaje tal como lo recibió |
| No engaña | el engaño es una deficiencia, y quien no carece de nada no la tiene |
