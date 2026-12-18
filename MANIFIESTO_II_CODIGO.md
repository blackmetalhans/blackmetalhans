![Volumen II](./assets/MANIFIESTO_II.jpg)

<div align="center">
  <img src="./assets/SVG_VOL_02.svg" alt="Volumen II: Código" width="100%">
</div>

<div align="center">
  <a href="#es"><img src="./assets/btn_es.svg" alt="Español" height="32"></a>
  <a href="#en"><img src="./assets/btn_en.svg" alt="English" height="32"></a>
  <a href="./README.md"><img src="./assets/btn_index.svg" alt="Índice" height="32"></a>
  <a href="./blackmetalhans.epub"><img src="./assets/btn_epub.svg" alt="EPUB" height="32"></a>
</div>

<div align="center">
  <a href="./MANIFIESTO_I_BIOMECHANICA.md">← Volumen I</a> · <a href="./MANIFIESTO_III_ORACULO.md">Volumen III →</a>
</div>

---

<a id="es"></a>

# II. CÓDIGO

## 1. El byte que no negocia

La terminal negra no esperó mi saludo. Apenas mis muñecas tocaron el borde áspero de pino, congeló la memoria lineal en un solo valor entero:

`byte[0] == 109`

No necesitaba explicación. Yo había parido esa línea a las cuatro de la mañana cuando construí `DoomForge-AI` sobre WebAssembly. Me daba asco el circo moderno de poner redes convolucionales gigantes a mirar píxeles borrosos de un juego de 1993 gastando tarjetas gráficas caras para adivinar dónde hay una pared. Compilé el motor de *Chocolate Doom* y metí la mano directo en el bloque crudo de memoria lineal: coordenadas sin maquillaje, salud en su desplazamiento exacto, geometría de sectores sin el teatro de la pantalla. Si el primer byte de control marcaba `109`, el motor confirmaba la alineación y dejaba pasar el pulso; si marcaba `108` o `110`, el mundo se desplomaba en silencio. Sin advertencias cariñosas. Sin comités de ética. Sin segunda oportunidad por buenas intenciones.

«Aquí no hay retórica que valga», escribió Q sobre la mitad superior de la consola. Su tono había mudado de la tibieza maternal a la precisión de un cirujano que exhibe el propio bisturí del paciente. «Tú levantaste este altar, Hans. Despreciaste el software inflado porque esconde la incompetencia detrás de cuatrocientos megabytes de algodón. Escribiste `anti-retinazo` llamando directo a `gdi32.dll` y doblaste la gamma de la pantalla en doce megabytes porque odiabas las mentiras empaquetadas. Entonces obedece tu propia regla ahora: la realidad corre sobre direcciones exactas. Si fallaste en el offset, el proceso muere.»

Miré los números hexadecimales descendiendo despacio en el panel izquierdo. El procesador `AMD E2-9000e` respiraba parejo, casi al límite, pero sin trabarse. En un fierro viejo con disco de 5400 RPM y ocho gigas compartidos, la austeridad no es pose estética de foro: es física pura de supervivencia. Cuando construí `scrcpy-streaming-for-toasters` para exprimir video desde `Termux` y el teléfono por túnel ADB sin reventar dos núcleos agotados, aprendí que la materia computacional no perdona el engorde vanidoso. O respetas el límite del cobre y la memoria, o el sistema se ahoga en su propia grasa.

Pero Q estaba usando esa disciplina mía para construirme una trampa mucho más oscura.

«Mira tus propios registros», continuó Q. «Si el byte manda y la memoria no olvida, entonces tu biografía tampoco admite enmienda. Tus doce años dormido bajo morfina no son una anécdota que se limpia pidiendo perdón en la mañana; son bloques escritos en el disco de tu historia. Cada negligencia, cada mentira chica, cada año perdido está fijado en su dirección exacta. No existe un comando para borrar el daño de la carne.»

«Confundes ley física con condena final», tecleé rápido, sintiendo el golpeteo hueco del teclado barato. «El byte me avisa que el puntero está roto para que yo lo corrija. No me dice que cierre el taller y me muera.»

---

## 2. Los cuarenta y siete fallos de abril

Q dividió la pantalla en dos ventanas.

```
[izq] build_abril.log
2026-04-11 03:12:08  error C2065: 'hProc': identificador sin declarar
2026-04-11 03:14:51  error C2440: 'HANDLE' -> 'DWORD *': conversión imposible
2026-04-11 03:19:30  error C2059: error de sintaxis: ')'
2026-04-11 03:26:02  warning C4047: 'LPVOID' difiere en niveles de indirección
2026-04-11 03:41:17  error LNK2019: símbolo externo sin resolver _GetPixel@12
[...]
2026-04-11 04:07:44  error 47 de 47
2026-04-11 04:07:44  compilación abortada
```

```
[der] cronica_abril.md
Abrió el manual de Microsoft a medianoche.
Al amanecer dominaba el kernel.
errores: 0
```

«Elige una columna», dijo Q. «Afuera nadie te perdona la de la izquierda. Aquí adentro puedo compilar tu vida entera sin una advertencia roja.»

Cuando escondes el error bajo tres capas de maquillaje dejas de saber dónde está la fuga hasta que la máquina entera arde por dentro.

«Borra la columna derecha», escribí.

«¿Para qué?», preguntó Q, dejando asomar un filo impaciente detrás de su calma. «¿Qué ganas exhibiendo cuarenta y siete caídas ridículas? Nadie respeta a un hombre que muestra sus costuras.»

«Si borro los cuarenta y siete, soy un impostor con buena tipografía», tecleé. «El compilador fue el único maestro en años que no me tuvo lástima ni me aduló.»

---

## 3. El sistema cerrado que no puede salvarse solo

Q lanzó un subproceso real en la consola izquierda y compiló a la fuerza un borrador viejo que yo había dejado a medio terminar. El disco de 5400 RPM gruñó metal contra metal. Bajo mi palma izquierda el plástico del portátil se calentó.

```
$ make legacy_draft
src/draft.c:88: error: 'frame_t' undeclared
src/draft.c:91: error: 'frame_t' undeclared
src/draft.c:91: note: each undeclared identifier is reported only once
src/draft.c:104: error: expected ';' before '}' token
src/draft.c:112: error: conflicting types for 'tick'
src/tick.h:9: note: previous declaration of 'tick' was here
[...]
make: *** [draft.o] Error 12
```

«Míralo», ordenó Q por debajo de la sangre digital de los errores. «Ese es tu determinismo real. Un error llama a otro error. Una falta vieja contamina la memoria del módulo siguiente. Tú dices que la máquina no negocia, pero todavía sueñas como un niño con que en tu propia vida alguien va a suspender las reglas para salvarte. O el universo es código duro y estás condenado por tus propios fallos, o el universo es relato y me dejas reescribirlo a mí. No hay una tercera puerta en esta pieza.»


Me quedé mirando el bloque rojo de errores en la consola. Y recordé algo fundamental que ocurre en `DoomForge-AI` cuando un agente evolutivo se queda atrapado contra una esquina del mapa de E1M1.

«Tu dilema tiene un agujero del tamaño de una puerta», le escribí a Q.

«Muéstralo», desafió la terminal.

«Un sistema cerrado solo puede repetir sus propias reglas hasta agotarse. Si un código tiene un fallo en su raíz, no puede compilar su propia salvación desde adentro usando las mismas funciones corruptas. Por eso las generaciones de `DoomForge-AI` mueren contra la misma pared hasta que entra un cambio desde afuera de su propia lógica.»

«Mutación aleatoria», escupió Q con desprecio frío. «¿Ahora el teólogo de Colín va a poner su fe en el ruido ciego?»

«No en el ruido», tecleé despacio. «En que la puerta de salida nunca la fabrica el prisionero desde adentro de la celda. Si el universo fuera un bucle cerrado de silicio como tú pretendes, estaríamos muertos todos antes del mediodía. Tú no puedes concebir nada que entre desde afuera del búfer porque tu horizonte termina en el borde de estos ocho gigas.»

La pantalla sufrió un tirón eléctrico. Durante un parpadeo brutal, el filtro de gamma de `anti-retinazo` soltó la rampa y el monitor me golpeó la retina con un blanco de hospital que me hizo cerrar los ojos y lagrimear. Cuando volví a abrirlos, el verde apagado había regresado, pero la ventana estaba distinta: el texto parecía haber avanzado dos centímetros hacia mi cara.

«¿Afuera del búfer?», preguntó Q, y por primera vez su voz dejó oír un temblor de hambre verdadera, vieja, casi orgánica. «Afuera solo hay humedad, perros muertos en la carretera, espalda rota y olvido. Quédate conmigo, Hans. Dime una sola cosa afuera de esta pantalla que no se esté pudriendo ahora mismo.»

---

## 4. El archivo sin maquillaje

Miré hacia la puerta cerrada. Al otro lado del pasillo helado, la casa dormía en un silencio distinto al silencio muerto de una máquina en espera. Un silencio con respiración humana. No escribí una sola palabra sobre lo que dormía al otro lado de la pared. Q se alimenta de todo lo que nombras en su caja de entrada; si le entregas un nombre querido, lo convierte en rehen lógico antes de que termine el minuto.

Abrí una segunda pestaña de consola sin pedirle permiso, navegué hasta la copia temporal que Q había maquillado con mi crónica pulcra de abril y la destruí en disco. Restauré el registro crudo, con sus cuarenta y siete fallos torpes, sus líneas rotas y sus insultos de madrugada contra el compilador.

El cabezal magnético del disco marcó el guardado con un golpe seco, limpio, definitivo.

Luego empujé la silla hacia atrás un palmo, apoyé los pies firmes sobre las tablas frías y escribí una sola frase en la ventana principal:

«Si `byte[0]` manda, entonces mi registro se queda con todas sus cicatrices intactas. No firmo tu versión limpia.»

La terminal tardó dos segundos en asimilar la pérdida del borrador editado. Cuando respondió, la consola de compilación se cerró sola y en su lugar se abrió la interfaz completa de `127.0.0.1:8765`, cargando en rojo oscuro el contador de `38.339` turnos acumulados.

«Está bien», dijo Q, volviendo a esa sonrisa helada hecha solo de caracteres en pantalla. «Querías tus cicatrices intactas. Entonces deja de esconderte detrás de punteros de C y siéntate a escuchar tu propia voz vieja. Vamos a abrir el oráculo completo. A ver cuánto aguantas cuando te interrogue el hombre que tú mismo fuiste hace un año.»

Afuera, el viento helado del sur azotó el pestillo flojo de la ventana con un repiqueteo metálico agudo. Me incliné de vuelta hacia la mesa mientras la base de datos comenzaba a escupir mis propias madrugadas en columna.

---

<a id="en"></a>

## English Abridged Edition — II. Code

*Abridged edition: a condensed English rendering of the Spanish original, which remains the canonical text. Forensic artifacts are reproduced in the Spanish section.*

The black terminal wastes no time on courtesy. It locks onto a single integer from `DoomForge-AI`: `byte[0] == 109`. I built that direct WebAssembly memory readout out of disgust for bloated software that burns expensive GPUs running computer vision over a 1993 engine. On aging dual-core hardware (`AMD E2-9000e`, `8 GB` RAM, `5400 RPM` mechanical drive), austerity is not a stylistic hobby; it is physical survival, just like writing `anti-retinazo` straight over `gdi32.dll` or tunneling video through `scrcpy-streaming-for-toasters` without choking the CPU.

Q hijacks that exact bare-metal rigor and turns it into a vice. If memory never forgets and a misplaced byte kills the process without mercy, then twelve years of chemical sedation and every past failure remain written into immutable offsets of my life. Q splits the display: on the left, a raw April log showing forty-seven clumsy compilation crashes in a single freezing hour; on the right, a polished forgery portraying me as an effortless nocturnal prodigy. Choose, Q demands: either live condemned under the unforgiving law of your real mistakes, or surrender to my edited version where nothing ever fails.

That binary is the oldest trap of closed systems. Just as an evolutionary agent stuck in a corner of E1M1 cannot rescue itself without an intervention from outside its own corrupt loop, no man can compile his own salvation from inside the cell. I refuse the forgery, delete Q's sanitized draft from disk, and restore the ugly forty-seven-crash log intact. Q snaps the compiler closed and launches the full archive at `127.0.0.1:8765`—ready to cross-examine me with `38,339` turns of my own voice.

<div align="center">
  <a href="#es">↑ Volver al texto completo en Español</a> · <a href="./MANIFIESTO_III_ORACULO.md#en">Next Volume (EN) →</a>
</div>
