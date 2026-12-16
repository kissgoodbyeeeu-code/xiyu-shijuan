from pb import *

# ---------- A2-07 国剧：逐玉 ----------
save('a2-07', 'A2', 7, '《逐玉》特辑', '国剧', '两种过去时对比与宾语代词', ['a2-04', 'a2-06', 'a2-03', 'a2-02'], [
 MC([
  mc('Cuando Fan Changyu ___ al joven en la nieve, él estaba casi muerto.', ['encontró', 'encontraba', 'ha encontrado', 'encuentra'], 'A', '背景 + 突发事件：找到是一次性事件。'),
  mc('El joven ___ un nombre falso porque tenía enemigos.', ['usaba', 'usó', 'usa', 'usará'], 'A', '过去持续的状态/做法，用未完成过去时。'),
  mc('—¿Viste el último episodio? —Sí, ___ vi anoche.', ['lo', 'la', 'le', 'los'], 'A', 'el episodio 阳性单数 → lo。'),
  mc('—¿Le diste el regalo a tu madre? —Sí, ___ di ayer.', ['se lo', 'le lo', 'lo le', 'se la'], 'A', 'le + lo → se lo。'),
  mc('Antes Tian Xiwei ___ papeles muy dulces.', ['hacía', 'hizo', 'ha hecho', 'hace'], 'A', 'antes + 过去的习惯/常态，用未完成过去时。'),
  mc('Mientras ellos ___, alguien entró en la tienda.', ['hablaban', 'hablaron', 'han hablado', 'hablan'], 'A', 'mientras 引导背景动作。'),
  mc('La serie ___ en marzo de 2026.', ['se estrenó', 'se estrenaba', 'se ha estrenado', 'estrenó se'], 'A', '具体时间的一次性事件。'),
  mc('Mis amigas no conocían la serie, así que ___ la recomendé.', ['les', 'los', 'las', 'le'], 'A', '“推荐给她们”：间接宾语 les。'),
 ], 2),
 CLOZE([
  '«Pursuit of Jade» (《逐玉》) es una serie china que se estrenó en marzo de 2026. Los protagonistas son Zhang Linghe y Tian Xiwei. Al principio de la historia, Fan Changyu {0} una joven fuerte que vendía carne en un pueblo.',
  'Un día de invierno, {1} mucho y ella encontró a un joven herido en la nieve. Lo {2} a su casa y lo cuidó. El joven decía que {3} un estudiante pobre, pero en realidad era un marqués (侯爷) que se escondía.',
  'Para proteger su casa, Changyu le propuso un matrimonio falso y él {4}. Al principio solo eran compañeros, pero poco a poco {5} cada vez más tiempo juntos.',
  'Yo vi la serie con mi hermano. Al principio él no {6} quería ver, pero después del tercer episodio me pidió: «¡Pon el siguiente!». Al final {7} vimos entera en una semana.',
 ], [
  cq(['era', 'fue', 'estaba', 'es siendo'], 'A', '介绍人物身份背景，用未完成过去时 era。'),
  cq(['nevaba', 'nevó', 'ha nevado', 'nieva'], 'A', '天气描写是背景。'),
  cq(['llevó', 'llevaba', 'lleva', 'ha llevado'], 'A', '一连串完成的动作：encontró → llevó → cuidó。'),
  cq(['era', 'fue', 'es', 'será'], 'A', '他当时自称的身份，背景用 era。'),
  cq(['aceptó', 'aceptaba', 'acepta', 'ha aceptado'], 'A', '一次性的回应，用简单过去时。'),
  cq(['pasaron', 'pasaban', 'pasan', 'han pasado'], 'B', 'poco a poco 描写逐渐变化的过程，用未完成过去时 pasaban。'),
  cq(['la', 'lo', 'le', 'las'], 'A', 'la 指 la serie。'),
  cq(['la', 'lo', 'las', 'le'], 'A', 'la 仍然指 la serie：la vimos entera。'),
 ], 2),
 READ([
  PASS('A', '剧照：雪中相遇', 'Pursuit of Jade Zhang Linghe Tian Xiwei', [
   '«Pursuit of Jade» (《逐玉》) se estrenó el 6 de marzo de 2026 en Tencent Video y Netflix la emitió al mismo tiempo en todo el mundo. Tiene 40 episodios.',
   'La protagonista, Fan Changyu, es hija de un carnicero (屠户). Después de perder a sus padres, trabaja sola en el puesto de carne de la familia. Un día salva a un joven en la nieve: dice llamarse Yan Zheng, pero en realidad es el marqués Xie Zheng.',
   'Más tarde llega la guerra. Changyu coge el cuchillo de su tienda y se va con el ejército para buscar a su hermana. Con su valor, se convierte en una general famosa.'], [
   rq('¿Dónde se pudo ver la serie desde el primer día?', ['Solo en la televisión.', 'En Tencent Video y Netflix.', 'Solo en el cine.', 'En YouTube.'], 'B', 'Tencent Video y Netflix la emitió al mismo tiempo。', 'Netflix la emitió al mismo tiempo'),
   rq('¿Cuál era el trabajo de la familia de Changyu?', ['Vendían ropa.', 'Vendían carne.', 'Eran soldados.', 'Eran médicos.'], 'B', 'hija de un carnicero … el puesto de carne。', 'trabaja sola en el puesto de carne'),
   rq('¿Quién es en realidad Yan Zheng?', ['Un estudiante pobre.', 'El marqués Xie Zheng.', 'El hermano de Changyu.', 'Un carnicero.'], 'B', 'en realidad es el marqués Xie Zheng。', 'en realidad es el marqués Xie Zheng'),
   rq('¿Por qué se va Changyu con el ejército?', ['Para buscar a su hermana.', 'Para ganar dinero.', 'Porque la obligan.', 'Para vender carne.'], 'A', 'para buscar a su hermana。', 'para buscar a su hermana'),
  ]),
  PASS('B', '追剧聊天截图', 'chat messages drama fans', [
   'Hoy he hablado con mi amiga Iris sobre «Pursuit of Jade». A ella le encanta Changyu porque no es una princesa débil: es fuerte, divertida y trabaja mucho.',
   'Yo prefiero a Xie Zheng. Al principio parecía frágil y tranquilo, pero escondía un pasado muy triste. Cuando por fin supimos la verdad sobre su familia, Iris y yo lloramos por teléfono durante media hora.',
   'Iris me ha dicho que Zhang Linghe adelgazó varios kilos para el papel. Yo no lo sabía. ¡Ahora lo admiro todavía más!',
   '<span style="float:right">—Carla（虚构人物）</span>'], [
   rq('¿Por qué le gusta Changyu a Iris?', ['Porque es una princesa.', 'Porque es fuerte, divertida y trabajadora.', 'Porque es rica.', 'Porque canta bien.'], 'B', 'es fuerte, divertida y trabaja mucho。', 'es fuerte, divertida y trabaja mucho'),
   rq('¿Cómo parecía Xie Zheng al principio?', ['Fuerte y enfadado.', 'Frágil y tranquilo.', 'Rico y feliz.', 'Malo y cruel.'], 'B', 'parecía frágil y tranquilo。', 'parecía frágil y tranquilo'),
   rq('¿Qué hicieron Iris y Carla cuando supieron la verdad?', ['Se rieron.', 'Lloraron por teléfono.', 'Dejaron de ver la serie.', 'Escribieron a los actores.'], 'B', 'lloramos por teléfono durante media hora。', 'lloramos por teléfono durante media hora'),
   rq('En «Yo no lo sabía», «lo» se refiere a ___.', ['el papel', 'que el actor adelgazó para el papel', 'el teléfono', 'el pasado de Xie Zheng'], 'B', 'lo 可以代替前面整句话的内容。', 'Yo no lo sabía'),
  ]),
 ], 4),
 VOC([
  'El sábado pasado {0} mucho frío, así que me quedé en casa viendo «Pursuit of Jade». Mi hermana menor me preguntó de qué {1} la serie.',
  'Se lo expliqué: «Es la historia de una chica que vende carne y salva a un joven {2} en la nieve». Ella dijo que parecía aburrida, pero después de un episodio no quería {3}. Al final vimos cinco episodios {4}. Cuando nuestra madre nos llamó para cenar, le {5}: «¡Cinco minutos más!».',
 ], ['hacía', 'trataba', 'herido', 'parar', 'seguidos', 'contestamos'], 2),
 ESSAY('请给西班牙朋友 Álvaro 写一封邮件,讲一讲你最近看过的一部剧的开头,内容包括:<br>(1) 主角是谁,当时的生活是什么样的(背景);<br>(2) 某一天发生了什么事;<br>(3) 你看完的感受。<br>注意:(1) 词数 80 左右,开头和结尾已给出,不计入总词数;<br>(2) 用未完成过去时写背景,用简单过去时写事件,并至少用两个宾语代词。', 'Hola, Álvaro:', 'Saludos,<br>(tu nombre)', 24),
], [
 PT('背景 vs 事件', '1、2、6、9、10、11、13、25、26', '讲故事时：人物、天气、状态用未完成过去时；一连串的动作用简单过去时。', ['Un día de invierno, nevaba mucho y ella encontró…']),
 PT('宾语代词', '3、4、8、15、16、24', 'lo/la/los/las 代替东西或整句话；le/les “给某人”；le + lo → se lo。'),
 PT('逐渐变化的过程', '14', 'poco a poco + 未完成过去时：pasaban cada vez más tiempo juntos。'),
 PT('trataba de', '26', 'tratar de = 讲的是……：¿De qué trata la serie?'),
], [
 ['el / la carnicero, -a', 'n.', '屠户', 'Es hija de un carnicero.'],
 ['el puesto', 'n.m.', '摊位；职位', 'Trabaja en el puesto de carne.'],
 ['herido, -a', 'adj.', '受伤的', 'Encontró a un joven herido.'],
 ['la nieve', 'n.f.', '雪', 'Lo encontró en la nieve.'],
 ['cuidar', 'v.', '照顾', 'Lo cuidó en su casa.'],
 ['el marqués', 'n.m.', '侯爵，侯爷', 'En realidad es un marqués.'],
 ['esconderse', 'v.', '躲藏', 'Se escondía de sus enemigos.'],
 ['el matrimonio', 'n.m.', '婚姻', 'Le propuso un matrimonio falso.'],
 ['falso, -a', 'adj.', '假的', 'Usaba un nombre falso.'],
 ['el ejército', 'n.m.', '军队', 'Se fue con el ejército.'],
 ['el valor', 'n.m.', '勇气', 'Con su valor, se hizo general.'],
 ['frágil', 'adj.', '脆弱的', 'Parecía frágil.'],
])

# ---------- A2-08 女团：ITZY ----------
save('a2-08', 'A2', 8, 'ITZY 特辑', '女团', '时间介词、por / para 与规则简单过去时', ['a2-09', 'a2-01', 'a2-07', 'a1-11'], [
 MC([
  mc('Soy fan de ITZY ___ 2019.', ['desde', 'durante', 'hace', 'para'], 'A', '从某年起到现在：desde。'),
  mc('ITZY debutó ___ más de siete años.', ['hace', 'desde', 'durante', 'por'], 'A', 'hace + 时段 = ……之前。'),
  mc('Practicamos el baile ___ tres horas sin parar.', ['durante', 'desde', 'hace', 'hasta'], 'A', '持续多久：durante。'),
  mc('Estudio coreano ___ entender sus canciones.', ['para', 'por', 'desde', 'hasta'], 'A', '目的：para + 原形。'),
  mc('Gracias ___ venir a nuestro concierto.', ['por', 'para', 'de', 'a'], 'A', 'gracias por + 原因。'),
  mc('Ayer ___ (yo) la coreografía de «Dalla Dalla».', ['aprendí', 'aprendía', 'aprendo', 'he aprendido'], 'A', 'ayer + 一次性完成，-er 动词 yo：-í。'),
  mc('El concierto terminó ___ las once de la noche.', ['a', 'en', 'por', 'desde'], 'A', '在几点：a las once。'),
  mc('Esta camiseta es ___ ti. ¡Feliz cumpleaños!', ['para', 'por', 'de', 'a'], 'A', '给某人（对象）：para ti。'),
 ], 2),
 CLOZE([
  'ITZY es un grupo de JYP Entertainment que {0} el 12 de febrero de 2019 con «Dalla Dalla». Sus miembros son Yeji, Lia, Ryujin, Chaeryeong y Yuna. Yeji es la líder y Yuna, la más joven.',
  'Su mensaje principal es quererse a uno mismo. Por eso muchos fans dicen que sus canciones les {1} en los momentos difíciles.',
  'Yo las conocí {2} mi prima. Un día me mandó el vídeo de «Wannabe» y me {3} muchísimo. {4} esa semana aprendí toda la coreografía. Practicaba {5} la mañana en mi habitación, antes de ir al instituto.',
  'El mes pasado bailé «Wannabe» en la fiesta del instituto {6} mis compañeros. Al final, todos me aplaudieron y mi profesora me dijo: «¡Has bailado {7} que nunca!».',
 ], [
  cq(['debutó', 'debutaba', 'debuta', 'ha debutado'], 'A', '具体日期，简单过去时。'),
  cq(['ayudan', 'ayudaron', 'ayudaba', 'ayudar'], 'A', '现在仍然成立的事实，现在时复数。'),
  cq(['por', 'para', 'desde', 'hasta'], 'A', '通过某人（途径）：por mi prima。'),
  cq(['gustó', 'gustaron', 'gustaba', 'gusta'], 'A', 'me gustó（那个视频，单数，一次性）。'),
  cq(['Durante', 'Desde', 'Hace', 'Para'], 'A', '在那一周期间：durante esa semana。'),
  cq(['por', 'para', 'en', 'desde'], 'A', 'por la mañana = 在早上。'),
  cq(['para', 'por', 'hasta', 'desde'], 'A', '为了/给同学们跳：para mis compañeros。'),
  cq(['mejor', 'más bien', 'más bueno', 'el mejor'], 'A', 'bien 的比较级 mejor。'),
 ], 2),
 READ([
  PASS('A', '舞蹈练习室', 'ITZY dance practice', [
   'ITZY es famoso por su energía en el escenario. Sus bailes son rápidos y potentes, y las cinco miembros bailan perfectamente juntas. Por eso sus vídeos de práctica de baile tienen millones de visitas.',
   'Cada miembro tiene su encanto. Yeji, la líder, es conocida por sus movimientos elegantes. Ryujin tiene un estilo muy seguro y una voz grave. Lia es conocida por su voz clara. Chaeryeong es una gran bailarina desde niña y Yuna, la más joven, tiene una sonrisa enorme.',
   'Sus fans se llaman MIDZY. Para muchos de ellos, ITZY es un ejemplo de seguridad y amistad.'], [
   rq('¿Por qué es famoso ITZY?', ['Por su energía en el escenario.', 'Por sus películas.', 'Por sus programas de cocina.', 'Por sus libros.'], 'A', 'famoso por su energía en el escenario。', 'famoso por su energía en el escenario'),
   rq('¿Quién tiene una voz grave?', ['Yeji.', 'Ryujin.', 'Lia.', 'Yuna.'], 'B', 'Ryujin … una voz grave。', 'Ryujin tiene un estilo muy seguro y una voz grave'),
   rq('¿Cómo se llaman sus fans?', ['ARMY.', 'BLINK.', 'MIDZY.', 'DIVE.'], 'C', 'Sus fans se llaman MIDZY。', 'Sus fans se llaman MIDZY'),
   rq('Según el texto, Chaeryeong ___.', ['es la líder', 'baila muy bien desde niña', 'canta las notas más difíciles', 'es la mayor'], 'B', 'es una gran bailarina desde niña。', 'es una gran bailarina desde niña'),
  ]),
  PASS('B', '舞蹈比赛海报', 'kpop dance cover contest poster', [
   '¡Concurso de baile K-pop en el centro cultural! Si te gusta bailar, esta es tu oportunidad.',
   'Fecha: sábado 14 de marzo, de 17:00 a 21:00. Pueden participar grupos de dos a seis personas. Cada grupo baila una canción durante un máximo de cuatro minutos.',
   'Inscripción: por internet hasta el 1 de marzo. Precio: 10 euros por grupo. Premios: el primer grupo gana 300 euros y entradas para un concierto. El segundo gana 150 euros. Todos los participantes reciben una camiseta.',
   'Para más información, escríbenos por correo. ¡Te esperamos!'], [
   rq('¿Cuánto tiempo puede bailar cada grupo como máximo?', ['Dos minutos.', 'Cuatro minutos.', 'Seis minutos.', 'Diez minutos.'], 'B', 'durante un máximo de cuatro minutos。', 'durante un máximo de cuatro minutos'),
   rq('¿Cómo se hace la inscripción?', ['Por teléfono.', 'Por internet.', 'En el centro cultural.', 'Por carta.'], 'B', 'Inscripción: por internet。', 'Inscripción: por internet'),
   rq('¿Qué recibe el segundo grupo?', ['300 euros y entradas.', '150 euros.', 'Solo una camiseta.', 'Un viaje.'], 'B', 'El segundo gana 150 euros。', 'El segundo gana 150 euros'),
   rq('¿Qué frase es VERDADERA?', ['Pueden participar personas solas.', 'La inscripción es gratis.', 'Todos los participantes reciben una camiseta.', 'El concurso es por la mañana.'], 'C', 'Todos los participantes reciben una camiseta。', 'Todos los participantes reciben una camiseta'),
  ]),
 ], 4),
 VOC([
  'Mi grupo de baile se llama «Mint». Somos cinco chicas y bailamos juntas {0} hace dos años. El mes pasado nos {1} en el concurso del centro cultural y pagamos diez euros por internet.',
  'Ensayamos {2} tres semanas, todos los días después de clase. El día del concurso bailamos «Wannabe» y {3} muy bien, aunque estábamos nerviosas. No ganamos el {4} premio, pero quedamos segundas. Con el dinero compramos camisetas nuevas {5} todo el grupo.',
 ], ['desde', 'inscribimos', 'durante', 'salió', 'primer', 'para'], 2),
 ESSAY('你所在的城市要举办一场 K-pop 舞蹈比赛。请给西班牙朋友 Teresa 写一封邮件,邀请她和你组队参加,内容包括:<br>(1) 比赛的时间、地点和报名方式;<br>(2) 你们怎么准备(多久练一次、练什么歌);<br>(3) 为什么想和她一起参加。<br>注意:(1) 词数 80 左右,开头和结尾已给出,不计入总词数;<br>(2) 正确使用 desde / durante / hace 和 por / para。', 'Hola, Teresa:', '¡Hasta pronto!<br>(tu nombre)', 24),
], [
 PT('时间介词', '1、2、3、7、13、25、27', 'desde（从……起）、durante（持续）、hace（……之前）、hasta（直到）、a las…（在几点）。'),
 PT('por 和 para', '4、5、8、11、14、15、30', 'para：目的、对象；por：原因、途径、por la mañana（时段）。'),
 PT('规则简单过去时', '6、9、12', '-ar：-é, -aste, -ó…；-er/-ir：-í, -iste, -ió…'),
 PT('阅读：海报与通知', '21–24', '先看题目里的关键词（tiempo, inscripción, premio），再到海报里找对应的一行。'),
], [
 ['la energía', 'n.f.', '能量，活力', 'Tienen mucha energía.'],
 ['potente', 'adj.', '有力的', 'Sus bailes son potentes.'],
 ['el encanto', 'n.m.', '魅力', 'Cada miembro tiene su encanto.'],
 ['grave', 'adj.', '低沉的；严重的', 'Tiene una voz grave.'],
 ['el concurso', 'n.m.', '比赛', 'Hay un concurso de baile.'],
 ['participar', 'v.', '参加', 'Pueden participar grupos.'],
 ['la inscripción', 'n.f.', '报名', 'La inscripción es por internet.'],
 ['inscribirse', 'v.', '报名', 'Nos inscribimos el mes pasado.'],
 ['el premio', 'n.m.', '奖品，奖', 'El primer premio son 300 euros.'],
 ['ensayar', 'v.', '排练', 'Ensayamos durante tres semanas.'],
 ['aplaudir', 'v.', '鼓掌', 'Todos me aplaudieron.'],
 ['quedar segundo, -a', '短语', '得第二名', 'Quedamos segundas.'],
])
