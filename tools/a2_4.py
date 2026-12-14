from pb import *

# ---------- A2-09 男团：CORTIS ----------
save('a2-09', 'A2', 9, 'CORTIS 特辑', '男团', '现在完成时与比较级', ['a2-05', 'a2-07', 'a2-01', 'a2-11'], [
 MC([
  mc('CORTIS ___ en agosto de 2025.', ['debutó', 'ha debutado', 'debutaba', 'debuta'], 'A', '具体时间用简单过去时。'),
  mc('¿___ alguna vez su canción «GO!»?', ['Has escuchado', 'Escuchabas', 'Escuchaste ya', 'Escuchas'], 'A', 'alguna vez 问经历，现在完成时。'),
  mc('Este año los cinco miembros ___ muchas canciones.', ['han escrito', 'han escribido', 'escribían', 'escriben ya'], 'A', 'escribir 的过去分词不规则：escrito。'),
  mc('Martin es mayor ___ Keonho.', ['que', 'como', 'de', 'tan'], 'A', 'mayor que：比……大。'),
  mc('Es el grupo ___ joven de su agencia.', ['más', 'muy', 'tan', 'menos de'], 'A', '最高级：el grupo más joven de…'),
  mc('Todavía no ___ (yo) su concierto en directo.', ['he visto', 'vi', 'veía', 'he vido'], 'A', 'todavía no + 现在完成时；ver → visto。'),
  mc('Los miembros ___ a la creación de sus vídeos.', ['se dedican', 'dedican', 'se dedica', 'dedicándose'], 'A', 'dedicarse a，主语复数。'),
  mc('Su álbum se vendió ___ rápido que el de otros grupos nuevos.', ['más', 'mejor', 'tan', 'muy'], 'A', 'más + 副词 + que。'),
 ], 2),
 CLOZE([
  'CORTIS es un grupo de cinco chicos de BigHit Music: Martin, James, Juhoon, Seonghyeon y Keonho. Es el primer grupo masculino de la agencia desde TXT, que {0} en 2019.',
  'El nombre viene de «Color Outside the Lines» (在线条之外涂色), que también es el título de su primer álbum. La idea es pensar con libertad y no {1} las reglas de siempre.',
  'Lo más especial de CORTIS es que los miembros no solo cantan y bailan: también {2} canciones, crean coreografías y ayudan a dirigir sus vídeos. Por eso la agencia los llama un «equipo de jóvenes creadores».',
  'Desde su debut, el grupo {3} muchos récords para un grupo nuevo. Su álbum {4} en el puesto 15 de la lista Billboard 200. Este año yo {5} su música casi todos los días. Mi hermano dice que su estilo es {6} original que el de otros grupos. ¡Yo {7} de acuerdo!',
 ], [
  cq(['debutó', 'ha debutado', 'debutaba', 'debuta'], 'A', 'en 2019，简单过去时。'),
  cq(['seguir', 'sigue', 'siguiendo', 'seguido'], 'A', 'no + 原形，与 pensar 并列。'),
  cq(['escriben', 'escribieron', 'escribían', 'escrito'], 'A', '现在的情况，现在时。'),
  cq(['ha batido', 'batía', 'bate', 'batirá'], 'A', 'desde su debut（到现在为止），现在完成时。'),
  cq(['entró', 'entraba', 'ha entrado', 'entra'], 'A', '某一次的具体成绩，简单过去时。'),
  cq(['he escuchado', 'escuché', 'escuchaba', 'escucho a'], 'A', 'este año 未结束，现在完成时。'),
  cq(['más', 'tan', 'muy', 'mejor'], 'A', 'más … que 比较。'),
  cq(['estoy', 'soy', 'hay', 'tengo'], 'A', 'estar de acuerdo = 同意。'),
 ], 2),
 READ([
  PASS('A', '出道活动照', 'CORTIS debut showcase', [
   'CORTIS debutó en agosto de 2025 con BigHit Music, la misma agencia de BTS. Todos los miembros eran adolescentes cuando debutaron.',
   'Antes de su debut, los chicos viajaron a Los Ángeles para trabajar en su primer álbum. Cada miembro aparece en los créditos del disco, algo poco común en grupos que acaban de empezar.',
   'Su álbum «Color Outside the Lines» tuvo un gran éxito: entró en la lista Billboard 200 en el puesto 15 y vendió más de dos millones de copias físicas. Keonho, uno de los miembros, era nadador de competición antes de entrar en la agencia.'], [
   rq('¿Qué otro grupo es de la misma agencia?', ['BLACKPINK.', 'BTS.', 'aespa.', 'ITZY.'], 'B', 'la misma agencia de BTS。', 'la misma agencia de BTS'),
   rq('¿Para qué viajaron a Los Ángeles?', ['Para dar un concierto.', 'Para trabajar en su primer álbum.', 'Para estudiar inglés.', 'Para grabar una serie.'], 'B', 'para trabajar en su primer álbum。', 'para trabajar en su primer álbum'),
   rq('¿Qué es «poco común» según el texto?', ['Viajar a Estados Unidos.', 'Que todos los miembros aparezcan en los créditos.', 'Tener cinco miembros.', 'Vender discos.'], 'B', 'Cada miembro aparece en los créditos del disco, algo poco común。', 'algo poco común'),
   rq('¿Qué hacía Keonho antes?', ['Era actor.', 'Era nadador de competición.', 'Era profesor.', 'Era bailarín de ballet.'], 'B', 'era nadador de competición。', 'era nadador de competición'),
  ]),
  PASS('B', '学生作文', 'student notebook essay', [
   'Mi sueño: hacer música con mis amigos. Este año he descubierto a CORTIS y he cambiado mi forma de ver la música.',
   'Antes yo pensaba que los cantantes solo cantaban las canciones que otros escribían. Pero los chicos de CORTIS lo hacen todo: escriben, bailan, graban vídeos con el móvil… Por eso he empezado a escribir canciones con mis compañeros de clase.',
   'Hasta ahora hemos escrito tres canciones. Todavía no son muy buenas, pero cada una es mejor que la anterior. El mes que viene vamos a tocar una en la fiesta del instituto. ¡Estoy nerviosísimo!',
   '<span style="float:right">—Javier, 15 años（虚构人物）</span>'], [
   rq('¿Qué pensaba Javier antes?', ['Que la música era aburrida.', 'Que los cantantes solo cantaban canciones de otros.', 'Que CORTIS era de Japón.', 'Que no podía cantar.'], 'B', 'solo cantaban las canciones que otros escribían。', 'solo cantaban las canciones que otros escribían'),
   rq('¿Cuántas canciones han escrito hasta ahora?', ['Una.', 'Dos.', 'Tres.', 'Cinco.'], 'C', 'hemos escrito tres canciones。', 'hemos escrito tres canciones'),
   rq('¿Cómo son sus canciones?', ['Perfectas.', 'Cada una mejor que la anterior.', 'Todas iguales.', 'Muy largas.'], 'B', 'cada una es mejor que la anterior。', 'cada una es mejor que la anterior'),
   rq('¿Cómo se siente Javier?', ['Aburrido.', 'Nerviosísimo.', 'Triste.', 'Enfadado.'], 'B', '¡Estoy nerviosísimo!', 'Estoy nerviosísimo'),
  ]),
 ], 4),
 VOC([
  'Este año ha sido el {0} año de mi vida. He conocido a gente nueva y he {1} a tocar la guitarra.',
  'Mis amigos y yo hemos formado una banda. Al principio éramos {2} malos, pero ahora tocamos mucho mejor. Esta semana hemos {3} nuestro primer vídeo y lo hemos subido a internet. Ya tiene más {4} que el vídeo de mi prima. ¡Nunca me he sentido tan {5}!',
 ], ['mejor', 'aprendido', 'bastante', 'grabado', 'visitas', 'feliz'], 2),
 ESSAY('学校西语杂志的栏目“Mi año”征稿。请写一篇短文,介绍你今年的变化,内容包括:<br>(1) 今年你做过哪些新的事情;<br>(2) 和去年相比你有什么不同;<br>(3) 你对明年的计划。<br>注意:(1) 词数 80 左右,开头和结尾已给出,不计入总词数;<br>(2) 使用现在完成时和比较级。', 'Mi año', '(tu nombre)', 24),
], [
 PT('现在完成时', '2、3、6、12、13、14、25、26、28', 'haber + 过去分词：este año, hasta ahora, todavía no, alguna vez, desde…', ['escribir → escrito, ver → visto, hacer → hecho']),
 PT('现在完成时 vs 简单过去时', '1、9、13', 'en 2019, en agosto de 2025 → 简单过去时；desde su debut, este año → 现在完成时。'),
 PT('比较级与最高级', '4、5、8、15、23、27', 'mayor que, más … que, mejor que la anterior, el más joven de…'),
 PT('-ísimo', '24', 'nervioso → nerviosísimo（非常紧张）。'),
], [
 ['el / la creador, -a', 'n.', '创作者', 'Son un equipo de jóvenes creadores.'],
 ['la libertad', 'n.f.', '自由', 'Piensan con libertad.'],
 ['la regla', 'n.f.', '规则', 'No siguen las reglas de siempre.'],
 ['dirigir', 'v.', '导演；指导', 'Ayudan a dirigir sus vídeos.'],
 ['batir un récord', '短语', '打破纪录', 'Han batido muchos récords.'],
 ['la lista', 'n.f.', '榜单', 'Entró en la lista Billboard 200.'],
 ['los créditos', 'n.m.pl.', '制作名单', 'Aparecen en los créditos.'],
 ['la copia', 'n.f.', '（唱片）份，张', 'Vendió dos millones de copias.'],
 ['el / la adolescente', 'n.', '青少年', 'Eran adolescentes.'],
 ['estar de acuerdo', '短语', '同意', '¡Estoy de acuerdo!'],
 ['descubrir', 'v.', '发现', 'He descubierto a CORTIS.'],
 ['formar una banda', '短语', '组乐队', 'Hemos formado una banda.'],
])

# ---------- A2-10 国剧：骄阳似我 ----------
save('a2-10', 'A2', 10, '《骄阳似我》特辑', '国剧', '未完成过去时与进行时', ['a2-03', 'a2-10', 'a2-04', 'a1-12'], [
 MC([
  mc('Cuando estaba en el instituto, ___ (yo) todos los días a las seis.', ['me levantaba', 'me levanté', 'me he levantado', 'levantaba'], 'A', '过去的习惯，反身动词。'),
  mc('Mientras ___ el drama, mi gato dormía a mi lado.', ['veía', 'vi', 'he visto', 'veo'], 'A', 'mientras + 未完成过去时。'),
  mc('—¿Qué estás haciendo? —___ la tarea de español.', ['Estoy haciendo', 'Estoy hecho', 'Estaba hacer', 'Hago estando'], 'A', 'estar + haciendo。'),
  mc('De pequeña, Zhao Jinmai ya ___ en series de televisión.', ['actuaba', 'actuó', 'ha actuado', 'actúa'], 'A', 'de pequeña 描述过去持续的情况。'),
  mc('Anoche no ___ dormir porque el final era muy triste.', ['pude', 'podía', 'podré', 'he podido'], 'A', 'anoche 的一次性结果，用 pude。'),
  mc('Mis padres ___ en la universidad cuando se conocieron.', ['estudiaban', 'estudiaron', 'estudian', 'han estudiado'], 'A', '背景：当时在上大学。'),
  mc('Cuando sonó el teléfono, yo ___ .', ['me estaba duchando', 'me duché', 'me ducho', 'me he duchado'], 'A', '电话响时正在进行：estaba + 副动词。'),
  mc('Antes no me ___ las series románticas, pero ahora sí.', ['gustaban', 'gustaron', 'gusta', 'gustó'], 'A', '过去的状态，主语复数 las series。'),
 ], 2),
 CLOZE([
  'Cuando {0} quince años, no me gustaban nada las series románticas. Pensaba que todas {1} iguales. Pero en diciembre de 2025 mi madre empezó a ver «骄阳似我», con Zhao Jinmai y Song Weilong, y yo la veía desde el sofá.',
  'Al principio {2} mi móvil y no prestaba atención. Pero un día, mientras mi madre {3} la cena, la protagonista dijo algo que me hizo llorar. Desde ese momento, {4} el móvil y me senté a su lado.',
  'Todas las noches, a las ocho, las dos {5} un episodio. Mi madre comentaba la ropa de los actores y yo buscaba información sobre ellos. Ahora mismo {6} un álbum de fotos de la serie y mi madre me está {7} a escribir los títulos en chino.',
 ], [
  cq(['tenía', 'tuve', 'tengo', 'he tenido'], 'A', '过去的年龄，用未完成过去时。'),
  cq(['eran', 'fueron', 'estaban', 'son'], 'A', '过去的看法、背景。'),
  cq(['miraba', 'miré', 'he mirado', 'miro'], 'A', '起初持续的动作，背景。'),
  cq(['preparaba', 'preparó', 'ha preparado', 'prepara'], 'A', 'mientras 后的持续动作。'),
  cq(['dejé', 'dejaba', 'dejo', 'he dejado'], 'A', '那一刻的一次性动作：放下手机。'),
  cq(['veíamos', 'vimos', 'vemos', 'hemos visto'], 'A', 'todas las noches 过去的习惯。'),
  cq(['estoy haciendo', 'estaba haciendo', 'hago estando', 'he hecho'], 'A', 'ahora mismo + 进行时。'),
  cq(['ayudando', 'ayudado', 'ayudar', 'ayuda'], 'A', 'está + 副动词 ayudando。'),
 ], 2),
 READ([
  PASS('A', '剧集海报', 'Zhao Jinmai Song Weilong drama', [
   '«骄阳似我» es una serie china de 2025 protagonizada por Zhao Jinmai y Song Weilong. Se estrenó en diciembre en Tencent Video y tuvo muchísimo éxito: batió el récord de popularidad de la plataforma para series modernas desde 2024.',
   'Es una serie urbana y romántica: la historia pasa en la ciudad, en nuestros días, y no en la antigüedad como muchos dramas chinos.',
   'Muchos espectadores jóvenes dicen que les gusta porque los personajes tienen problemas reales: estudios, trabajo, familia y amistad.'], [
   rq('¿Quiénes son los protagonistas?', ['Zhao Jinmai y Song Weilong.', 'Zhang Linghe y Tian Xiwei.', 'Hou Minghao y Lu Yuxiao.', 'Yang Zi y Li Xian.'], 'A', 'protagonizada por Zhao Jinmai y Song Weilong。', 'protagonizada por Zhao Jinmai y Song Weilong'),
   rq('¿En qué plataforma se estrenó?', ['Youku.', 'iQIYI.', 'Tencent Video.', 'Mango TV.'], 'C', 'Se estrenó en diciembre en Tencent Video。', 'Se estrenó en diciembre en Tencent Video'),
   rq('¿Qué tipo de serie es?', ['Histórica.', 'De fantasía.', 'Urbana y romántica.', 'De terror.'], 'C', 'Es una serie urbana y romántica。', 'Es una serie urbana y romántica'),
   rq('¿Por qué les gusta a muchos jóvenes?', ['Porque es corta.', 'Porque los personajes tienen problemas reales.', 'Porque es de risa.', 'Porque es en inglés.'], 'B', 'los personajes tienen problemas reales。', 'los personajes tienen problemas reales'),
  ]),
  PASS('B', '旧日记本', 'old diary notebook', [
   'Ayer encontré mi diario de cuando tenía catorce años. Era rosa y tenía stickers de mis actores favoritos. Lo leí mientras mi hermano jugaba a los videojuegos.',
   'En aquella época escribía todos los días. Contaba qué series veía, qué canciones escuchaba y cuánto quería a mis amigas. También escribía mis sueños: quería ser actriz, vivir en Shanghái y tener un perro.',
   'Ahora tengo veinte años. No soy actriz, pero estoy estudiando cine y tengo un perro que se llama Sol. Mientras escribo esto, Sol está durmiendo a mis pies.',
   '<span style="float:right">—Yolanda（虚构人物）</span>'], [
   rq('¿Cómo era el diario?', ['Azul y pequeño.', 'Rosa y con stickers.', 'Negro y viejo.', 'Digital.'], 'B', 'Era rosa y tenía stickers。', 'Era rosa y tenía stickers'),
   rq('¿Qué hacía su hermano mientras ella leía?', ['Dormía.', 'Jugaba a los videojuegos.', 'Veía una serie.', 'Escribía.'], 'B', 'mientras mi hermano jugaba a los videojuegos。', 'mientras mi hermano jugaba a los videojuegos'),
   rq('¿Cuál de sus sueños ha cumplido?', ['Ser actriz.', 'Vivir en Shanghái.', 'Tener un perro.', 'Ser cantante.'], 'C', 'tengo un perro que se llama Sol。', 'tengo un perro que se llama Sol'),
   rq('¿Qué está haciendo Sol ahora?', ['Comiendo.', 'Jugando.', 'Durmiendo.', 'Ladrando.'], 'C', 'Sol está durmiendo a mis pies。', 'Sol está durmiendo a mis pies'),
  ]),
 ], 4),
 VOC([
  'Cuando era pequeña, {0} en un pueblo con mis abuelos. Por las tardes mi abuela {1} la radio mientras cocinaba.',
  'Yo me {2} a su lado y escuchaba las canciones antiguas. Ahora vivo en la ciudad. Ahora mismo estoy {3} esas canciones en mi móvil y me acuerdo de ella. Mañana voy a {4} para contarle que las he encontrado. ¡Seguro que se pone muy {5}!',
 ], ['vivía', 'escuchaba', 'sentaba', 'escuchando', 'llamarla', 'contenta'], 2),
 ESSAY('请给西班牙笔友 Ramón 写一封邮件,对比你小时候和现在,内容包括:<br>(1) 小时候你住在哪里、常做什么、喜欢什么;<br>(2) 现在你的生活怎么样;<br>(3) 此刻你正在做什么。<br>注意:(1) 词数 80 左右,开头和结尾已给出,不计入总词数;<br>(2) 使用未完成过去时和进行时。', 'Querido Ramón:', 'Un saludo,<br>(tu nombre)', 24),
], [
 PT('未完成过去时', '1、2、4、6、8、9、10、11、12、14、25、26、27', '过去的年龄、习惯、看法、背景：cuando tenía quince años, todas las noches veíamos…', ['ser: era, ir: iba, ver: veía']),
 PT('进行时', '3、7、15、16、28', 'estar + 副动词：estoy haciendo, me estaba duchando。代词可以放前面或连写：estoy duchándome。'),
 PT('背景 vs 事件', '5、13', '“那一刻”的一次性动作用简单过去时：dejé el móvil, no pude dormir。'),
 PT('反身动词', '1、7、27', 'levantarse, ducharse, sentarse 的代词随主语变。'),
], [
 ['urbano, -a', 'adj.', '都市的', 'Es una serie urbana.'],
 ['la antigüedad', 'n.f.', '古代', 'No pasa en la antigüedad.'],
 ['prestar atención', '短语', '注意', 'No prestaba atención.'],
 ['comentar', 'v.', '评论', 'Mi madre comentaba la ropa.'],
 ['el diario', 'n.m.', '日记', 'Encontré mi diario.'],
 ['en aquella época', '短语', '在那个时候', 'En aquella época escribía mucho.'],
 ['cumplir un sueño', '短语', '实现梦想', 'He cumplido un sueño.'],
 ['acordarse de', 'v.', '想起，记得', 'Me acuerdo de ella.'],
 ['el pueblo', 'n.m.', '村子，小镇', 'Vivía en un pueblo.'],
 ['sentarse', 'v.', '坐下', 'Me sentaba a su lado.'],
 ['la plataforma', 'n.f.', '平台', 'Batió el récord de la plataforma.'],
 ['la popularidad', 'n.f.', '人气', 'Tiene mucha popularidad.'],
])
