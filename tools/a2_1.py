from pb import *

# ---------- A2-02 韩剧：Bon Appétit, Your Majesty ----------
save('a2-02', 'A2', 2, '《暴君的厨师》特辑', '韩剧', '未完成过去时与现在完成时', ['a2-03', 'a2-04', 'a2-05', 'a1-09', 'a2-10'], [
 MC([
  mc('Cuando era niña, mi abuela ___ todos los domingos.', ['cocinó', 'cocinaba', 'ha cocinado', 'cocina'], 'B', '过去的习惯（todos los domingos），用未完成过去时。'),
  mc('Esta semana ___ tres capítulos de la serie.', ['vi', 'veía', 'he visto', 'veo'], 'C', 'esta semana 还没结束，用现在完成时。'),
  mc('¿___ alguna vez comida coreana?', ['Has probado', 'Probabas', 'Probaste ya', 'Pruebas'], 'A', 'alguna vez 问经历，用现在完成时。'),
  mc('A los protagonistas les ___ mucho la cocina.', ['gusta', 'gustan', 'gusto', 'gustamos'], 'A', 'la cocina 单数，用 gusta。'),
  mc('Mientras la chef ___, el rey la miraba en silencio.', ['cocinó', 'cocinaba', 'ha cocinado', 'cocinará'], 'B', 'mientras 连接同时进行的动作，用未完成过去时。'),
  mc('Ahora mismo mi hermana ___ el último episodio.', ['está viendo', 'estaba viendo', 'ha visto', 'veía'], 'A', 'ahora mismo + 进行时。'),
  mc('Todavía no ___ el final. ¡No me lo cuentes!', ['vi', 'he visto', 'veía', 'veré'], 'B', 'todavía no 常和现在完成时连用。'),
  mc('El drama tuvo mucho éxito ___ todo el mundo.', ['para', 'en', 'de', 'desde'], 'B', 'en todo el mundo = 在全世界。'),
 ], 2),
 CLOZE([
  'Ayer por la noche {0} el primer episodio de «Bon Appétit, Your Majesty». La historia es muy original: una chef moderna {1} al pasado y tiene que cocinar para un rey muy difícil.',
  'Mientras {2} la serie, yo tenía mucha hambre, porque los platos {3} preciosos. En cada capítulo la protagonista {4} recetas nuevas con ingredientes antiguos.',
  'Este mes {5} ya diez episodios y todavía quiero más. Mi madre también la ve conmigo y dice que la actriz cocina {6} bien como una chef de verdad. Para nosotras es una serie {7}.',
 ], [
  cq(['vi', 'veía', 'he visto', 'veo'], 'A', 'ayer por la noche 是过去的具体时间，用简单过去时。'),
  cq(['viaja', 'viajaba', 'ha viajado', 'viajará'], 'A', '介绍剧情一般用现在时。'),
  cq(['veía', 'vi', 'veo', 'he visto'], 'A', 'mientras 后是持续的背景动作。'),
  cq(['parecían', 'parecieron', 'parecen', 'han parecido'], 'A', '描写当时的样子，用未完成过去时。'),
  cq(['prepara', 'preparaba', 'preparó', 'preparar'], 'A', '介绍剧情用现在时，主语单数。'),
  cq(['he visto', 'vi', 'veía', 'veré'], 'A', 'este mes 还没结束 + ya，用现在完成时。'),
  cq(['tan', 'más', 'tanto', 'muy'], 'A', 'tan + 副词 + como：和……一样。'),
  cq(['especial', 'especialmente', 'especiales', 'especializar'], 'A', '修饰名词 serie，用单数形容词。'),
 ], 2),
 READ([
  PASS('A', '剧照：古代厨房', 'Bon Appétit Your Majesty kitchen', [
   'Hola, soy Marta y tengo dieciséis años. Antes no veía series coreanas, pero el verano pasado mi prima me recomendó «Bon Appétit, Your Majesty». Al principio no quería verla porque era una serie histórica (历史的).',
   'Sin embargo, después del primer episodio no pude parar. Me encantaba ver a la chef en la cocina del palacio. Cada vez que preparaba un plato, el rey cambiaba un poco. Yo pensaba: «¡La comida puede cambiar a las personas!».',
   'Desde entonces he aprendido a cocinar tres platos coreanos y he empezado a estudiar coreano los fines de semana. Mi plato favorito es el bibimbap porque es fácil y tiene muchos colores.',
   '<span style="float:right">—Marta（虚构人物）</span>'], [
   rq('¿Quién le recomendó la serie a Marta?', ['Su madre.', 'Su prima.', 'Una amiga.', 'Su profesora.'], 'B', '原文：mi prima me recomendó…', 'mi prima me recomendó'),
   rq('¿Por qué al principio no quería verla?', ['Porque era muy larga.', 'Porque era histórica.', 'Porque estaba en coreano.', 'Porque no tenía tiempo.'], 'B', 'porque era una serie histórica。', 'porque era una serie histórica'),
   rq('¿Qué ha hecho Marta desde entonces?', ['Ha viajado a Corea.', 'Ha aprendido a cocinar platos coreanos.', 'Ha visto la serie diez veces.', 'Ha abierto un restaurante.'], 'B', 'he aprendido a cocinar tres platos coreanos。', 'he aprendido a cocinar tres platos coreanos'),
   rq('¿Por qué le gusta el bibimbap?', ['Es picante y barato.', 'Es fácil y tiene muchos colores.', 'Lo come el rey.', 'Lo prepara su prima.'], 'B', 'porque es fácil y tiene muchos colores。', 'porque es fácil y tiene muchos colores'),
  ]),
  PASS('B', '剧集海报', 'Bon Appetit Your Majesty poster', [
   '«Bon Appétit, Your Majesty» es una serie surcoreana de 2025 protagonizada por Lim Yoon-a y Lee Chae-min. Se emitió en la cadena tvN y también se pudo ver en Netflix en muchos países.',
   'La historia mezcla comedia, romance y cocina. Una joven chef viaja en el tiempo a la época Joseon y tiene que cocinar para un rey famoso por su mal carácter. Con sus recetas modernas, ella sorprende a todo el palacio.',
   'La serie fue una de las más vistas del año en Netflix entre los dramas coreanos semanales. Muchos espectadores dijeron en las redes sociales que tenían hambre después de cada episodio.'], [
   rq('¿En qué año salió la serie?', ['En 2023.', 'En 2024.', 'En 2025.', 'En 2026.'], 'C', 'es una serie surcoreana de 2025。', 'de 2025'),
   rq('¿Qué géneros mezcla la historia?', ['Terror y misterio.', 'Comedia, romance y cocina.', 'Acción y deporte.', 'Ciencia ficción y música.'], 'B', 'mezcla comedia, romance y cocina。', 'mezcla comedia, romance y cocina'),
   rq('¿Cómo era el rey?', ['Muy simpático.', 'Muy joven y tímido.', 'Famoso por su mal carácter.', 'Un gran cocinero.'], 'C', 'un rey famoso por su mal carácter。', 'famoso por su mal carácter'),
   rq('Según el texto, ¿qué les pasaba a muchos espectadores?', ['Se aburrían.', 'Tenían hambre después de cada episodio.', 'No entendían la historia.', 'Querían ser reyes.'], 'B', 'tenían hambre después de cada episodio。', 'tenían hambre después de cada episodio'),
  ]),
 ], 4),
 VOC([
  'Me encanta la cocina coreana. El fin de semana pasado mi hermano y yo {0} kimchi en casa por primera vez. Primero compramos los {1} en un supermercado asiático.',
  'Mi hermano cortó la verdura y yo preparé la salsa. Al final la {2} estaba un poco salada, pero muy rica. Mis padres la probaron y dijeron: «¡Está {3}!». Hoy he {4} a hacerla otra vez porque mis amigos quieren {5} el resultado.',
 ], ['hicimos', 'ingredientes', 'comida', 'buenísima', 'vuelto', 'probar'], 2),
 ESSAY('假如你叫 Lucas,最近在看一部关于美食的剧。请给你的西班牙朋友 Paula 写一封邮件,内容包括:<br>(1) 剧名和大概内容;<br>(2) 你以前和现在的饮食或做饭习惯有什么变化;<br>(3) 邀请她一起做一道菜。<br>注意:(1) 词数 80 左右,开头和结尾已给出,不计入总词数;<br>(2) 使用未完成过去时和现在完成时。', 'Hola, Paula:', 'Un abrazo,<br>Lucas', 24),
], [
 PT('未完成过去时：过去的习惯与描写', '1、5、9、11、12', '描写过去的状态、习惯和同时进行的动作：cuando era niña, mientras, todos los domingos。', ['ver 的未完成过去时：veía, veías, veía…']),
 PT('现在完成时：到现在为止', '2、3、7、14、作文', '和 hoy, esta semana, este mes, ya, todavía no, alguna vez 连用。', ['ver → visto，volver → vuelto，hacer → hecho']),
 PT('简单过去时 vs 现在完成时', '9、14', 'ayer, el verano pasado 用简单过去时；esta semana, este mes 用现在完成时。'),
 PT('gustar 与 encantar', '4', '被喜欢的东西作主语：les gusta la cocina。'),
 PT('tan … como', '15', '比较“一样”：cocina tan bien como una chef。'),
], [
 ['la cocina', 'n.f.', '厨房；烹饪', 'Me encantaba ver la cocina del palacio.'],
 ['el plato', 'n.m.', '菜；盘子', 'Mi plato favorito es el bibimbap.'],
 ['la receta', 'n.f.', '食谱', 'Prepara recetas nuevas.'],
 ['el ingrediente', 'n.m.', '食材', 'Compramos los ingredientes.'],
 ['probar', 'v.', '尝；试', '¿Has probado la comida coreana?'],
 ['salado, -a', 'adj.', '咸的', 'La salsa estaba un poco salada.'],
 ['el rey', 'n.m.', '国王', 'Tiene que cocinar para el rey.'],
 ['el palacio', 'n.m.', '宫殿', 'Sorprende a todo el palacio.'],
 ['viajar en el tiempo', '短语', '穿越', 'Una chef viaja en el tiempo.'],
 ['emitirse', 'v.', '播出', 'Se emitió en tvN.'],
 ['el / la espectador, -a', 'n.', '观众', 'Muchos espectadores tenían hambre.'],
 ['volver a + inf.', '短语', '再次做', 'He vuelto a hacer kimchi.'],
])

# ---------- A2-03 女团：aespa ----------
save('a2-03', 'A2', 3, 'aespa 特辑', '女团', '比较级与宾语代词', ['a2-07', 'a2-06', 'a2-01', 'a1-03'], [
 MC([
  mc('Para mí, «Supernova» es ___ pegadiza que «Next Level».', ['tan', 'más', 'muy', 'mejor'], 'B', 'más … que 比较级。'),
  mc('—¿Has escuchado el nuevo álbum? —Sí, ___ escuché anoche.', ['la', 'lo', 'le', 'los'], 'B', 'el álbum 阳性单数 → lo。'),
  mc('Winter canta ___ bien como Karina.', ['tan', 'tanto', 'más', 'muy'], 'A', 'tan + 副词 + como。'),
  mc('Es la canción ___ famosa del grupo.', ['más', 'muy', 'tan', 'mejor'], 'A', '最高级：la canción más famosa de…'),
  mc('Mi hermana tiene ___ álbumes como yo.', ['tan', 'tantos', 'tantas', 'más'], 'B', 'tanto 修饰名词时要性数一致：tantos álbumes。'),
  mc('—¿Le diste el póster a tu amiga? —Sí, ___ di ayer.', ['se lo', 'le lo', 'lo le', 'se la'], 'A', 'le + lo → se lo（el póster 阳性）。'),
  mc('Las coreografías de aespa son ___ difíciles.', ['muy', 'mucho', 'muchas', 'tan como'], 'A', 'muy + 形容词。'),
  mc('Ningning es ___ joven del grupo.', ['la más', 'el más', 'más', 'la mejor'], 'A', '最高级 la más joven；也可以说 la menor。'),
 ], 2),
 CLOZE([
  'aespa {0} en noviembre de 2020 con la canción «Black Mamba». El grupo tiene cuatro miembros: Karina, Giselle, Winter y Ningning. Ningning es china y las otras tres {1} de Corea o de Japón.',
  'Su estilo es muy especial porque mezcla el mundo real con un mundo virtual. En 2021 sacaron «Next Level» y muchos fans dicen que es su canción más {2}.',
  'En 2024 llegaron «Supernova» y «Whiplash». A mí me gustan las dos, pero «Supernova» me parece {3} pegadiza. La {4} muchas veces al día: en el autobús, en casa y antes de dormir.',
  'Mi amiga Lucía también es fan. Ella {5} conoce desde el principio y tiene {6} fotos del grupo como yo. ¡Las dos queremos ir a {7} concierto algún día!',
 ], [
  cq(['debutó', 'debutaba', 'ha debutado', 'debuta'], 'A', 'en noviembre de 2020 具体时间，简单过去时。'),
  cq(['son', 'están', 'hay', 'es'], 'A', '来源用 ser：son de…'),
  cq(['famosa', 'famoso', 'fama', 'famosamente'], 'A', 'canción 阴性，形容词 famosa。'),
  cq(['más', 'tan', 'muy más', 'tanto'], 'A', '比较两首歌：más pegadiza。'),
  cq(['escucho', 'escuché', 'escuchaba', 'escuchar'], 'A', '现在的习惯（muchas veces al día），用现在时；la 指 la canción。'),
  cq(['las', 'los', 'les', 'la'], 'A', '直接宾语指 las chicas（四个女生），用 las。'),
  cq(['tantas', 'tantos', 'tan', 'tanta'], 'A', 'fotos 阴性复数 → tantas。'),
  cq(['su', 'sus', 'suyo', 'sí'], 'A', '物主形容词 su + 单数名词 concierto。'),
 ], 2),
 READ([
  PASS('A', '团体合照', 'aespa group photo', [
   'aespa es un grupo de SM Entertainment. El nombre mezcla «ae» (avatar y experiencia) y «aspect» (aspecto). Desde el principio, el grupo presentó a sus miembros junto con sus versiones virtuales, llamadas «ae».',
   'Cada miembro tiene un estilo diferente. Karina es la líder y es famosa por su baile. Winter tiene una voz muy fuerte y clara. Giselle rapea en inglés, coreano y japonés. Ningning, la más joven, es conocida por sus notas altas.',
   'Gracias a canciones como «Next Level», «Supernova» y «Whiplash», aespa se ha convertido en uno de los grupos femeninos más populares de su generación (一代).'], [
   rq('¿Qué es «ae» en el texto?', ['Una canción.', 'La versión virtual de cada miembro.', 'El nombre de la agencia.', 'Un concierto.'], 'B', 'sus versiones virtuales, llamadas «ae»。', 'sus versiones virtuales, llamadas «ae»'),
   rq('¿Quién es la líder del grupo?', ['Winter.', 'Giselle.', 'Karina.', 'Ningning.'], 'C', 'Karina es la líder。', 'Karina es la líder'),
   rq('¿En qué idiomas rapea Giselle?', ['Solo en coreano.', 'En inglés, coreano y japonés.', 'En chino y coreano.', 'En español.'], 'B', 'rapea en inglés, coreano y japonés。', 'rapea en inglés, coreano y japonés'),
   rq('¿Qué frase es VERDADERA?', ['Ningning es la mayor del grupo.', 'Winter es la líder.', 'Ningning es la más joven.', 'aespa es de JYP.'], 'C', 'Ningning, la más joven。', 'Ningning, la más joven'),
  ]),
  PASS('B', '应援物照片', 'kpop lightstick merchandise', [
   'Ayer fui a una tienda de K-pop en el centro con mi amigo Diego. Yo quería comprar el último álbum de aespa y él buscaba un regalo para su hermana.',
   'La tienda era más grande que la otra tienda del barrio y tenía muchísimas cosas. El álbum costaba 25 euros; el lightstick, 50. Al final compré el álbum y Diego compró una camiseta para su hermana. Se la dio por la noche y a ella le encantó.',
   'Cuando llegué a casa, abrí el álbum. Dentro había una foto de Winter. ¡Era la que yo quería! Mi hermano menor también quería verla, así que se la enseñé.',
   '<span style="float:right">—Clara（虚构人物）</span>'], [
   rq('¿Qué buscaba Diego?', ['Un álbum para él.', 'Un regalo para su hermana.', 'Un lightstick.', 'Una foto de Winter.'], 'B', 'él buscaba un regalo para su hermana。', 'él buscaba un regalo para su hermana'),
   rq('¿Cuánto costaba el lightstick?', ['25 euros.', '50 euros.', '75 euros.', 'No se dice.'], 'B', 'el lightstick, 50。', 'el lightstick, 50'),
   rq('En «Se la dio por la noche», «la» se refiere a ___.', ['la tienda', 'la camiseta', 'la foto', 'la hermana'], 'B', 'la = la camiseta，se = a su hermana。', 'Se la dio por la noche'),
   rq('¿Cómo se sintió Clara al abrir el álbum?', ['Triste.', 'Enfadada.', 'Contenta.', 'Aburrida.'], 'C', '¡Era la que yo quería! 说明她很开心。', '¡Era la que yo quería!'),
  ]),
 ], 4),
 VOC([
  'Para mí, el baile de aespa es el {0} de todos los grupos actuales. Cuando sale un nuevo vídeo, lo veo muchas {1} para aprender la coreografía.',
  'Mi amiga Ana es más alta {2} yo, pero yo bailo más rápido. El sábado {3} un vídeo bailando «Whiplash» y lo subimos a internet. Tuvo más {4} de lo que pensábamos: ¡quinientas visitas! Mi madre lo vio y dijo que estaba muy {5} de nosotras.',
 ], ['mejor', 'veces', 'que', 'grabamos', 'éxito', 'orgullosa'], 2),
 ESSAY('请给你的西班牙朋友 Pablo 写一封邮件,比较你最喜欢的两个 K-pop 组合(或两首歌),内容包括:<br>(1) 它们是谁(或是什么歌);<br>(2) 在风格、舞蹈、声音等方面的比较;<br>(3) 你更喜欢哪个,为什么。<br>注意:(1) 词数 80 左右,开头和结尾已给出,不计入总词数;<br>(2) 至少使用三种比较结构(más … que, tan … como, el/la más …)。', 'Hola, Pablo:', 'Un saludo,<br>(tu nombre)', 24),
], [
 PT('比较级', '1、3、5、12、25、26', 'más/menos … que，tan … como（形容词、副词），tanto/a/os/as + 名词 + como。', ['bueno → mejor，malo → peor']),
 PT('最高级', '4、8、11', 'el / la / los / las + más + 形容词 + de：la canción más famosa del grupo。'),
 PT('直接宾语代词', '2、13、14', 'lo / la / los / las 代替前面提到的东西或人，放在变位动词前。'),
 PT('双宾语 se lo / se la', '6、23', 'le / les 遇到 lo / la / los / las 时变成 se。'),
 PT('简单过去时', '9、28', '具体时间点的过去动作：debutó en 2020，grabamos un vídeo。'),
], [
 ['pegadizo, -a', 'adj.', '洗脑的，好记的', 'Es una canción muy pegadiza.'],
 ['el / la líder', 'n.', '队长', 'Karina es la líder.'],
 ['la voz', 'n.f.', '嗓音', 'Tiene una voz muy fuerte.'],
 ['rapear', 'v.', '说唱', 'Giselle rapea en tres idiomas.'],
 ['virtual', 'adj.', '虚拟的', 'Tienen versiones virtuales.'],
 ['la generación', 'n.f.', '一代', 'Es un grupo de la cuarta generación.'],
 ['convertirse en', 'v.', '变成', 'Se ha convertido en un grupo famoso.'],
 ['costar', 'v.', '价值，花费', 'El álbum costaba 25 euros.'],
 ['enseñar', 'v.', '给……看；教', 'Se la enseñé a mi hermano.'],
 ['grabar', 'v.', '录制', 'Grabamos un vídeo bailando.'],
 ['la visita', 'n.f.', '浏览量；访问', '¡Quinientas visitas!'],
 ['orgulloso, -a', 'adj.', '骄傲的', 'Estaba muy orgullosa.'],
])

# ---------- A2-04 男团：BTS ----------
save('a2-04', 'A2', 4, 'BTS 特辑', '男团', '不规则简单过去时与 por / para', ['a2-02', 'a2-09', 'a2-01', 'a2-05'], [
 MC([
  mc('BTS ___ en junio de 2013.', ['debutó', 'debutaba', 'ha debutado', 'debuta'], 'A', '具体日期，简单过去时。'),
  mc('El año pasado los miembros ___ el servicio militar.', ['terminaron', 'terminaban', 'han terminado', 'terminan'], 'A', 'el año pasado，简单过去时。'),
  mc('Ayer no ___ ver el directo porque tenía clase.', ['pude', 'podía', 'puedo', 'he podido'], 'A', 'poder 的不规则简单过去时 pude。'),
  mc('Compré las entradas ___ internet.', ['por', 'para', 'de', 'hasta'], 'A', '途径用 por。'),
  mc('Este regalo es ___ mi hermano, que es ARMY.', ['por', 'para', 'a', 'desde'], 'B', '对象用 para。'),
  mc('¿Qué ___ (tú) cuando escuchaste la noticia?', ['hiciste', 'hacías', 'has hecho', 'hacéis'], 'A', 'hacer 不规则简单过去时 hiciste。'),
  mc('Los fans ___ horas esperando delante del estadio.', ['estuvieron', 'estaban', 'están', 'estuvo'], 'A', 'estar 的不规则简单过去时 estuvieron。'),
  mc('Gracias ___ esperarnos tanto tiempo.', ['por', 'para', 'de', 'a'], 'A', 'gracias por + 原因。'),
 ], 2),
 CLOZE([
  'BTS es uno de los grupos más importantes de la historia del K-pop. Sus siete miembros, RM, Jin, Suga, j-hope, Jimin, V y Jungkook, {0} en 2013 con la agencia Big Hit.',
  'Entre 2022 y 2025, todos {1} el servicio militar obligatorio. Durante esos años los fans {2} pacientemente y escucharon los proyectos en solitario de cada miembro.',
  'En enero de 2026 el grupo {3} la gran noticia: un nuevo álbum, «ARIRANG», y una gira mundial. El nombre viene de una canción tradicional coreana muy famosa. Muchos fans {4} al leer el anuncio.',
  'El álbum {5} el 20 de marzo de 2026 y la gira empezó en abril en el estadio de Goyang. Yo {6} un mensaje a mi mejor amiga: «¡Vamos a ahorrar dinero {7} verlos en concierto!».',
 ], [
  cq(['debutaron', 'debutaban', 'debutan', 'han debutado'], 'A', 'en 2013，简单过去时复数。'),
  cq(['hicieron', 'hacían', 'hacen', 'harán'], 'A', 'hacer el servicio militar；已结束的时段看作整体。'),
  cq(['esperaron', 'esperaban', 'esperan', 'esperarán'], 'A', 'durante esos años 整体完成，与后面的 escucharon 平行。'),
  cq(['dio', 'daba', 'dará', 'dé'], 'A', 'dar la noticia；dar 的简单过去时 dio。'),
  cq(['lloraron', 'lloraban', 'lloran', 'llorarán'], 'A', '读到公告时的一次性反应。'),
  cq(['salió', 'salía', 'sale', 'ha salido'], 'A', '具体日期发行，简单过去时。'),
  cq(['le escribí', 'la escribí', 'le escribía', 'escribí le'], 'A', '间接宾语“给她”用 le；一次性动作用简单过去时。'),
  cq(['para', 'por', 'de', 'a'], 'A', '目的用 para + 原形。'),
 ], 2),
 READ([
  PASS('A', '演唱会现场', 'BTS concert stadium fans', [
   'Me llamo Sofía y soy ARMY desde 2018. Cuando los chicos se fueron al servicio militar, estuve muy triste. Pero mi hermana me dijo: «Ahora es el momento de aprender coreano para entenderlos mejor».',
   'Así que empecé a estudiar coreano por internet. Al principio era difícil, pero cada semana aprendía una canción nueva. En dos años aprendí a leer y escribir en coreano.',
   'Cuando anunciaron «ARIRANG», mi hermana y yo hicimos un plan: trabajamos todo el verano para pagar el viaje. El día del concierto llegamos al estadio a las nueve de la mañana. Cuando por fin salieron al escenario, no pude dejar de llorar.',
   '<span style="float:right">—Sofía（虚构人物）</span>'], [
   rq('¿Desde cuándo es ARMY Sofía?', ['Desde 2013.', 'Desde 2018.', 'Desde 2022.', 'Desde 2026.'], 'B', 'soy ARMY desde 2018。', 'soy ARMY desde 2018'),
   rq('¿Qué le aconsejó su hermana?', ['Olvidar al grupo.', 'Aprender coreano.', 'Viajar a Corea.', 'Escuchar otros grupos.'], 'B', 'es el momento de aprender coreano。', 'aprender coreano para entenderlos mejor'),
   rq('¿Cómo pagaron el viaje?', ['Con ayuda de sus padres.', 'Trabajando todo el verano.', 'Con una beca.', 'Vendiendo álbumes.'], 'B', 'trabajamos todo el verano para pagar el viaje。', 'trabajamos todo el verano para pagar el viaje'),
   rq('¿Qué le pasó a Sofía cuando salieron al escenario?', ['Se durmió.', 'Se fue a casa.', 'No pudo dejar de llorar.', 'Perdió su entrada.'], 'C', 'no pude dejar de llorar。', 'no pude dejar de llorar'),
  ]),
  PASS('B', '专辑实体', 'BTS Arirang album', [
   '«ARIRANG» es el quinto álbum de estudio de BTS. Salió el 20 de marzo de 2026 y es el primer álbum del grupo completo después de casi cuatro años.',
   'El título viene de «Arirang», una canción popular coreana que habla de separación (分离), distancia y reencuentro. Según la agencia, el álbum explora la identidad y las raíces (根) del grupo.',
   'Para acompañar el álbum, BTS empezó una gran gira mundial el 9 de abril de 2026 en el estadio de Goyang, en Corea del Sur. La gira tiene más de setenta conciertos en Asia, América, Europa y Australia.'], [
   rq('¿Qué número de álbum de estudio es «ARIRANG»?', ['El primero.', 'El tercero.', 'El quinto.', 'El séptimo.'], 'C', 'el quinto álbum de estudio。', 'el quinto álbum de estudio'),
   rq('¿De qué habla la canción tradicional «Arirang»?', ['De comida y fiestas.', 'De separación, distancia y reencuentro.', 'De deportes.', 'Del mar.'], 'B', 'habla de separación, distancia y reencuentro。', 'habla de separación (分离), distancia y reencuentro'),
   rq('¿Dónde empezó la gira?', ['En Seúl.', 'En Goyang.', 'En Tokio.', 'En Los Ángeles.'], 'B', 'en el estadio de Goyang。', 'en el estadio de Goyang'),
   rq('¿Qué frase es VERDADERA?', ['El álbum salió en abril.', 'La gira tiene menos de veinte conciertos.', 'Es el primer álbum del grupo completo en casi cuatro años.', 'El álbum no tiene relación con Corea.'], 'C', '原文第一段最后一句。', 'es el primer álbum del grupo completo'),
  ]),
 ], 4),
 VOC([
  'El día que salió «ARIRANG» me levanté a las cinco de la {0}. Quería escuchar el álbum en cuanto saliera. Mis padres {1} que estaba loca, pero luego lo escucharon conmigo.',
  'Mi canción favorita es la última, porque la letra habla de volver a {2} a las personas que quieres. Por la tarde fui a la tienda {3} comprar el CD, pero ya estaba {4}. Al final lo pedí {5} internet.',
 ], ['mañana', 'dijeron', 'ver', 'para', 'agotado', 'por'], 2),
 ESSAY('假如你叫 Hugo,上周末你做了一件和喜欢的歌手/组合有关的事(例如看演唱会、买专辑、看直播)。请给西班牙朋友 Inés 写一封邮件,内容包括:<br>(1) 你做了什么;<br>(2) 过程中发生了什么;<br>(3) 你的感受。<br>注意:(1) 词数 80 左右,开头和结尾已给出,不计入总词数;<br>(2) 至少使用三个不规则简单过去时动词,并正确使用 por 和 para。', 'Querida Inés:', 'Besos,<br>Hugo', 24),
], [
 PT('不规则简单过去时', '3、6、7、11、12、20', 'hacer → hizo/hicieron，estar → estuvieron，poder → pude，dar → dio，decir → dijeron。', ['ser / ir 共用：fui, fuiste, fue…']),
 PT('por 和 para', '4、5、8、16、28、30', 'para：目的、对象、期限；por：原因、途径（por internet）、gracias por。'),
 PT('简单过去时（规则）', '1、2、9、13、14', '具体时间点、已结束时段内完成的动作。'),
 PT('间接宾语代词 le', '15', '“给某人”：le escribí un mensaje。'),
 PT('desde 与时间', '17', 'soy ARMY desde 2018：从……起到现在。'),
], [
 ['el servicio militar', 'n.m.', '兵役', 'Hicieron el servicio militar.'],
 ['obligatorio, -a', 'adj.', '义务的，必须的', 'Es obligatorio en Corea.'],
 ['anunciar', 'v.', '宣布', 'Anunciaron un nuevo álbum.'],
 ['el anuncio', 'n.m.', '公告；广告', 'Lloré al leer el anuncio.'],
 ['la gira mundial', 'n.f.', '世界巡演', 'Empezaron una gira mundial.'],
 ['ahorrar', 'v.', '存钱，节省', 'Vamos a ahorrar dinero.'],
 ['tradicional', 'adj.', '传统的', 'Es una canción tradicional.'],
 ['el reencuentro', 'n.m.', '重逢', 'Habla de reencuentro.'],
 ['la identidad', 'n.f.', '身份，认同', 'Explora la identidad del grupo.'],
 ['en solitario', '短语', '个人的，单飞的', 'Escuchamos sus proyectos en solitario.'],
 ['dejar de + inf.', '短语', '停止', 'No pude dejar de llorar.'],
 ['pacientemente', 'adv.', '耐心地', 'Esperaron pacientemente.'],
])
