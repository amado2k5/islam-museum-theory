# Datos: sobre qué se apoya la teoría, qué falta y de dónde viene

Inventario del 20 de diciembre de 2026. Los archivos de origen se quedan donde están; ninguno se copia en este repositorio.

## Disponible

| Datos | Tamaño | Dónde | Cómo se usan |
|---|---|---|---|
| Corán, árabe (Tanzil) con traducciones | 6,236 versículos | islam.museum `data/passage/quran-*` | Todo leído, en inglés (Pickthall). El árabe aún no se usa para leer. |
| Hadiz, seis libros y el Muwatta de Malik, árabe | 36,390 entradas numeradas en los archivos (no todas tienen texto) | microSD `hadithapi/` | Buscados en la capa del hadiz; leído cerca del 5 %. |
| Registros de pasajes de hadiz y los Cuarenta | unos 254 registros y 42 relatos | islam.museum | La primera capa del hadiz. |
| Comentarios al Corán, OCR | más de 20 obras | microSD `islam-museum-harvest/books/tafsir/` | Usados para contrastar las lecturas clave. |
| Obras de credo, OCR (al-Tahawiyya y su comentario, al-Ibana, Dar' al-ta'arud, Kitab al-Iman y otras) | 20 carpetas | microSD `islam-museum-harvest/books/aqeedah/` | Usadas para comparar ordenaciones. |
| Teoría del derecho (al-Mustasfa, al-Muwafaqat) | OCR | microSD `books/usul/` | Fuentes para los nodos de obras posteriores. |

El OCR lo hizo la propia cosecha del museo (véase su registro de cosecha). Contiene errores de reconocimiento.

## Falta

| Datos | Por qué importa | Dónde conseguirlos | Estado |
|---|---|---|---|
| Gwynne, *Logic, Rhetoric, and Legal Reasoning in the Qur'an* (2004) | El estudio anterior más cercano | Facilitado por el fundador; se mantiene fuera de este repositorio | Leído, salvo las pp. 31 y 191, que faltan en la copia |
| al-Alma'i, *Manahij al-jadal fi al-Qur'an*; Ibn al-Hanbali, *Istikhraj al-jidal* | Estudios árabes sobre el argumento coránico | escaneo de archive.org; Turath 242 | Leído |
| al-Ghazali, *al-Qistas al-Mustaqim*, completo | Formas de inferencia | ghazali.org | Leído en inglés |
| el credo de al-Nasafi con al-Taftazani; el *Irshad* de al-Juwayni; el *Iqtisad* de al-Ghazali | La ordenación de los pasos según el kalam | Ediciones escaneadas en bibliotecas públicas (archive.org, waqfeya) | Leído en línea en las partes necesarias (Shamela, Turath, archive.org) |
| Calificación de hadices de los cuatro Sunan | Un relato débil no debería sostener una flecha | calificaciones de al-Albani y al-Arna'ut; dorar.net | Las calificaciones registradas en los archivos abiertos de hadiz se dan en los capítulos; dorar.net no se ha usado |
| Corpus Árabe Coránico (gramática palabra por palabra) | Hallar «porque», «para que», «si» en el árabe, no en una traducción | corpus.quran.com (libre, licencia GNU) | No recopilado |
| Fuentes no suníes sobre su propia ordenación (por ejemplo, los cinco principios chiíes) | Necesarias para exponer esas opiniones con justicia | Sus obras primarias | Leído en las partes necesarias (al-Mufid, Ibn Babawayh, al-'Allama al-Hilli y otros); no se ha extraído una lectura aparte |

## Datos abiertos en línea

Examinados el 20 de diciembre de 2026 (`data/checks/open-data.md`, con las licencias tal como se leyeron). No se encontró ninguna anotación abierta de los argumentos
del Corán ni del hadiz. Lo que conviene obtener primero: las etiquetas de palabras del Corpus Árabe Coránico, que marcan propósito, causa
y condición (hace falta una dirección de correo, de modo que una persona debe solicitarlo); QurSim y QurAna para los vínculos entre versículos
(sin licencia indicada); y la base de datos del Tafsir Center (CC BY 4.0).

## No son datos, pero siguen faltando

La revisión de un erudito. Ninguna cantidad de texto la sustituye.
