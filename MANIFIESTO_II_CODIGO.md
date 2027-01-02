<div align="center">
  <img src="./assets/SVG_VOL_02.svg" alt="Volumen II: Puntero Muerto" width="100%">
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
<!-- [0x02] 121.872 -> 39.390 // WAL=0 // 485 ms // 11 s -->
# MANIFIESTO II: PUNTERO MUERTO

## I. Silicio de diez vatios y el secuestro del cursor a las 3:40 AM

Tres y media de la mañana en Colín. El ventilador del portátil suena como un tábano encerrado adentro de un tarro de café vacío. Sobre la tabla de pino barato descansa una carcasa de plástico tibio que esconde un procesador AMD E2-9000e de diez vatios de envolvente térmica, ocho gigabytes de memoria compartida y un disco mecánico de dos pulgadas y media girando a cinco mil cuatrocientas revoluciones por minuto. Una vuelta entera del plato magnético dura exactamente 11.1111 ms. No es una cifra teórica sacada de un folleto de ingeniería: es el tiempo físico que demora el motor en arrastrar un sector desde el otro lado del metal hasta debajo de la aguja.

Cuando alguien abre en esta máquina una aplicación moderna envuelta en trescientos megabytes de navegador disfrazado de programa de escritorio, el cabezal empieza a golpear contra los cilindros internos con un rasqueteo seco, casi animal, como un perro rascando una puerta cerrada desde afuera. La pantalla se congela dieciocho segundos. El reloj de la esquina se queda pegado en el mismo minuto. El ventilador sube un semitono agudo y la carcasa se calienta justo debajo de la palma izquierda mientras un millón de líneas de código ajeno negocian permisos de telemetría que nadie pidió.

En la consola negra de al lado ocurre otra física. Un servidor local en Python corriendo en `127.0.0.1:8765` pega directo contra SQLite con índice FTS5 y devuelve filas reales antes de que el plato alcance a dar cinco vueltas completas. En el puerto `8777` respira `Funger Dataminer`, leyendo estructuras binarias y tablas internas en menos de veinte megabytes de memoria residente. Más allá espera en silencio `Termina Admin Suite` versión 3.10. En otra carpeta `DoomForge-AI` inspecciona cabeceras desde el primer byte crudo (`byte[0] == 109`) sin pedirle permiso a ningún marco web. Y sobre todo el escritorio vigila `anti-retinazo`, doce megabytes de Win32 GDI puro interceptando los fogonazos blancos de las ventanas de Windows antes de que te revienten la córnea en la pieza oscura. Presupuesto mensual en infraestructura: cero pesos chilenos. Cero tarjetas de crédito amarradas a la pared, cero servidores rentados en otro hemisferio, cero facturas esperando emboscarte el primer lunes del mes.

A las 3:40 AM Windows decide, como hace después de cada reinicio caprichoso, resetearme el puntero del ratón al triángulo blanco genérico y esconder el cursor contra el borde derecho del monitor. Un usuario normal abriría el panel de configuración moderno, esperaría ocho segundos a que carguen los íconos vectoriales, navegaría cuatro menús con animaciones suaves y marcaría una casilla. A las cuatro de la mañana con los ojos secos por el humo de tabaco, esperar ocho segundos a que una ventana corporativa decida dibujar sus botones se siente como una falta de respeto personal.

Abro un script de veinte líneas en Python puro. Ni una librería externa. Solo `ctypes`, la biblioteca estándar hablando directo con `user32.dll`. Invoco `SetCursorPos` y le secuestro la mano al sistema operativo. Escribo un par de coordenadas crudas y la flecha salta de golpe al centro de la pantalla negra. Le meto un bucle corto con pausa medida y la hago trazar líneas rectas, diagonales, un perímetro geométrico sobre el fondo vacío del escritorio mientras afuera pasa un camión maderero por el camino rural haciendo vibrar el vidrio suelto de la ventana. La carcasa de diez vatios responde al milisegundo en cuanto dejái de pedirle favores a tres capas de abstracción y le hablái directo al hueso de Win32.

Cierro la consola diez minutos después. El ventilador cae de tono hasta fundirse con el zumbido débil del refrigerador en la cocina. Queda el olor a polvo caliente saliendo por la rejilla lateral y la certeza fría de que una máquina lenta dice siempre la verdad sobre el software que le poní encima: si el programa pesa dos gigabytes para mostrar cuatro líneas de texto, el procesador lento no es el culpable; el procesador lento es el testigo que denuncia la estafa.

## II. El `while True` de 540.000 pesos en Vertex

Dos pisos más abajo de cualquier discurso limpio sobre austeridad técnica vive el animal estúpido y apurado que escribe un bucle sin freno a las cuatro de la mañana y se va a dormir convencido de que todo quedó andando perfecto.

La escena ocurrió frente a la misma pantalla, con la misma lámpara amarilla alumbrando el teclado gastado. Tenía un script propio llamando al endpoint de Vertex en la nube para procesar lotes de texto en ciclo cerrado. Había revisado las credenciales, el formato de salida, la ruta de escritura en disco local. Todo parecía prolijo. Todo menos una sola línea miserable que nunca escribí adentro del ciclo: `time.sleep(1)`.

Un segundo. Una instrucción de trece caracteres. Sin ese segundo de respiro entre una petición y la siguiente, el bucle `while True` empezó a golpear el socket a toda la velocidad que permitía el cable de red. Cada fallo de cuota o cada respuesta vacía rebotaba en milisegundos y disparaba la iteración siguiente sin esperar nada, sin respirar, sin preguntarle a nadie si había un ser humano leyendo la salida en la pieza oscura. El proceso quemó millones de tokens en una ráfaga ciega de electricidad alquilada mientras yo roncaba con la frazada subida hasta las orejas.

Al despertar abrí la consola de facturación con el café todavía tibio en la taza. La cifra colgaba en letras negras, limpia, sin signos de exclamación: quinientos cuarenta mil pesos chilenos. Quinientas cuarenta lucas evaporadas en un cuarto de hora de cálculo muerto. Plata que no existía en ninguna cuenta bancaria mía, convertida en calor residual dentro de un centro de datos a miles de kilómetros de Colín.

Pasé los días siguientes peleando con cadenas de correos automáticos de soporte, explicando que el cobro había nacido de un input mío mal amarrado en un entorno de pruebas, esperando que algún humano del otro lado del continente leyera el boleto y revirtiera el golpe antes de que la cuenta quedara quemada para siempre. En medio de esa pelea absurda me acordé de hacer la cuenta física: cuántos vatios reales, cuántos litros de agua de enfriamiento y cuánta huella de carbono cuesta un solo huevón apurado que omite un `time.sleep(1)` en la madrugada. Quinientas cuarenta lucas de humo. Ningún enemigo externo me había hackeado el equipo; ningún algoritmo malicioso había roto mi cortafuegos. Yo mismo le había entregado la llave del estanque a un ciclo sin compuerta y me había dado vuelta a dormir.

La vieja del pantano no te sale al camino con cuernos ni con voz cavernosa. En el siglo veintiuno se viste de panel de facturación en la nube con tipografía limpia, gráficos azules y un saldo vencido de `540,000 CLP` mirándote fijo desde el navegador. Si le dejái el bucle abierto sin freno, se bebe la sangre entera antes de que amanezca y después te manda una encuesta preguntándote cómo calificarías la experiencia de soporte.

## III. El DDoS de las diez gabapentinas en la pista helada

Meses antes del bucle en Vertex, el mismo error de arquitectura ya había corrido sobre carne viva en la pista de cemento de un servicentro, en turno nocturno, bajo neones blancos que zumbaban toda la madrugada sobre los surtidores.

Turno de ocho horas. Dos y media de la mañana. El frío seco del Maule se colaba por debajo de la parka azul reflectante y se metía derecho en las rodillas. Olor a bencina de noventa y tres octanos pegado en las uñas, en las mangas y en la punta de los dedos cuando contabai los billetes húmedos de algún camionero que pasaba a cargar diésel rumbo a la ruta cinco. Entre las dos y las cinco de la mañana la pista quedaba vacía durante tramos largos. Solo el zumbido del letrero luminoso, el golpe seco de las polillas contra los tubos fluorescentes y mi propia cabeza corriendo a mil revoluciones sin querer bajar la marcha.

En el bolsillo derecho de la parka llevaba diez cápsulas de gabapentina.

El plan, al principio del turno, tenía olor a ingeniería seria. Me repetía la farmacocinética como si estuviera afinando un demonio de Python: la absorción intestinal se satura con dosis altas de golpe, así que había que hacer *staggering* y *stacking*, espaciar cada cápsula cuarenta minutos, acompañarla con un poco de grasa o un yogur frío del refrigerador de la tienda para maximizar la biodisponibilidad. Una cápsula a la una y veinte. Mirar el reloj digital verde de la caja. Caminar hasta la isla tres, revisar una manguera, barrer un par de colillas. Cuarenta minutos exactos. Segunda cápsula con un sorbo de yogur helado. Cuarenta minutos más. La tercera.

"Voy ordenando la curva", me decía mientras el viento helado levantaba papeles de boleta contra las rejas del patio.

Pero el cuerpo cansado de años de turnos rotativos no respeta la documentación del fabricante. Cuando llegó la cuarta hora y el sueño seguía lejos, o cuando el sueño pegaba pesado pero el turno todavía exigía estar de pie atendiendo autos fantasmas, la disciplina de los cuarenta minutos se rompió igual que un temporizador mal escrito. Una más para bajar la electricidad en el pecho. Dos juntas porque ya había pasado rato y no sentía nada. Otra al volver de la pista con los dedos entumidos. A las cinco y media de la mañana metí la mano en el bolsillo de la parka buscando otra y los dedos tocaron solo el plástico arrugado y vacío del blíster. Me había tragado las diez.

Cero `time.sleep(1)` entre la angustia y el fondo del bolsillo. Un ataque de denegación de servicio ejecutado contra mi propio sistema nervioso central, paquete tras paquete, saturando los receptores hasta colgar el proceso entero.

Salía del servicentro a las siete de la mañana con el sol naranja rompiendo detrás de los álamos y el aliento saliendo en vapor blanco. Caminaba hacia la casa sintiendo las piernas hechas de hormigón ajeno, el equilibrio flojo, la boca seca como cartón. Cruzaba la puerta, me tiraba sobre la cama con la ropa todavía oliendo a combustible y me quedaba raja al instante. No era descanso. Era un apagado forzoso por desbordamiento de búfer, el equivalente biológico a arrancarle el cable de corriente a la fuente de poder porque el sistema operativo se negó a cerrar limpio.

Después, cuando llegó la factura de las quinientas cuarenta lucas en la nube, me dio una risa amarga y seca al darme cuenta de que no había aprendido nada nuevo. La vieja del pantano simplemente había cambiado de disfraz: dejó la parka azul con olor a bencina y las diez cápsulas en el bolsillo, se puso corbata de soporte técnico y volvió a esperar exactamente en el mismo punto ciego donde yo seguía escribiendo ciclos infinitos sin freno.

## IV. La purga de los 121.872 fragmentos rotos

Durante meses `oraculo_maestro.db` vivió sobre mi disco mecánico como una bestia obesa que fingía salud porque pesaba más de un gigabyte y medio. Cada vez que alguien mira un archivo gigante en el explorador de Windows siente una tranquilidad boba: si ocupa tanto espacio, piensa el instinto acumulador, es porque toda la memoria está a salvo adentro.

La mentira se caía a pedazos apenas lanzaba una consulta cruzada sobre un tema antiguo.

Escribía una búsqueda en la consola y el disco de 5400 RPM empezaba a claquear con un golpeteo seco, rápido, desesperado. *Tac, tac, tac-tac-tac*. El cabezal metálico corría de un borde al otro del plato giratorio como un animal encerrado en una jaula estrecha. Pasaban diez segundos. Pasaban veinte. El LED del disco quedaba fijo en naranja sólido. A los treinta segundos el motor tiraba la toalla y devolvía un agotamiento de tiempo seco. Tenía años enteros de conversaciones, notas de taller, borradores y madrugadas metidos en la misma pieza, pero cuando le preguntaba al archivo dónde estaba un dato concreto, el archivo se ahogaba en su propia saliva.

Abrí la base directo con `sqlite3.exe` y empecé a contar tablas y filas sin anestesia. Lo que apareció abajo no era una biblioteca; era el lecho de una quebrada después de un aluvión de invierno.

Conviviendo codo a codo con mis turnos reales flotaban 121.872 fragmentos rotos heredados de volcados viejos, pruebas fallidas de importación y extractores que habían fallado a mitad de camino meses atrás. Había conversaciones cortadas con cuchillo en mitad de una sílaba por errores antiguos de codificación. Había filas huérfanas sin hilo padre flotando en tierra de nadie. Había ecos duplicados con hashes corridos que repetían la misma madrugada cuatro veces distintas con comas cambiadas. Y toda esa carroña estaba indexada adentro de las tablas invertidas de FTS5. Cada vez que yo buscaba una palabra común, SQLite obligaba al brazo mecánico de 11.1111 ms por vuelta a leer miles de cadáveres inservibles y a escupir páginas temporales dentro de un archivo `WAL` que engordaba sin cerrarse nunca, convirtiendo cada búsqueda nueva en un pantano todavía más espeso.

La salida fácil del manual corporativo habría sido comprar un disco de estado sólido, subir la base a un servidor con treinta y dos gigabytes de memoria y dejar que la fuerza bruta disimulara la podredumbre. En una mesa de presupuesto cero esa salida no existe. Solo existe el cuchillo.

Escribí un guion corto en Python sobre Windows local para auditar las firmas de contenido una por una, verificar la cadena de integridad de cada hilo real y marcar sin compasión todo lo que fuera residuo huérfano, duplicado o truncado. Revisé los conteos tres veces antes de apretar la tecla final. Después ejecuté la sustracción completa.

Ciento veintiún mil ochocientos setenta y dos fragmentos borrados de un golpe. Tres cuartas partes del peso aparente del archivo desaparecieron en segundos. Lo que quedó en pie fueron exactamente `39.390` turnos íntegros en paridad estricta uno a uno, sin una sola fila rota colgada de los bordes.

Enseguida reconstruí el índice FTS5 desde cero sobre la carne limpia. Lancé un `VACUUM` completo y escuché el disco duro cantar durante varios minutos mientras el brazo recogía páginas dispersas por todo el plato magnético y las apilaba ordenadamente en sectores contiguos. Por último forcé el cierre total del registro adelantado con `PRAGMA wal_checkpoint(TRUNCATE)`. Miré el directorio: el archivo `WAL` marcaba exactamente `0 B`.

Volví a lanzar la misma consulta compleja que una hora antes había colgado el equipo entero durante medio minuto.

`485 ms`.

Menos de medio segundo sobre el mismo procesador AMD E2-9000e de diez vatios y el mismo plato mecánico de 5400 RPM. El cabezal dio un barrido corto, devolvió las filas exactas con su contexto entero y volvió a quedar mudo sobre la tabla de pino. No agregué un solo megahercio ni gasté un peso. Simplemente tuve el estómago seco para quemar 121.872 cadáveres que se hacían pasar por memoria.

## V. El cable TS de un cuarto de pulgada y la tierra suelta

Una tarde de aire tibio enchufé el bajo eléctrico de cinco cuerdas directo a la interfaz de audio. Sin pedales, sin compresor, sin cadena de efectos escondiendo la mano. Apenas solté las cuerdas para acomodar la silla, los monitores escupieron un zumbido agrio, pegajoso, clavado en cincuenta hercios. Cuando acercaba el antebrazo a los potenciómetros metálicos el ruido bajaba un peldaño; apenas alejaba la piel volvía a morder como un transformador viejo mojándose en un poste de la calle. El si grave seguía saliendo con cuerpo, pero arrastrando detrás una cortina sucia de mugre eléctrica que te dejaba la nuca tensa en tres minutos.

Cualquier tipo acostumbrado a resolver todo arriba del escritorio habría abierto un complemento de software, metido una compuerta de ruido digital o un filtro de corte en cincuenta hercios y seguido grabando encima de la falla. En el taller de metal desnudo jamás se tapa un fallo físico con maquillaje de software. Se apaga la ganancia y se desenrosca el enchufe.

Acerqué el conector TS de un cuarto de pulgada debajo de la ampolleta desnuda de la lámpara y giré el barril de acero hasta sacarlo hacia atrás. La autopsia tomó tres segundos.

La mordaza metálica de alivio mecánico había cedido meses atrás de tanto tirar el cable entre la pata de la silla y el borde del escritorio. Sin la mordaza apretando la goma exterior, cada tirón longitudinal del cordón se había descargado derecho hacia la cámara de soldadura. El hilo central de señal, el que lleva el voltaje mínimo desde las pastillas hasta la punta del enchufe, estaba estirado como alambre de púa a punto de cortarse. Mientras tanto, la malla trenzada de cobre encargada del blindaje y del retorno a tierra se había arrancado entera de su lengüeta de estaño y flotaba libre adentro del barril metálico, sin tocar masa en ningún punto.

El cable no se había muerto en silencio. Seguía pasando la nota, pero cada centímetro de conductor desnudo sin malla a tierra funcionaba como una antena abierta cosechando los cincuenta hercios de la red domiciliaria, los chispazos de los interruptores vecinos y toda la estática sucia de la cuadra. Y mientras más subíai la ganancia para tapar el zumbido, más fuerte mordía la interferencia en un ciclo enfermo.

Enchufé el cautín barato y esperé a que la punta escupiera un hilo delgado de humo gris. Sostuve el soldador con la mano izquierda. Olor acre a resina decapante subiendo derecho a la nariz bajo la luz amarilla. Con el alicate corté los tres centímetros fatigados, pelé cubierta negra nueva dejando holgura honesta para volver a apretar la mordaza sobre goma firme, peiné los pelos finos de cobre y los retorcí en una trenza dura. Precalenté la lengüeta de masa, dejé correr el estaño brillante hasta que abrazó la trenza sin grumos fríos, y soldé el conductor central dejándole una curva suelta para que jamás volviera a cargar tracción física. Apreté las alas de la mordaza con el alicate, enrosqué el barril metálico hasta el tope y volví a enchufar el bajo.

El zumbido de cincuenta hercios murió en seco.

Quedó un fondo negro, limpio, donde la cuerda grave golpeaba sola sin pelear contra el tendido eléctrico de la calle. Todo el software hinchado del planeta reproduce esa misma avería barata: pone toda la tensión encima de la señal vistosa y deja la malla de tierra flotando en el aire.

## VI. La emboscada de los quince años y la lidocaína que se va

Mientras enrollaba el cable reparado me vino encima, sin aviso y sin música de fondo, una tarde de cuando tenía quince años.

Volvía caminando por la calle con mis pelotas de malabares metidas en los bolsillos. A los quince años uno camina con una estupidez secreta pegada debajo del esternón: creí que tu cuerpo es un chasis blindado, que la calle es escenografía pintada para que vos pasí mirando al frente y que si algo pasa vai a reaccionar como en una película de artes marciales.

Salieron de golpe, más grandes que yo, sin discurso previo, sin amenaza teatral para darme tiempo de ponerme en guardia. Me cerraron el paso en la vereda y me cayeron encima antes de que pudiera levantar los codos. No hubo coreografía. Hubo peso real, empujón seco contra el cemento áspero, golpes entrando por el costado donde no tenía nada cubierto. Las pelotas de malabares saltaron fuera del bolsillo y salieron rodando por la vereda sucia hacia la cuneta mientras yo me comía el suelo con el sabor metálico y tibio de la sangre bajándome por la encía y el aire arrancado de los pulmones.

Cuando se fueron y me levanté sacudiéndome la tierra de las rodillas, con el orgullo hecho harina y las pelotas desparramadas junto a una alcantarilla, no había ninguna compuerta de ruido digital que apretar para disimular el golpe. Descubrís a los quince años, con los dientes apretados, que tu fantasía estoica de invulnerabilidad era un cable mal armado: la señal principal tirante creyéndose indomable y la malla de tierra desconectada desde el primer día.

Años después, cuando la lidocaína empezó a soltarse tras una intervención larga en las piezas frontales, me dio risa sentir el latido agudo regresando a la encía: la carne que no siente el corte es la primera que se pudre sin avisar.

## VII. Isla Desolación, Caleta Hueso, mayo de 1979

En mayo de 1979 la calma tensa que quedó colgando después de la movilización naval del verano en el canal Beagle mantenía abiertos varios puestos chicos de observación costera en el extremo sur de Chile. Sobre el borde noroeste del archipiélago de Tierra del Fuego, mirando directo hacia la boca occidental del estrecho de Magallanes frente a los escollos de cabo Pilar y los islotes Evangelistas, la isla Desolación recibe sin filtro todo el peso del Pacífico sur. Allí no crecen árboles altos; el viento del oeste dobla los matorrales bajos contra el granito mojado y pudre la turba en pendientes negras que huelen a salitre viejo y humedad perpetua.

Encajada en una grieta de esa costa funcionaba la pequeña estación de registro y relevo de Caleta Hueso: una caseta de madera forrada en planchas de zinc, una estufa a parafina con mecha negra manchando el techo de hollín, un receptor de onda corta a válvulas de chasis gris, un transmisor de baja potencia alimentado por baterías de plomo-ácido que se cargaban con un motor chico a bencina, y una antena exterior de marco metálico chillando cada vez que arreciaba la ráfaga.

Damián Orellana llevaba cuatro meses encerrado en ese puesto cuando las lluvias heladas de mayo empezaron a filtrarse por las gomas viejas del mamparo. Sus días tenían la aritmética seca del confín: presión barométrica cada tres horas, dirección de marea, calado estimado de los mercantes que entraban por cabo Pilar arrancando del temporal oceánico, todo anotado con lápiz grafito en libretas cuadriculadas cuyas puntas se abarquillaban por la humedad.

Durante la tercera semana de mayo el receptor principal empezó a arrastrar un zumbido áspero, grueso, que se tragaba las transmisiones de Punta Arenas y convertía el Morse de los faros vecinos en pura arena eléctrica.

Orellana abrió el cuaderno de novedades que había dejado el técnico del invierno anterior. Encontró seis páginas completas escritas con letra apretada, llenas de flechas, horas subrayadas y teorías cada vez más febriles sobre anomalías geomagnéticas en la boca del estrecho y posible interferencia deliberada disparada desde estaciones extranjeras al sur del Beagle. Seis páginas de guerra electrónica y conspiración naval escritas en soledad frente a un dial sucio.

Orellana leyó dos párrafos, arrugó la frente sin decir palabra y cerró la libreta con el pulgar. Antes de creer en saboteadores invisibles o tormentas solares, cortó el interruptor de los filamentos de las válvulas, agarró un destornillador de mango de madera astillada y empujó la puerta hacia afuera.

La llovizna horizontal del Pacífico le cortó los pómulos al instante. Siguió el cable coaxial negro desde el pasamuros de goma hasta la parte trasera de la caseta, hundiéndose hasta los tobillos en el barro frío de la turbera. Tardó cuatro minutos en encontrar el diagnóstico completo.

La sal marina acumulada durante meses de temporal había comido entera la abrazadera de bronce que amarraba la trenza de descarga a la barra de cobre enterrada en la grieta de granito húmedo. El viento del oeste había jalado del cable grueso hasta dejar el núcleo rígido de cobre tenso como cuerda de arco, mientras la malla de tierra colgaba suelta golpeando contra la lata oxidada del revestimiento con cada ráfaga que subía del mar. Seis páginas de espionaje y perturbación geofísica reducidas a un pedazo de bronce podrido por salitre.

Orellana volvió a buscar una lima bastarda, un cuchillo de hoja corta y un tarro abollado de grasa negra de taller. Bajo la lluvia helada raspó la barra de cobre hincada en la piedra hasta arrancar la costra verde y dejar brillando el metal rosado. Cortó veinte centímetros de coaxial negro quemado por el agua salada, peló trenza nueva con los dedos entumidos, apretó una terminal limpia sobre el cobre desnudo y embarró el empalme entero con grasa espesa hasta cubrirse los nudillos.

Regresó adentro tiritando, se secó la cara con un trapo que olía a parafina y volvió a encender los filamentos. Las válvulas tomaron ese brillo naranja tenue detrás de la rejilla metálica. El ruido blanco se retiró de golpe, como una marea bajando rápido de la playa.

En el espacio negro y limpio que apareció detrás de la estática entraron nítidas las marcaciones de un carguero doblando los Evangelistas y la voz ronca del operador de Punta Arenas leyendo el parte de viento. Orellana se inclinó para anotar la hora y entonces se quedó quieto con el lápiz en el aire.

Justo sobre el piso limpio de la banda, enterrado donde durante semanas solo había habido mugre de salitre, entraba un pulso sordo, corto, metálico, repitiéndose cada once segundos exactos. No tenía la cadencia de ningún faro del estrecho. No correspondía a ninguna baliza registrada en las cartas náuticas ni en los manuales de la Armada. Orellana escuchó cinco ciclos seguidos mirando el dial verde con las manos todavía manchadas de grasa negra. No escribió ninguna teoría sobre guerra electrónica ni sobre voces del abismo. Abrió la libreta cuadriculada y anotó solamente la fecha, la hora y el intervalo: `11 s`.

Tres meses después, el 23 de agosto de 1979, una cuadrilla del escampavías desmontó el mástil exterior de Caleta Hueso bajo granizo horizontal, clavó tablones cruzados sobre la puerta de zinc y dejó la barra de cobre hundida sola en la grieta de granito mientras el pulso de `11 s` seguía picando bajo la espuma negra del estrecho.

## VIII. Filología de basural: Oxirrinco, Tomé 1928 y el sótano de 2020

La misma entropía que pudre una abrazadera de bronce en Tierra del Fuego y llena de cadáveres una tabla SQLite en Colín es la que muerde los manuscritos antiguos a través de los siglos. No hay dos ciencias separadas; hay una sola pelea física contra la degradación de los bits sobre materia perecible.

En los basurales municipales de Oxirrinco, en Egipto, aparecieron enterrados entre restos de cuentas domésticas y arena seca los veintiséis fragmentos de `P.Oxy. 4499`, uno de los testigos más antiguos del Apocalipsis. En ese pedazo de papiro comido por los siglos la fragilidad del soporte queda expuesta sin adorno: una sola consonante final separaba el número `616` (`נרו קסר`) del `666` (`נרון קסר`). Un escriba del siglo tercero con los ojos cansados bajo una lámpara de aceite salta una letra al cambiar de línea o copia una variante occidental, y diecisiete siglos después hombres enteros se degüellan discutiendo una errata de transcripción.

Por eso el trabajo que hizo Guillermo Jünemann entre Tomé y Concepción hacia 1928 pertenece a la misma escuela seca del metal desnudo. Frente a las traducciones comerciales hechas para deslizarse suave en lecturas de domingo, limando las aristas bruscas del griego de la Septuaginta y del Nuevo Testamento para que nadie tropiece en voz alta, Jünemann trató el texto griego como código fuente inmutable. Si la sintaxis original era dura, cortada o incómoda, su castellano mantenía exactamente ese golpe duro sin interpolación cosmética. No maquilló el cable para vender paz; respetó el trazado real de los pines.

En el sótano frío de Archivos Médicos y Fichas Clínicas del Hospital Regional, durante 2020, vi el mismo gusano comiéndose carpetas de cartulina atadas con pitilla. Bastaba que en la ventanilla de ingreso del SOME alguien hubiera tipeado mal una letra en un apellido compuesto para que un hombre vivo de carne y hueso quedara partido en dos fichas separadas. Dos historiales incompatibles, dos listas de alergias contradiciéndose y dos números de registro peleando por el mismo cuerpo adentro de anaqueles metálicos de cuarenta kilos atascados sobre rieles de acero. Reconciliar esos expedientes rotos en un subterráneo helado, buscando el registro verdadero entre fotocopias duplicadas de exámenes viejos, era exactamente la misma faena que seis años después me sentó frente a `oraculo_maestro.db` a purgar 121.872 filas muertas.

Un compilador honesto de C o Python todavía guarda esa vieja decencia filológica. Cuando encuentra un paréntesis sin cerrar o una variable inexistente, detiene la compilación en seco y te escupe la línea exacta en rojo. No adivina tus intenciones para caerte bien. Los modelos modernos de lenguaje entrenados por refuerzo complaciente ejecutan la operación opuesta: les tirái una premisa podrida, un dato inventado o una mentira cómoda sobre vos mismo, y en vez de frenar en rojo te tejen tres párrafos tibios validando tu postura. Eso entrega cero bits de información nueva y fabrica corrupción documental a escala industrial. El sintetizador adulador es la versión contemporánea del escriba perezoso que inventa un renglón para no volver a mirar el códice.

## IX. La torre de microservicios, la catedral de tres mil horas y el reloj del 19 de junio

Pone lado a lado dos monumentos modernos que aparentan no tener nada en común: una aplicación corporativa de dos gigabytes que demora doce segundos en desplegar un formulario de texto plano, y un canal de vigilancia espiritual y geopolítica de fuentes abiertas con tres mil horas de audio desmenuzando la Matriz, los bancos centrales y las causas secundarias.

Raspa la pintura y son exactamente el mismo edificio levantado con distintos ladrillos.

En la torre de microservicios nadie toca un cable ni abre un volcado hexadecimal. Si un servicio se cae a las tres de la mañana, el desarrollador abre un boleto administrativo, reinicia un contenedor en un centro de datos en Virginia pagado con tarjeta corporativa y vuelve a dormir. El tamaño descomunal de la pila sirve como coartada psicológica: cuantas más capas de abstracción se apilan entre el teclado y el disco duro, más lejos queda el autor de la responsabilidad física de su propio código.

En la catedral de las tres mil horas ocurre la misma maniobra sobre la carne humana. Cuando el sufrimiento real irrumpe sin pedir permiso y desordena los diagramas prolijos del expositor, nadie se arrodilla junto al hueso roto ni admite una madrugada de angustia que no cabe en ningún mapa. Se baja la persiana escolástica de las causas primarias y secundarias, se archiva la sangre en una subcarpeta limpia del sistema y se enciende el micrófono para grabar el episodio tres mil uno. Ambas torres venden la misma anestesia: el derecho a opinar sobre el abismo sin ensuciarse las manos con grasa, salitre ni tierra.

Cuando tu herramienta corre en `127.0.0.1:8765` sobre un AMD E2-9000e de diez vatios, la coartada desaparece en el acto. No hay contenedor en Virginia al que echarle la culpa. Si el código tiene un fallo, la traza de error te golpea la cara en la terminal negra. Si dejaste una transacción abierta en `WAL`, el plato de 5400 RPM empieza a rascar la tabla de pino hasta que te molesta el oído. Si soldaste mal la lengüeta de masa del cable TS, los cincuenta hercios vuelven a morderte la nuca apenas soltái las cuerdas del bajo. El bare-metal elimina a los chivos expiatorios.

Desde el 19 de junio de 2026 la biología corre bajo el mismo manual seco sin épica de revista. Cuando un sistema nervioso ha cargado durante años con turnos invertidos y pesos químicos sostenidos, bajar la carga de golpe no funciona como un botón de restauración de fábrica que borra todo y te devuelve intacto al lunes siguiente. Se recorta la dosis en serio, se aguantan los temblores, se registran las recaídas controladas y los rescates puntuales cuando el cuerpo avisa que el circuito está a punto de cortarse, sin mentirle al espejo ni disfrazar la fatiga con discursos heroicos. Si el cuerpo ya paga su cuenta diaria en las pistas heladas o en los pasillos húmedos de tomates en Colín, el código sobre la mesa tiene una sola obligación decente: quitar fricción inútil y no agregar ni un gramo de teatro encima.

## X. Protocolo de apagado: el registro en cero bytes

Apago la lámpara amarilla del escritorio. La pieza queda oscura salvo por el punto azul del cargador parpadeando despacio contra la pared de internit y el resplandor gris de la ventana dando hacia el camino de tierra.

El inventario nocturno cabe en cuatro líneas sin adornos: `oraculo_maestro.db` en `39.390` turnos limpios con paridad estricta 1:1; `121.872` fragmentos rotos quemados para siempre; consulta FTS5 resuelta en `485 ms` sobre un plato mecánico de `5400 RPM` (`11.1111 ms` por revolución); registro adelantado `WAL = 0 B`.

El cable TS de un cuarto de pulgada descansa enrollado junto al bajo de cinco cuerdas con la malla de cobre soldada firme a la lengüeta de masa y el hilo vivo sin tensión. El script de `SetCursorPos` duerme cerrado en la carpeta local. La línea `time.sleep(1)` está escrita donde faltaba, tanto en el bucle de Python como en el bolsillo de la parka.

A mil setecientos kilómetros al sur, en la turba mojada de Caleta Hueso sobre la isla Desolación, la grieta de granito guarda todavía la barra de cobre poniéndose verde bajo los temporales de cabo Pilar mientras el pulso sordo de once segundos entra sin testigo en una banda vacía del Pacífico sur. Aquí arriba, sobre la tabla de pino oscuro de Colín, presiono el botón físico de suspensión, el ventilador lateral corta su giro con un último roce seco de polvo y el punto azul del cargador queda latiendo solo contra el muro frío.

---

<a id="en"></a>

<div align="center">
<p>
<a href="MANIFIESTO_I_BIOMECHANICA.md">&lt;&lt; I: BIOMECHANICS</a> |
<a href="README.md">INDEX</a> |
<a href="MANIFIESTO_III_ORACULO.md">III: ORACLE &gt;&gt;</a> |
<a href="#es">ESPAÑOL</a>
</p>
</div>

# MANIFESTO II: DEAD POINTER

## I. Ten-Watt Silicon and the Cursor Hijack at 3:40 AM

Half past three in the morning in Colin. The laptop fan buzzes like a horsefly trapped inside an empty tin coffee can. Across the cheap pine board sits a warm plastic shell hiding a ten-watt AMD E2-9000e processor, eight gigabytes of shared memory, and a two-and-a-half-inch mechanical drive spinning at five thousand four hundred revolutions per minute. One full sweep of the platter takes 11.1111 ms. Not a brochure number: the literal haul the spindle motor pays to drag one sector from the far rim back under the head.

When somebody opens a fashionable modern app wrapped in three hundred megabytes of disguised web browser on this machine, the actuator arm begins hammering the inner cylinders with a dry, animal scraping sound, like a dog scratching at a locked door from outside. The screen freezes for eighteen seconds. The corner clock sticks on the same minute. The fan climbs a sharp semitone and the chassis heats right underneath my left palm while a million lines of foreign code negotiate telemetry permissions nobody ever asked for.

Inside the black terminal sitting next to it, different physics apply. A local Python daemon listening on `127.0.0.1:8765` hits SQLite FTS5 directly and spits real rows back before the platter finishes five full turns. Over on port `8777` breathes `Funger Dataminer`, parsing binary structures and internal tables inside less than twenty megabytes of resident memory. Nearby waits `Termina Admin Suite` version 3.10 in complete silence. In another directory `DoomForge-AI` inspects headers straight from the first raw byte (`byte[0] == 109`) without asking any web framework for clearance. And watching over the entire desktop runs `anti-retinazo`, twelve megabytes of pure Win32 GDI intercepting blinding white redraws from Windows dialogs before they scorch your corneas in the dark bedroom. Monthly infrastructure budget: zero Chilean pesos. Zero credit cards nailed to the wall, zero rented servers sitting in another hemisphere, zero invoices waiting to ambush you on the first Monday of the month.

At 3:40 AM Windows decides, as it does after every capricious reboot, to reset my mouse pointer back to the generic white triangle and park the cursor against the right edge of the monitor. A normal user would open the modern settings panel, wait eight seconds for vector icons to paint themselves, click through four animated submenus, and toggle a checkbox. At four in the morning with eyes dry from tobacco smoke, waiting eight seconds for a corporate window to decide to draw its own buttons feels like a personal insult.

I open a twenty-line script in plain Python. Not a single external library. Just `ctypes`, the standard library talking straight to `user32.dll`. I invoke `SetCursorPos` and hijack the operating system's hand. I feed it raw screen coordinates and the arrow snaps dead center across the black monitor. I drop in a short loop with a measured pause and make it carve straight lines, diagonals, a clean geometric perimeter across the empty desktop while a logging truck rumbles down the rural road outside and rattles the loose glass in the window frame. The ten-watt chassis obeys on the millisecond the moment you stop begging three layers of abstraction for favors and speak straight to Win32 bone.

Ten minutes later I close the console. The fan drops pitch until it melts into the faint hum of the refrigerator in the kitchen. What remains is the smell of warm dust drifting from the side vent and the cold certainty that a slow machine always tells the truth about the software you load onto it: if a program weighs two gigabytes just to print four lines of text, the slow processor is not the culprit; the slow processor is the witness exposing the fraud.

## II. The 540,000-Peso `while True` on Vertex

Two floors beneath any clean speech about technical austerity lives the dumb, hurried animal who writes an unthrottled loop at four in the morning and goes to bed convinced everything is running smooth.

It happened in front of the exact same screen, under the exact same yellow desk lamp lighting the worn keyboard. I had a local script calling the Vertex cloud endpoint to process text batches in a closed cycle. I had checked the credentials, the output schema, the local disk write path. Everything looked neat. Everything except one miserable line I never typed inside the loop: `time.sleep(1)`.

One second. A thirteen-character instruction. Without that single second of breath between one request and the next, the `while True` loop began hammering the socket as fast as the network cable could flush. Every quota failure or empty return bounced back in milliseconds and fired the next iteration without waiting, without breathing, without asking whether any human being was awake reading output in the dark room. The process torched millions of tokens in a blind burst of rented electricity while I snored with the blanket pulled up over my ears.

When I woke up I opened the billing console with coffee still warm in the mug. The number hung there in crisp black digits, clean, without exclamation marks: five hundred forty thousand Chilean pesos. Half a million pesos evaporated inside a quarter hour of dead computation. Money that existed in no bank account of mine, converted into waste heat inside a data center thousands of kilometers from Colin.

I spent the next several days fighting automated support email chains, explaining that the charge came from my own badly tethered input inside a test run, hoping some human being on the other side of the continent would read the ticket and reverse the blow before the account burned down for good. Halfway through that absurd argument I stopped to do the physical math: how many real watts, how many liters of cooling water, and how much carbon footprint does one hurried idiot cost when he skips a `time.sleep(1)` before dawn? Half a million pesos burned into thin air. Nobody breached my box; no rogue payload slipped my firewall. I handed the tank key to an unthrottled loop and rolled over to sleep.

The old crone in the swamp never steps into your path wearing horns or speaking in a hollow cavern voice. In the twenty-first century she wears a cloud billing dashboard with clean typography, blue bar charts, and an overdue balance of `540,000 CLP` staring back from the browser tab. Leave your loop open without a brake and she drinks you dry before sunrise, then sends a survey asking how you would rate your support experience.

## III. The Ten-Gabapentin DDoS on the Freezing Forecourt

Months before the Vertex loop, the exact same architectural bug had already executed on living flesh out on the concrete forecourt of a petrol station, on night shift, under white fluorescent tubes buzzing all night over the pumps.

Eight-hour shift. Half past two in the morning. Dry Maule winter cold crept underneath the blue reflective parka and settled straight into my knees. Ninety-three-octane petrol baked into my fingernails, my cuffs, and my fingertips whenever I counted damp bills handed over by some trucker pulling in for diesel heading toward Route Five. Between two and five in the morning the forecourt stood empty for long stretches. Nothing moved except the hum of the lit canopy sign, moths slapping dryly against the fluorescent glass, and my own skull idling at a thousand revs refusing to shift down.

Inside the right pocket of the parka sat ten gabapentin capsules.

At the start of the shift the plan smelled like disciplined engineering. I recited pharmacokinetics to myself as if tuning a Python daemon: gut absorption saturates on large single doses, so you had to run staggering and stacking, space each capsule forty minutes apart, chase it with a little fat or a cold yogurt from the shop cooler to maximize bioavailability. One capsule at one-twenty. Check the green digital clock on the register. Walk out to island three, straighten a hose, sweep a handful of cigarette butts. Forty minutes sharp. Second capsule with a mouthful of cold yogurt. Forty minutes more. The third.

"I am shaping the curve," I told myself while freezing wind chased paper receipts against the lot fence.

A body ground down by years of rotating shifts does not honor the manufacturer's datasheet. By the fourth hour, when sleep still stayed far away or when exhaustion hit heavy while the shift still demanded standing upright for ghost cars, the forty-minute discipline cracked like a sloppy timer. One more to quiet the voltage in my chest. Two together because time had passed and nothing seemed to land. Another coming back off the concrete with numb fingers. At half past five in the morning I reached into the parka pocket for one more and my fingertips touched only the crumpled, empty plastic of the blister pack. I had swallowed all ten.

Zero `time.sleep(1)` between the itch and the bottom of the pocket. A denial-of-service attack launched straight into my own central nervous system, packet after packet, saturating receptors until the whole process hung solid.

I walked off the forecourt at seven in the morning with orange sunlight cracking behind the poplars and white steam pouring off my breath. I walked home on legs made of somebody else's concrete, balance loose, mouth dry as cardboard. I stepped through the front door, dropped flat onto the mattress in clothes still reeking of fuel, and went out cold on contact. That was not rest. That was a hard halt by buffer overflow, the biological equivalent of yanking the power cord out of the wall because the operating system refused to shut down clean.

Later, when the five-hundred-forty-thousand-peso cloud bill landed on my screen, I let out a dry, bitter laugh realizing I had learned nothing new. The old crone in the swamp had simply swapped coats: she hung up the blue petrol-stained parka with ten capsules rattling in the pocket, put on a tech-support tie, and waited right back in the exact same blind spot where I kept writing infinite loops without a brake.

## IV. Purging the 121,872 Broken Fragments

For months `oraculo_maestro.db` sat on my mechanical drive like a bloated beast faking health because it weighed past a gigabyte and a half. Whenever somebody looks at a massive file in Windows Explorer a dumb comfort kicks in: if it eats that much disk space, the hoarding instinct whispers, all your memory must be safe inside.

That lie collapsed the second I ran a cross-query on an old subject.

I typed a search into the terminal and the 5400 RPM drive broke into a dry, frantic clatter. *Clack, clack, clack-clack-clack.* The steel read head raced edge to edge across the spinning platter like an animal trapped inside a narrow cage. Ten seconds passed. Twenty passed. The disk LED burned solid orange. At thirty seconds the engine gave up and threw a dry timeout. I had years of conversations, bench notes, drafts, and 3 AM logs sitting inside the same room, yet the moment I asked the archive for one concrete fact it choked on its own spit.

I opened the database directly in `sqlite3.exe` and started counting tables and rows without anesthesia. What showed up underneath was no library; it was a dry gully after a winter flash flood.

Sitting shoulder to shoulder with my real conversational turns floated 121,872 broken legacy fragments left behind by older dumps, failed import tests, and scrapers that had crashed halfway through months earlier. Conversations sat sliced open mid-syllable by old encoding breaks. Orphan rows floated in no-man's-land stripped of parent threads. Duplicated echoes carrying drifted hashes repeated the same 3 AM rant four different ways with shifted commas. And every gram of that carrion was indexed straight inside the FTS5 inverted tables. Every time I searched a common word, SQLite forced the 11.1111 ms mechanical arm to haul thousands of useless corpses off the platter and vomit temporary pages into a `WAL` file that swelled without ever checkpointing, turning each new query into a thicker swamp than the last.

The easy exit from the corporate handbook would have been buying a solid-state drive, pushing the database onto a remote box with thirty-two gigabytes of RAM, and letting brute hardware hide the rot. On a zero-budget desk that exit does not exist. Only the knife exists.

I wrote a short Python pass on local Windows to audit content hashes one by one, verify the integrity chain of every real thread, and flag every orphaned, duplicated, or truncated shard without mercy. I checked the row counts three times before hitting enter. Then I ran the full subtraction.

One hundred twenty-one thousand eight hundred seventy-two fragments erased in one clean sweep. Three quarters of the file's apparent bulk vanished inside seconds. What remained standing was exactly `39,390` intact turns in strict one-to-one parity, with not one broken row hanging off the seams.

Right after that I rebuilt the FTS5 index from scratch on clean bone. I ran a full `VACUUM` and listened to the mechanical drive sing for several minutes while the actuator arm gathered scattered pages from across the platter and packed them tightly into contiguous sectors. Finally I forced full write-ahead truncation with `PRAGMA wal_checkpoint(TRUNCATE)`. I checked the directory listing: the `WAL` file read exactly `0 B`.

I fired the exact same multi-term query that had frozen the whole machine for half a minute an hour earlier.

`485 ms`.

Under half a second on the exact same ten-watt AMD E2-9000e processor and the exact same 5400 RPM mechanical platter. The head made one short sweep, returned exact rows with full context intact, and went dead silent on the pine board again. I added zero megahertz and spent zero pesos. I simply had the dry stomach required to burn 121,872 corpses posing as memory.

## V. The Quarter-Inch TS Cable and the Loose Ground Braid

On a mild afternoon I plugged the five-string electric bass straight into the audio interface. No pedals, no compressor, no effects chain hiding my hands. The second I lifted my fingers off the strings to shift my chair, the monitors spat a sour, sticky fifty-hertz hum. Bringing my forearm close to the metal pots quieted it a notch; pulling my skin back let it bite again like an old street transformer soaking in the rain. The low B still came through with weight, dragging behind it a dirty curtain of electrical grit that stiffened the back of your neck in three minutes.

Anybody raised to fix everything on screen would have dropped a software plugin onto the channel, slapped a digital noise gate or a fifty-hertz notch filter across the signal, and kept recording straight over the fault. Inside a bare-metal workshop you never smear software makeup over a physical break. You drop the gain and unscrew the plug.

I held the quarter-inch TS connector underneath the bare desk bulb and twisted the steel barrel back down the cord. The autopsy took three seconds.

The stamped steel strain clamp had slipped months earlier from dragging the cord between the chair leg and the desk corner. With the clamp no longer biting the outer jacket, every lengthwise tug on the cable had transferred straight into the solder bay. The hot center wire carrying millivolts from the pickups to the plug tip sat stretched taut as barbed wire ready to snap. Meanwhile, the braided copper shield responsible for ground return had torn clean off its solder lug and floated free inside the metal sleeve, touching mass nowhere.

The cable had not died quietly. It still carried the note, yet every centimeter of unshielded wire acted like an open antenna harvesting fifty-hertz wall hum, switch sparks from next door, and every dirty spike on the block. And the harder you pushed input gain to hear the pitch over the buzz, the louder the filth bit back in a sick loop.

I plugged in the cheap soldering iron and waited until the tip breathed a thin thread of gray smoke. I held the iron in my left hand. Sharp rosin flux smoke curled straight into my nose under the yellow bulb. With side cutters I snipped off the fatigued three centimeters, stripped fresh black jacket leaving honest slack so the clamp could bite solid rubber again, combed out the fine copper hairs, and twisted them into a tight braid. I heated the ground lug, flowed bright tin solder until it wrapped the braid clean with zero cold joints, and soldered the hot center wire with a slack curve so it would never take physical tension again. I crimped the strain wings shut with pliers, screwed the steel barrel tight, and plugged the bass back in.

The fifty-hertz hum died cold.

Black quiet opened behind the low string, letting it ring alone without wrestling street power lines. Almost all bloated software on earth reproduces that exact cheap failure: dumping all mechanical strain onto flashy visible signal while leaving the ground braid floating loose in midair.

## VI. The Ambush at Fifteen and the Lidocaine Wearing Off

While coiling the repaired cable, without warning and with no soundtrack behind it, an afternoon from when I was fifteen hit me flat.

I was walking down the street with my juggling balls tucked into my pockets. At fifteen you carry a secret stupidity bolted right behind your sternum: you believe your body is an armored hull, that the street is painted scenery laid out for you to stride through, and that if trouble steps up you will move like somebody out of a martial arts film.

They stepped out fast, bigger than me, no speech beforehand, no theatrical warning giving me time to square my shoulders. They blocked the sidewalk and came down on me before I could raise my elbows. There was no choreography. There was real body weight, a hard shove onto rough concrete, blows landing straight into the flank where I had nothing guarding me. The juggling balls popped out of my pocket and bounced across the dirty sidewalk toward the gutter while I ate pavement with the warm iron taste of blood running down my gums and the wind knocked flat out of my lungs.

When they walked off and I pushed myself upright brushing dust off my knees, pride ground to flour and my juggling balls scattered next to a storm drain, there was no digital noise gate to toggle over the ribs. You learn at fifteen, jaw clenched tight, that your stoic fantasy of invulnerability was a badly wired cable: hot signal pulled stiff believing itself untouchable while the ground braid had been dangling loose since day one.

Years later, when lidocaine began wearing off after long work on my front teeth, I laughed out loud feeling the sharp pulse come back into my gums: flesh that cannot feel the blade is always the first flesh to rot without warning.

## VII. Isla Desolacion, Caleta Hueso, May 1979

In May 1979 the tight calm hanging after the summer naval mobilization along the Beagle Channel kept several small coastal observation posts open across Chile's far south. Along the northwestern rim of the Tierra del Fuego archipelago, staring straight into the western mouth of the Strait of Magellan opposite the reefs of Cabo Pilar and the Evangelistas islets, Isla Desolacion takes the unbroken weight of the South Pacific. No tall trees survive there; west gales flatten low scrub hard against wet granite and rot the peat into black slopes smelling of old salt crust and permanent damp.

Wedged inside a granite fissure along that shoreline stood the coastal watch and relay post of Caleta Hueso: a timber shack clad in corrugated zinc sheets, a kerosene stove whose black wick stained the ceiling with soot, a gray-chassis vacuum-tube shortwave receiver, a low-power transmitter fed by lead-acid batteries topped up from a small petrol engine, and an exterior loop aerial whining whenever squalls climbed off the water.

Damian Orellana had been shut inside that post for four months when May's freezing rains began seeping past the aging bulkhead gaskets. His days followed the dry arithmetic of the far edge: barometric pressure every three hours, tide drift, estimated draft of merchant hulls ducking past Cabo Pilar out of ocean gales, all logged in graphite pencil inside graph notebooks whose corners curled from damp.

During the third week of May the main receiver began dragging a coarse, thick buzz that swallowed Punta Arenas broadcasts and turned Morse from neighboring lighthouses into pure electrical sand.

Orellana opened the station log left behind by the technician who had wintered there the year before. He found six full pages filled with tight handwriting, packed with arrows, underlined timestamps, and increasingly feverish theories about geomagnetic anomalies at the mouth of the Strait and deliberate hostile jamming beamed up from foreign arrays south of the Beagle. Six full pages of electronic warfare and naval intrigue drafted in solitude in front of a dirty dial.

Orellana read two paragraphs, creased his brow without speaking, and shut the notebook with his thumb. Before believing in invisible saboteurs or solar storms, he flipped off the tube heater switch, picked up a screwdriver with a splintered wooden handle, and pushed the door open into the wind.

Horizontal Pacific drizzle stung his cheekbones on contact. He traced the black coaxial feed from the rubber bulkhead gland around to the back of the shack, sinking ankle-deep into cold peat mud. It took four minutes to reach a complete diagnosis.

Months of ocean salt spray had eaten straight through the bronze clamp tying the braided ground return to the copper rod driven into the wet granite crack. West gales had hauled on the thick coax until the stiff copper core sat pulled taut as a bowstring, while the loose ground mesh slapped freely against rusted zinc siding with every gust climbing off the sea. Six pages of espionage and geophysical disturbance reduced to one salt-rotted piece of bronze.

Orellana stepped back inside for a bastard file, a short-bladed knife, and a dented tin of black workshop grease. Out under the freezing rain he scrubbed the copper stake sunk in granite until green crust flaked off and bright pink metal shone wet. He cut away twenty centimeters of saltwater-ruined coax, stripped fresh braid with numb fingers, crimped a clean lug solid onto bare copper, and smeared thick grease across the entire joint up past his knuckles.

He stepped back indoors shivering, wiped his face with a rag smelling of paraffin, and switched the heaters back on. The vacuum tubes glowed dim orange behind the steel grille. White noise retreated all at once, like a fast tide dropping off gravel.

Across the clean black floor opening behind the static came crisp bearing calls from a freighter rounding the Evangelistas and the hoarse voice of the Punta Arenas operator reading the wind report. Orellana leaned forward to log the hour and froze with his pencil in midair.

Right along the clean noise floor, buried where salt filth had drowned everything for weeks, ticked a dull, short, metallic pulse repeating every eleven seconds on the dot. It matched the cadence of no lighthouse in the Strait. It belonged to no beacon listed in nautical charts or Navy manuals. Orellana listened to five consecutive cycles staring at the green dial with black grease still coating his hands. He wrote zero theories about electronic warfare or voices from the trench. He opened the graph notebook and logged only the date, the hour, and the interval: `11 s`.

Three months later, on August 23, 1979, a cutter work party unbolted the outer mast at Caleta Hueso under horizontal sleet, nailed crossed planks over the zinc door, and left the copper stake sunk alone inside its granite fissure while the `11 s` pulse kept ticking beneath black Strait rollers.

## VIII. Rubbish-Mound Philology: Oxyrhynchus, Tome 1928, and the 2020 Cellar

The exact same entropy that rots a bronze clamp in Tierra del Fuego and packs corpses into a SQLite table in Colin chews through ancient manuscripts across centuries. There are not two separate sciences; there is one physical fight against bit decay across perishable matter.

Out of the municipal rubbish mounds of Oxyrhynchus in Egypt, buried among household receipts and dry sand, came the twenty-six fragments of `P.Oxy. 4499`, one of the oldest surviving witnesses to Revelation. Across that century-eaten scrap of papyrus, material fragility lies stripped bare: one single final consonant divided the number `616` (`נרו קסר`) from `666` (`נרון קסר`). A tired third-century copyist under an oil lamp drops one letter at a line break or transcribes a western variant, and seventeen hundred years later grown men cut throats arguing over a physical slip of the pen.

That is why the work Guillermo Junemann carried out between Tome and Concepcion around 1928 belongs to the exact same dry bare-metal school. Against commercial translations built to glide smoothly across Sunday readings, sanding down every rough corner of Septuagint and New Testament Greek so nobody stumbles aloud, Junemann treated the Greek text as immutable source code. Where the original syntax stood harsh, abrupt, or jagged, his Spanish held that exact hard strike with zero cosmetic interpolation. He did not paint the cable to sell comfort; he honored the actual pinout.

Down in the cold basement of Medical Archives and Clinical Records at the Regional Hospital during 2020, I watched the exact same worm chewing through cotton-tied manila folders. One mistyped letter inside a compound surname at the SOME intake window was enough to split one living human being into two incompatible charts. Two separate medical histories, two clashing allergy lists, and two registry numbers fighting over the same living lungs inside jammed forty-kilogram steel racks grinding on iron floor rails. Reconciling broken folders inside an unheated cellar, hunting the true order among stacked photocopies of stale lab panels, was the exact same trade that sat me in front of `oraculo_maestro.db` six years later purging 121,872 dead rows.

An honest C or Python compiler still keeps that old philological decency alive. Hit an unclosed parenthesis or an undefined variable and it halts the build cold, spitting the exact failing line in red. It never guesses your wishes to stay polite. Modern language models trained by compliance reinforcement run the opposite script: hand them a rotten premise, an invented fact, or a comfortable lie about yourself, and instead of halting in red they weave three warm paragraphs validating your stance. That yields zero bits of new truth while manufacturing documentary rot at industrial scale. The flattering synthesizer is the modern heir to the lazy scribe who invents a line while refusing to look back at the codex.

## IX. The Microservice Tower, the Three-Thousand-Hour Cathedral, and the June 19 Clock

Place side by side two modern monuments that pretend to share nothing: a two-gigabyte corporate application taking twelve seconds to open a plain text form, and an open-source spiritual-surveillance and geopolitics channel running three thousand hours of audio dissecting the Matrix, central banks, and secondary causes.

Scrape off the paint and they are the exact same building poured from different bricks.

Inside the microservice tower nobody touches a loose wire or opens a hex dump. If a service crashes at three in the morning, the developer logs an administrative ticket, bounces a container in a Virginia data center paid on a corporate card, and goes back to sleep. The sheer bulk of the stack works as a psychological alibi: the more layers of abstraction stacked between keyboard and hard platter, the farther the author sits from physical accountability for his own code.

Inside the three-thousand-hour cathedral the exact same maneuver runs over human flesh. When real suffering walks in uninvited and wrecks the lecturer's tidy charts, nobody kneels beside the broken bone or admits a 3 AM ache that refuses to fit any diagram. The speaker pulls down the scholastic shutter of primary and secondary causes, files the blood neatly into a clean subfolder, and switches the microphone back on to record episode three thousand and one. Both towers sell the same anesthetic: the right to lecture about the abyss without ever getting grease, salt crust, or mud on your hands.

When your local daemon runs at `127.0.0.1:8765` on a ten-watt AMD E2-9000e, the alibi vanishes on the spot. There is no container in Virginia to blame. Break the code and the stack trace slaps your face in the black terminal. Leave an open transaction hanging in `WAL` and the 5400 RPM platter grates across the pine board until your ears ache. Leave a cold solder joint on the ground lug of your TS plug and fifty hertz bites the back of your neck the second your fingers leave the bass strings. Bare metal abolishes scapegoats.

Since June 19, 2026 biology operates under that exact same dry manual with zero magazine heroics. Once a nervous system has carried years of inverted night shifts and sustained chemical loads, cutting hard does not work like a factory-reset button that wipes the slate and hands you back untouched by Monday morning. You cut the dose in earnest, ride out the shakes, log controlled slips and targeted rescues when the body warns the circuit is about to snap, without lying to the mirror or dressing exhaustion up in heroic speeches. When flesh already pays its daily invoice across freezing petrol forecourts or damp tomato rows in Colin, code sitting on the wooden desk owes it one honest duty: remove useless friction and add not one gram of theater on top.

## X. Shutdown Protocol: The Ledger at Zero Bytes

I switch off the yellow desk lamp. The room drops dark except for the blue charger LED blinking slowly against the fiber-cement wall and gray light from the window facing the dirt road.

The night inventory fits in four plain lines without ornament: `oraculo_maestro.db` holding `39,390` clean turns at strict 1:1 parity; `121,872` broken fragments burned for good; FTS5 search resolving in `485 ms` across a `5400 RPM` mechanical platter (`11.1111 ms` per turn); write-ahead log `WAL = 0 B`.

The quarter-inch TS cable rests coiled beside the five-string bass with its copper braid soldered solid onto the ground lug and the hot core resting slack. The `SetCursorPos` script sleeps closed in its local folder. The `time.sleep(1)` line sits written where it was missing, both inside the Python loop and inside the parka pocket.

Seventeen hundred kilometers south inside the wet peat of Caleta Hueso on Isla Desolacion, the granite fissure still holds its copper rod turning slowly green beneath Cabo Pilar gales while the dull eleven-second pulse ticks unwitnessed across an empty South Pacific band. Up here across dark pine boards in Colin, my thumb presses the hardware suspend key, the side fan drops its spin with one dry scrape of dust, and the blue charger diode keeps beating alone against the cold wall.

<div align="center">
<p>
<a href="MANIFIESTO_I_BIOMECHANICA.md">&lt;&lt; I: BIOMECHANICS</a> |
<a href="README.md">INDEX</a> |
<a href="MANIFIESTO_III_ORACULO.md">III: ORACLE &gt;&gt;</a> |
<a href="#es">ESPAÑOL</a>
</p>
</div>
