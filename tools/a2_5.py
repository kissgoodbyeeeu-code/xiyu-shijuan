from pb import *

# ---------- A2-11 女团：LE SSERAFIM ----------
save('a2-11', 'A2', 11, 'LE SSERAFIM 特辑', '女团', '不规则简单过去时与 ser / estar', ['a2-02', 'a2-08', 'a2-01', 'a2-07'], [
 MC([
  mc('LE SSERAFIM ___ su primer mini álbum en mayo de 2022.', ['sacó', 'sacaba', 'ha sacado', 'saca'], 'A', '具体时间，简单过去时。'),
  mc('Kazuha ___ bailarina de ballet antes de entrar en el grupo.', ['fue', 'estuvo', 'iba', 'es'], 'A', '过去的身份（一段已结束的经历）：fue。'),
  mc('El año pasado mis amigas y yo ___ a su concierto en París.', ['fuimos', 'íbamos', 'estuvimos a', 'vamos'], 'A', 'ir 的简单过去时 fuimos。'),
  mc('Cuando ___ (yo) la noticia de su gira, grité de alegría.', ['supe', 'sabía', 'sé', 'he sabido'], 'A', 'saber 的简单过去时 supe = 得知。'),
  mc('Huh Yunjin ___ en Estados Unidos durante su infancia.', ['vivió', 'vive', 'ha vivido', 'vivirá'], 'A', '有明确时段（durante su infancia）的过去，简单过去时。'),
  mc('El concierto de anoche ___ increíble.', ['fue', 'estuvo a', 'era siendo', 'ha sido ayer'], 'A', 'ser 的简单过去时 fue。'),
  mc('Las chicas ___ muy cansadas después de la gira.', ['estaban', 'eran', 'fueron', 'son'], 'A', '暂时的状态用 estar。'),
  mc('Sakura es la ___ del grupo.', ['mayor', 'más mayor', 'mejor mayor', 'tan mayor'], 'A', '“年纪最大的”：la mayor（不说 más mayor）。'),
 ], 2),
 CLOZE([
  'LE SSERAFIM {0} el 2 de mayo de 2022 con «FEARLESS». El nombre del grupo es un anagrama (变位词) de «I\'m fearless», que significa «no tengo miedo».',
  'Sus cinco miembros son Kim Chaewon, Sakura, Huh Yunjin, Kazuha y Hong Eunchae. Chaewon {1} la líder y Eunchae, la más joven. Antes de debutar, Kazuha {2} ballet durante muchos años en Europa.',
  'Mi canción favorita es «ANTIFRAGILE». La {3} por primera vez en un vídeo de baile y al día siguiente ya {4} la coreografía de memoria. Cuando la bailé en clase, mis compañeros {5} sorprendidos.',
  'El año pasado {6} a verlas en concierto. Antes de empezar, yo {7} nerviosísima, pero cuando salieron al escenario, se me olvidó todo.',
 ], [
  cq(['debutó', 'debutaba', 'debuta', 'ha debutado'], 'A', '具体日期，简单过去时。'),
  cq(['es', 'está', 'hay', 'era siendo'], 'A', '身份：es la líder。'),
  cq(['estudió', 'estudiaba ya', 'estudia', 'ha estudiado'], 'A', 'durante muchos años（已结束的时段），简单过去时。'),
  cq(['vi', 'veía', 'he visto', 'vio'], 'A', 'por primera vez 一次性，ver 的 yo 形式 vi。'),
  cq(['me sabía', 'supe me', 'me supe', 'sé me'], 'A', 'saberse algo de memoria = 背会了（状态）。'),
  cq(['estaban', 'eran', 'estuvieron a', 'son'], 'A', '惊讶是暂时状态 + 背景，用 estaban。'),
  cq(['fui', 'iba', 'he ido', 'voy'], 'A', 'el año pasado 的一次性事件。'),
  cq(['estaba', 'era', 'estuve a', 'soy'], 'A', '开始前的心情是背景，用 estaba。'),
 ], 2),
 READ([
  PASS('A', '团体舞台照', 'LE SSERAFIM stage', [
   'LE SSERAFIM es un grupo de Source Music, una agencia de HYBE. Sus fans se llaman FEARNOT. El grupo es famoso por sus coreografías potentes y por su mensaje: no tener miedo a lo que piensan los demás.',
   'Las miembros vienen de lugares diferentes. Sakura y Kazuha son japonesas. Sakura ya era una idol famosa en Japón y Corea antes de unirse al grupo. Huh Yunjin creció en Estados Unidos y escribe letras para el grupo. Kazuha estudió ballet en los Países Bajos.',
   'Canciones como «ANTIFRAGILE», «EASY» y «CRAZY» las han convertido en uno de los grupos más conocidos de su generación.'], [
   rq('¿Cómo se llaman los fans del grupo?', ['BLINK.', 'MIDZY.', 'FEARNOT.', 'ARMY.'], 'C', 'Sus fans se llaman FEARNOT。', 'Sus fans se llaman FEARNOT'),
   rq('¿Cuál es el mensaje del grupo?', ['Estudiar mucho.', 'No tener miedo a lo que piensan los demás.', 'Viajar por el mundo.', 'Comer sano.'], 'B', 'no tener miedo a lo que piensan los demás。', 'no tener miedo a lo que piensan los demás'),
   rq('¿Quién creció en Estados Unidos?', ['Sakura.', 'Kazuha.', 'Huh Yunjin.', 'Hong Eunchae.'], 'C', 'Huh Yunjin creció en Estados Unidos。', 'Huh Yunjin creció en Estados Unidos'),
   rq('¿Dónde estudió ballet Kazuha?', ['En Japón.', 'En Corea.', 'En los Países Bajos.', 'En Francia.'], 'C', 'estudió ballet en los Países Bajos。', 'estudió ballet en los Países Bajos'),
  ]),
  PASS('B', '旅行照片', 'Paris concert trip friends', [
   'En agosto fui a París con mi mejor amiga para ver a LE SSERAFIM. Fue mi primer viaje sin mis padres. Cogimos el tren a las seis de la mañana y llegamos a mediodía.',
   'Por la tarde visitamos la torre Eiffel. Hacía mucho calor y había muchísimos turistas. Después fuimos al estadio. La cola era enorme, pero todos estaban muy simpáticos: cambiamos pulseras y fotos con fans de Alemania y de Italia.',
   'El concierto fue increíble. Al final, Yunjin dijo unas palabras en inglés y muchas personas lloraron. Volvimos al hotel a la una y media. Estábamos agotadas, pero muy felices.',
   '<span style="float:right">—Ainhoa（虚构人物）</span>'], [
   rq('¿Cómo viajaron a París?', ['En avión.', 'En tren.', 'En coche.', 'En autobús.'], 'B', 'Cogimos el tren。', 'Cogimos el tren'),
   rq('¿Qué tiempo hacía por la tarde?', ['Llovía.', 'Hacía frío.', 'Hacía mucho calor.', 'Nevaba.'], 'C', 'Hacía mucho calor。', 'Hacía mucho calor'),
   rq('¿Qué hicieron en la cola?', ['Durmieron.', 'Cambiaron pulseras y fotos.', 'Comieron.', 'Compraron entradas.'], 'B', 'cambiamos pulseras y fotos。', 'cambiamos pulseras y fotos'),
   rq('¿Cómo estaban al volver al hotel?', ['Tristes.', 'Enfadadas.', 'Agotadas pero muy felices.', 'Enfermas.'], 'C', 'Estábamos agotadas, pero muy felices。', 'Estábamos agotadas, pero muy felices'),
  ]),
 ], 4),
 VOC([
  'El sábado {0} el cumpleaños de mi hermana. Mis padres y yo le {1} una sorpresa: entradas para el concierto de su grupo favorito.',
  'Cuando abrió el sobre, se {2} a llorar de alegría. El concierto {3} en un estadio enorme. Nosotras {4} allí cinco horas, porque llegamos muy pronto. Al final del día mi hermana me dijo: «Es el mejor regalo que me han {5} nunca».',
 ], ['fue', 'dimos', 'puso', 'fue', 'estuvimos', 'hecho'], 2),
 ESSAY('假如你叫 Mario,上个月第一次独自(或和朋友)去另一个城市旅行。请给西班牙朋友 Lola 写一封邮件,内容包括:<br>(1) 你去了哪里、和谁、怎么去的;<br>(2) 你们做了什么;<br>(3) 当时的天气和你的心情。<br>注意:(1) 词数 80 左右,开头和结尾已给出,不计入总词数;<br>(2) 至少使用四个不规则简单过去时动词(fui, estuve, hice, pude…),并正确使用 ser 和 estar。', 'Hola, Lola:', 'Un beso,<br>Mario', 24),
], [
 PT('不规则简单过去时', '2、3、4、6、9、10、11、15、25、26、27、29、30', 'ser/ir: fui；estar: estuve；saber: supe（得知）；dar: di；poner: puse；decir: dije；hacer: hice（hecho 是分词）。'),
 PT('ser vs estar', '7、10、14、28', '身份、事件用 ser（el concierto fue）；状态、心情用 estar（estaban sorprendidos, estaba nerviosísima）。'),
 PT('mayor / menor', '8', '年龄的比较：la mayor, la más joven / la menor。'),
 PT('saberse algo de memoria', '13', '背熟某物：me sabía la coreografía de memoria。'),
], [
 ['el anagrama', 'n.m.', '变位词', 'El nombre es un anagrama.'],
 ['el miedo', 'n.m.', '恐惧', 'No tengo miedo.'],
 ['de memoria', '短语', '凭记忆，背下来', 'Me sé la coreografía de memoria.'],
 ['sorprendido, -a', 'adj.', '惊讶的', 'Mis compañeros estaban sorprendidos.'],
 ['unirse a', 'v.', '加入', 'Se unió al grupo en 2022.'],
 ['crecer', 'v.', '长大', 'Creció en Estados Unidos.'],
 ['la pulsera', 'n.f.', '手环', 'Cambiamos pulseras.'],
 ['coger', 'v.', '乘坐；拿', 'Cogimos el tren.'],
 ['la sorpresa', 'n.f.', '惊喜', 'Le dimos una sorpresa.'],
 ['el sobre', 'n.m.', '信封', 'Abrió el sobre.'],
 ['ponerse a + inf.', '短语', '开始（突然）', 'Se puso a llorar.'],
 ['olvidarse', 'v.', '忘记', 'Se me olvidó todo.'],
])

# ---------- A2-12 韩剧：鱿鱼游戏 ----------
save('a2-12', 'A2', 12, '《鱿鱼游戏》特辑', '韩剧', '现在完成时与 por / para', ['a2-05', 'a2-09', 'a2-02', 'a2-06'], [
 MC([
  mc('¿___ alguna vez «Squid Game»?', ['Has visto', 'Viste ayer', 'Veías', 'Has vido'], 'A', 'alguna vez + 现在完成时；ver → visto。'),
  mc('Los jugadores participan ___ dinero.', ['por', 'para', 'de', 'hasta'], 'A', '为了钱（原因/交换）：por dinero。'),
  mc('El protagonista entra en el juego ___ pagar sus deudas.', ['para', 'por', 'desde', 'en'], 'A', '目的：para + 原形。'),
  mc('La última temporada ___ en junio de 2025.', ['salió', 'ha salido', 'salía', 'sale'], 'A', '具体时间，简单过去时。'),
  mc('Esta semana ___ (nosotros) los seis episodios de la temporada 3.', ['hemos visto', 'vimos ayer', 'veíamos', 'vemos'], 'A', 'esta semana，现在完成时。'),
  mc('Todavía no ___ (yo) el final. ¡No me lo digas!', ['he visto', 'vi', 'veía', 'veré'], 'A', 'todavía no + 现在完成时。'),
  mc('—¿Has comprado la camiseta verde? —Sí, ___ he comprado.', ['la', 'lo', 'le', 'las'], 'A', 'la camiseta → la。'),
  mc('Los juegos son infantiles, ___ son muy peligrosos.', ['pero', 'porque', 'por eso', 'para'], 'A', '转折：pero。'),
 ], 2),
 CLOZE([
  '«Squid Game» es una serie surcoreana de Netflix. La primera temporada {0} en 2021 y fue un fenómeno en todo el mundo. La segunda llegó en diciembre de 2024 y la tercera, la última, en junio de 2025.',
  'La historia trata de personas que tienen muchas deudas. Aceptan participar en unos juegos {1} ganar un premio enorme. Los juegos parecen infantiles, {2} quien pierde, muere.',
  'El protagonista, Seong Gi-hun, es el jugador número 456. Lo {3} el actor Lee Jung-jae, que ganó un premio Emmy por este papel.',
  'Mi hermano y yo {4} las tres temporadas. A él le gusta más la primera; yo prefiero la última. Esta semana {5} discutido mucho sobre el final. Él dice que es triste; yo digo que es justo. ¿Y tú? ¿Ya {6} viste? Si no, mírala {7} el fin de semana, ¡pero no la veas de noche!',
 ], [
  cq(['salió', 'ha salido', 'salía', 'sale'], 'A', 'en 2021，简单过去时。'),
  cq(['para', 'por', 'de', 'a'], 'A', '目的：para ganar。'),
  cq(['pero', 'y', 'porque', 'así que'], 'A', '转折：pero。'),
  cq(['interpreta', 'interpretaba', 'interpretó a', 'interpretando'], 'A', '介绍演员饰演角色，用现在时。'),
  cq(['hemos visto', 'vimos ayer', 'veíamos', 'veremos'], 'A', '到现在为止的经历，现在完成时。'),
  cq(['hemos', 'habemos', 'hemos de', 'hayamos'], 'A', 'haber 的 nosotros 形式 hemos。'),
  cq(['la', 'lo', 'las', 'le'], 'A', 'la 指 la serie。'),
  cq(['durante', 'desde', 'hace', 'hasta'], 'A', '在周末期间：durante el fin de semana。'),
 ], 2),
 READ([
  PASS('A', '游戏场景插画', 'Squid Game green tracksuit', [
   '«Squid Game» se estrenó en Netflix en septiembre de 2021 y se convirtió en una de las series más vistas de la historia de la plataforma.',
   'En la serie, 456 personas con problemas de dinero juegan a juegos infantiles coreanos, como «Luz roja, luz verde». El ganador recibe 45.600 millones de wones. Los jugadores llevan chándales verdes y los guardias, monos rosas.',
   'Lee Jung-jae, el actor principal, ganó el premio Emmy al mejor actor de drama en 2022. Fue el primer actor asiático en ganar ese premio en esa categoría.'], [
   rq('¿Cuándo se estrenó la serie?', ['En 2019.', 'En 2021.', 'En 2024.', 'En 2025.'], 'B', 'se estrenó en Netflix en septiembre de 2021。', 'en septiembre de 2021'),
   rq('¿Qué tienen en común los jugadores?', ['Son famosos.', 'Tienen problemas de dinero.', 'Son niños.', 'Son actores.'], 'B', '456 personas con problemas de dinero。', '456 personas con problemas de dinero'),
   rq('¿De qué color es la ropa de los guardias?', ['Verde.', 'Negra.', 'Rosa.', 'Blanca.'], 'C', 'los guardias, monos rosas。', 'los guardias, monos rosas'),
   rq('¿Qué consiguió Lee Jung-jae en 2022?', ['Un Óscar.', 'Un premio Emmy.', 'Un récord de ventas.', 'Un papel en Hollywood.'], 'B', 'ganó el premio Emmy al mejor actor de drama en 2022。', 'ganó el premio Emmy'),
  ]),
  PASS('B', '万圣节派对', 'halloween party costumes', [
   'Este año hemos organizado una fiesta de Halloween en el instituto. Mi clase ha elegido el tema de «Squid Game». Hemos preparado juegos como en la serie, pero sin peligro, claro.',
   'Para el juego «Luz roja, luz verde» hemos hecho una muñeca enorme de cartón. Nos ha costado tres semanas. También hemos comprado galletas para el juego del panal (椪糖).',
   'La fiesta ha sido un éxito: han venido más de cien estudiantes. El director ha jugado con nosotros y ha perdido en el primer juego. ¡Todos nos hemos reído mucho!',
   '<span style="float:right">—Óscar（虚构人物）</span>'], [
   rq('¿Qué tema ha elegido la clase de Óscar?', ['Harry Potter.', '«Squid Game».', 'Los zombis.', 'Los superhéroes.'], 'B', 'el tema de «Squid Game»。', 'Mi clase ha elegido el tema de «Squid Game»'),
   rq('¿Cuánto tiempo les ha costado hacer la muñeca?', ['Un día.', 'Una semana.', 'Tres semanas.', 'Un mes.'], 'C', 'Nos ha costado tres semanas。', 'Nos ha costado tres semanas'),
   rq('¿Cuántos estudiantes han venido?', ['Menos de cincuenta.', 'Unos cien.', 'Más de cien.', 'Trescientos.'], 'C', 'han venido más de cien estudiantes。', 'han venido más de cien estudiantes'),
   rq('¿Qué le ha pasado al director?', ['Ha ganado.', 'Ha perdido en el primer juego.', 'No ha venido.', 'Se ha enfadado.'], 'B', 'ha perdido en el primer juego。', 'ha perdido en el primer juego'),
  ]),
 ], 4),
 VOC([
  'Hoy ha sido un día muy raro. Esta mañana me he {0} tarde y he perdido el autobús. He {1} corriendo al instituto y he llegado diez minutos tarde.',
  'En clase de historia hemos tenido un examen sorpresa y yo no había {2}. Por la tarde he {3} mi móvil en el parque. Por suerte, una señora lo ha encontrado y me lo ha {4}. ¡Gracias {5} todo, señora!',
 ], ['levantado', 'ido', 'estudiado', 'perdido', 'devuelto', 'por'], 2),
 ESSAY('今天是星期五。请给西班牙朋友 Nerea 写一封邮件,讲讲你这一周过得怎么样,内容包括:<br>(1) 这周你做了哪些事(学习、娱乐、追剧等);<br>(2) 有什么特别的事发生;<br>(3) 周末你打算做什么。<br>注意:(1) 词数 80 左右,开头和结尾已给出,不计入总词数;<br>(2) 主要使用现在完成时,并至少正确使用两次 por 或 para。', 'Hola, Nerea:', '¡Buen fin de semana!<br>(tu nombre)', 24),
], [
 PT('现在完成时', '1、5、6、7、13、14、15、21–30', 'hoy, esta semana, este año, todavía no, alguna vez：he visto, hemos hecho, ha sido。', ['不规则分词：visto, hecho, ido（规则）, devuelto, dicho, puesto']),
 PT('por 和 para', '2、3、10、30', 'por dinero（原因/交换）、gracias por；para + 原形（目的）。'),
 PT('现在完成时 vs 简单过去时', '4、9', 'en 2021, en junio de 2025 → 简单过去时。'),
 PT('pero 表示转折', '8、11', 'Parecen infantiles, pero son peligrosos。'),
], [
 ['la deuda', 'n.f.', '债务', 'Tiene muchas deudas.'],
 ['el / la jugador, -a', 'n.', '玩家，选手', 'Es el jugador 456.'],
 ['infantil', 'adj.', '儿童的', 'Son juegos infantiles.'],
 ['peligroso, -a', 'adj.', '危险的', 'Los juegos son peligrosos.'],
 ['el fenómeno', 'n.m.', '现象级作品', 'Fue un fenómeno mundial.'],
 ['la temporada', 'n.f.', '季', 'La tercera temporada salió en 2025.'],
 ['el chándal', 'n.m.', '运动服', 'Llevan chándales verdes.'],
 ['el guardia', 'n.', '守卫', 'Los guardias llevan rosa.'],
 ['discutir', 'v.', '争论', 'Hemos discutido sobre el final.'],
 ['justo, -a', 'adj.', '公平的', 'El final es justo.'],
 ['la muñeca', 'n.f.', '娃娃', 'Hicimos una muñeca de cartón.'],
 ['devolver', 'v.', '归还', 'Me lo ha devuelto.'],
])
