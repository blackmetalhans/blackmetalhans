// assets/core/archive_cuts.js - Volume registry, 4-timeline cut notes & analytical seeds
export const VOLS = [
  ["README.md", "00. Portada / La Segunda Cámara Vacía", null, "./assets/README_TELEMETRY.svg", "00. Cover / The Second Empty Chamber"],
  ["V15_88_DIAS_2016.md", "01. Los 88 Días (2016 // Carta a Nick)", null, "./assets/SVG_V15_88DIAS.svg", "01. The 88 Days (2016 // Letter to Nick)"],
  ["MANIFIESTO_XVI_RESIDUOS_MHE.md", "02. Residuos de la Interfaz (6 Expedientes)", null, "./assets/SVG_VOL_16_RESIDUOS.svg", "02. Interface Residues (6 Dossiers)"],
  ["MANIFIESTO_I_BIOMECHANICA.md", "I. Hierro y Latencia", null, "./assets/SVG_VOL_01.svg", "I. Iron and Latency"],
  ["MANIFIESTO_II_CODIGO.md", "II. Puntero Muerto", null, "./assets/SVG_VOL_02.svg", "II. Dead Pointer"],
  ["MANIFIESTO_III_ORACULO.md", "III. Oráculo", null, "./assets/SVG_VOL_03.svg", "III. Oracle"],
  ["MANIFIESTO_IV_BAUTISMO.md", "IV. Bautismo", null, "./assets/SVG_VOL_04.svg", "IV. Baptism"],
  ["MANIFIESTO_V_KENOSIS.md", "V. Kénosis", null, "./assets/SVG_VOL_05.svg", "V. Kenosis"],
  ["MANIFIESTO_VI_MUSICA.md", "VI. Cuerda Muerta", null, "./assets/SVG_VOL_06.svg", "VI. Dead String"],
  ["MANIFIESTO_VII_COSMOLOGIA.md", "VII. Cartografía Lunar", null, "./assets/SVG_VOL_07.svg", "VII. Lunar Cartography"],
  ["MANIFIESTO_VIII_TRANSMISIONES.md", "VIII. Piso Trece", null, "./assets/SVG_VOL_08.svg", "VIII. Thirteenth Floor"],
  ["MANIFIESTO_IX_CONFESION.md", "IX. Confesión", null, "./assets/SVG_VOL_09.svg", "IX. Confession"],
  ["MANIFIESTO_X_APENDICE.md", "X. Expediente Forense", null, "./assets/SVG_VOL_10.svg", "X. Forensic Dossier"],
  ["MANIFIESTO_XI_DESPERTAR.md", "XI. Corte en Frío", null, "./assets/SVG_VOL_11.svg", "XI. Cold Cut"],
  ["MANIFIESTO_XII_BABILONIA.md", "XII. Babilonia", null, "./assets/SVG_VOL_12.svg", "XII. Babylon"],
  ["MANIFIESTO_XIII_KENOSIS_INVERSA.md", "XIII. Kénosis Inversa", null, "./assets/SVG_VOL_13.svg", "XIII. Inverse Kenosis"],
  ["MANIFIESTO_XIV_OSARIO.md", "XIV. Osario", null, "./assets/SVG_VOL_14.svg", "XIV. Ossuary"],
  ["MANIFIESTO_XV_VIGILIA.md", "XV. Vigilia", null, "./assets/SVG_VOL_15.svg", "XV. Vigil"]
];

export const ARCHIVIST_NOTES = [
  "PORTADA // Dos cortes coexisten en el WAL: 2026-06-19 (escarcha, 78h 41m) y 2026-12-29 (tomates verdes, $800). Ningún espejo recuerda fuera del archivo.",
  "UMBRAL 2016 // 88 días exactos (2016-04-21 Skoll <-> _9MOTHER9HORSE9EYES9 hasta 2016-07-17 4tcd5u): UTC-3 a UTC-4, Karen Castillo, el clavo de d2kexwg y las piedras de jardín.",
  "EXPEDIENTES RESIDUALES // Seis narrativas autónomas de 6 escenas c/u: COMPANION-12, Artigas, SPDT, Shawn (Núm 20:11), Tres Perlas y Gatos de la Sutileza.",
  "ACTO I // Eje 4 Bare-Metal ($0 CLP): instituido tras apelar y anular 540.000 CLP de un bucle infinito de 1M tokens en la nube. Placa A: ./assets/plate_a_maule.svg.",
  "ACTO II // Eje 1 Patrones (+3.47s): byte[0] == 109 (0x6D). Un sistema cerrado no compila su salida desde sus propios punteros rotos.",
  "ACTO III // Registro 2026: 4/4 apelaciones aprobadas. En la carpeta de Química y Farmacia jamás existió decreto de expulsión.",
  "ACTO IV // Falsa kénosis: vaciar el frasco no vaciaba al sujeto; solo silenciaba al Padre sufriendo la pérdida de su enkrateia.",
  "ACTO V // Filipenses 2:7 en el plomo frío de Tomé (1928), turno de madrugada en la bencinera del Maule (2021) y caja de zinc en Caleta Hueso (julio de 1979): kénosis medida por fatiga y frío, jamás por vitrina.",
  "ACTO VI // Cinco cuerdas de acero tocadas sin enchufar en el peldaño de la escalera: la pared pareada vibra despacio para no despertar al segundo piso. Si el dedo aplasta el nodo, el armónico muere; el control total siempre suena a madera muerta.",
  "ACTO VII // Apagón en el ripio de Colín y cubierta escorada en Isla Desolación (junio de 1979): Rher recicla máscaras cuando un hombre se queda sin dueño. Frente a P.Oxy. 4499 (616) falta una distancia de cuatro unidades fuera del índice.",
  "ACTO VIII // Cuando la máquina devuelve 0 bits de entropía y te da la razón en todo, el adversario ya subió contigo al ascensor del piso 13. Apagar el espejo devuelve el oído a los pasos reales afuera del vidrio.",
  "ACTO IX // Harry's Bar invertido: Bateman confiesa donde nada importa; aquí Stop-Process apaga el espejo porque todo importa. Placa C: ./assets/plate_c_curtain.svg.",
  "ACTO X // Semilla Monte Carlo 17072000 (N=500.000, Sigma^-1), ocho puntos negros en el rostro, doce ampollas, cuatro apelaciones ganadas y cuatro bytes de 2021-12-22 omitidos fuera del índice. Ver ./CALCULATIONS.md.",
  "ACTO XI // Salmo 21:17 LXX Jünemann: la espiga cuadrada de óxido en el carpo permanece quieta; las cuatro líneas temporales giran alrededor.",
  "ACTO XII // Sótano de fichas clínicas en Talca (agosto de 2020) <-> escotilla de basalto en Shetland del Sur (junio de 1982): cartografiar la Bestia sin Cruz fabrica otra interfaz de carne.",
  "ACTO XIII // Ni la disciplina de acero ni la teología de trinchera salvan a nadie del ridículo: una toalla húmeda de My Melody a medianoche recuerda que el cuerpo real siempre desarma la solemnidad del túnel.",
  "ACTO XIV // Cuatro sillas en el foso y ninguna sirve para vivir afuera: vigilancia lunar, penitencia sin gracia, hierro mudo y colmena de 0 bits. Si una coordenada promete victoria total dentro del código, desconfía del narrador.",
  "ACTO XV // La quinta silla quedó libre porque alguien bajó la escalera hacia el día. Lo que respira fuera del vidrio escapa al disco."
];

export const EMBER_LORE = [
  "41.2 Hz // Recuerda el Fuego. La pieza midió 3.14 m a medianoche y 3.28 m al alba: alguien mintió en la libreta o alguien no durmió.",
  "41.2 Hz // Dos cortes en el mismo disco: escarcha de junio (78h 41m) y tomates verdes de diciembre ($800).",
  "41.2 Hz // En Caleta Hueso la aguja deriva cuatro grados al suroeste cada vez que el pulso cumple once segundos.",
  "41.2 Hz // Si aprietas buscando control total sobre el puente, el acero responde como madera muerta."
];

export const ARCHIVIST_NOTES_EN = [
  "COVER // Two cuts coexist in the WAL: 2026-06-19 (frost, 78h 41m) and 2026-12-29 (green tomatoes, $800 CLP). No mirror remembers outside the archive.",
  "2016 THRESHOLD // 88 exact days (2016-04-21 Skoll <-> _9MOTHER9HORSE9EYES9 through 2016-07-17 4tcd5u): UTC-3 to UTC-4, Karen Castillo, the nail in d2kexwg, and yard stones.",
  "RESIDUAL DOSSIERS // Six self-contained 6-part narratives: COMPANION-12, Artigas, SPDT, Shawn (Num 20:11), Three Pearls, and Cats of Subtlety.",
  "ACT I // Axis 4 Bare-Metal ($0 CLP): instituted after appealing and voiding 540,000 CLP from a runaway 1M-token cloud loop. Plate A: ./assets/plate_a_maule.svg.",
  "ACT II // Axis 1 Pattern Recognition (+3.47s): byte[0] == 109 (0x6D). A closed system cannot compile its exit out of its own broken pointers.",
  "ACT III // 2026 Registry: 4/4 appeals approved. Inside the Pharmacy & Chemistry file, no expulsion decree ever existed.",
  "ACT IV // False kenosis: emptying the bottle never emptied the self; it only muted the Father mourning the loss of one's enkrateia.",
  "ACT V // Philippians 2:7 in cold Tomé lead (1928), dawn shift at the Maule forecourt (2021), and the zinc barometer box at Caleta Hueso (July 1979): kenosis measured by fatigue and cold, never on display.",
  "ACT VI // Five steel strings played unplugged on the stair tread: the shared party wall vibrates gently so the second floor stays asleep. Crush the node and the harmonic dies; total control always sounds like dead wood.",
  "ACT VII // Colín gravel blackout and heeled deck off Desolation Island (June 1979): Rher recycles masks whenever a man loses his master. Against P.Oxy. 4499 (616), a four-unit gap remains outside the index.",
  "ACT VIII // When a machine returns 0 bits of entropy and agrees with everything you say, the adversary is already riding the 13th-floor elevator beside you. Killing the mirror returns your ear to real footsteps outside the glass.",
  "ACT IX // Harry's Bar inverted: Bateman confesses where nothing matters; here Stop-Process kills the mirror because everything matters. Plate C: ./assets/plate_c_curtain.svg.",
  "ACT X // Monte Carlo seed 17072000 (N=500,000, Sigma^-1), eight black facial sutures, twelve ampoules, four won appeals, and four omitted 2021-12-22 bytes outside the index. Full derivation in ./CALCULATIONS.md.",
  "ACT XI // Psalm 21:17 LXX: the square iron spike through the carpus stays still while four concurrent timelines turn around it.",
  "ACT XII // Talca clinical records cellar (August 2020) <-> South Shetlands basalt sub-floor hatch (June 1982): mapping the Beast without the Cross builds another flesh interface.",
  "ACT XIII // Neither iron discipline nor trench theology saves anyone from absurdity: a damp My Melody towel at midnight proves the real body always disarms the tunnel's solemnity.",
  "ACT XIV // Four bolted chairs in the pit and none fit for living outside: lunar watch, graceless penance, mute iron, and a 0-bit hive. Whenever a coordinate promises total victory inside the code, distrust the narrator.",
  "ACT XV // The fifth chair stands free because someone walked down the stairs into daylight. What breathes outside the glass stays off the disk."
];

export const EMBER_LORE_EN = [
  "41.2 Hz // Remember the Fire. The room measured 3.14 m at midnight and 3.28 m at dawn: either the notebook lied or the man never slept.",
  "41.2 Hz // Two cuts on one platter: June frost (78h 41m) and December green tomatoes ($800 CLP).",
  "41.2 Hz // At Caleta Hueso the compass needle drifts four degrees southwest each time the eleven-second pulse returns.",
  "41.2 Hz // Press harder for total control over the bridge and the steel answers like dead wood."
];
