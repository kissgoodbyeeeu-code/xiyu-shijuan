from pb import *

# ---------- A2-17 女团：NMIXX ----------
save('a2-17', 'A2', 17, 'NMIXX 特辑', '女团', '进行时与 por / para', ['a2-10', 'a2-09', 'a2-02', 'a2-06'], [
 MC([
  mc('En este momento NMIXX ___ un concierto en Seúl.', ['está dando', 'está dado', 'es dando', 'estaba dar'], 'A', '此刻正在进行：estar + 副动词。'),
  mc('Cuando la llamé, Haewon ___ en el estudio.', ['estaba ensayando', 'está ensayando', 'ensayó', 'ha ensayado'], 'A', '过去某时正在进行：estaba + 副动词。'),
  mc('NMIXX debutó ___ JYP Entertainment en 2022.', ['con', 'por', 'para', 'desde'], 'A', 'debutar con + 公司。'),
  mc('Este peluche es ___ mi hermana pequeña.', ['para', 'por', 'de para', 'hasta'], 'A', '对象：para。'),
  mc('Las chicas se hicieron famosas ___ su forma de mezclar estilos.', ['por', 'para', 'con para', 'desde'], 'A', '原因：por。'),
  mc('—¿Qué estás haciendo? —Estoy ___ la letra en español.', ['traduciendo', 'traducido', 'traduciendo a', 'traducir'], 'A', 'traducir → traduciendo。'),
  mc('Mi tía nació en Australia y ___ allí hasta los quince años.', ['vivió', 'vivía ya', 'vive', 'ha vivido'], 'A', '有明确终点的时段，简单过去时。'),
  mc('—¿Me prestas tus auriculares? —Sí, ___ los presto.', ['te', 'se', 'le', 'me'], 'A', '借给你：te los presto。'),
 ], 2),
 CLOZE([
  'NMIXX es un grupo de JYP Entertainment que debutó el 22 de febrero de 2022 con «O.O». Su estilo se llama «MIXX pop» porque {0} diferentes géneros en una misma canción.',
  'Ahora el grupo tiene seis miembros: Lily, Haewon, Sullyoon, Bae, Jiwoo y Kyujin. Haewon es la líder. Lily {1} en Australia y canta con una voz muy potente.',
  'Ahora mismo yo {2} su último álbum mientras escribo esto. Mi madre me está {3} desde la cocina: «¡Baja el volumen!». Pero no puedo, ¡la canción es demasiado buena!',
  'El mes pasado mi amiga y yo fuimos a una tienda de K-pop {4} comprar su álbum. Lo pagamos {5} tarjeta y, al salir, vimos un cartel: «Concurso de baile de NMIXX». Nos inscribimos y ahora estamos {6} cada tarde {7} el concurso.',
 ], [
  cq(['mezcla', 'mezclaba', 'mezcló', 'mezclar'], 'A', '现在的特点，现在时单数（主语 su estilo）。'),
  cq(['creció', 'crecía', 'crece', 'crecido'], 'A', '成长经历（已结束），简单过去时。'),
  cq(['estoy escuchando', 'estaba escuchando', 'escuché', 'he escuchado'], 'A', 'ahora mismo + 进行时。'),
  cq(['gritando', 'gritado', 'gritar', 'grita'], 'A', 'está + gritando。'),
  cq(['para', 'por', 'de', 'hasta'], 'A', '目的：para + 原形。'),
  cq(['con', 'por', 'para', 'de'], 'A', '用卡付款：pagar con tarjeta。'),
  cq(['ensayando', 'ensayado', 'ensayar', 'ensaya'], 'A', 'estamos + ensayando。'),
  cq(['para', 'por', 'desde', 'hasta'], 'A', '为了比赛（目的、期限）：para el concurso。'),
 ], 2),
 READ([
  PASS('A', '舞台照', 'NMIXX stage performance', [
   'NMIXX es conocido como un grupo de «voces fuertes». Sus miembros cantan en directo notas muy altas mientras bailan, algo que no es nada fácil.',
   'El nombre mezcla «N» (nuevo) y «MIX» (mezcla). Sus canciones cambian de ritmo varias veces: empiezan con un estilo y de repente pasan a otro completamente diferente. Por eso, algunas personas dicen que al principio sus canciones son difíciles de escuchar, pero que después «enganchan».',
   'Sus fans se llaman NSWER, porque para el grupo los fans son la «respuesta».'], [
   rq('¿Por qué es conocido NMIXX?', ['Por sus películas.', 'Por sus voces fuertes.', 'Por sus programas de cocina.', 'Por sus fotos.'], 'B', 'un grupo de «voces fuertes»。', 'un grupo de «voces fuertes»'),
   rq('¿Qué significa «MIX» en el nombre?', ['Nuevo.', 'Mezcla.', 'Música.', 'Mujer.'], 'B', '«MIX» (mezcla)。', '«MIX» (mezcla)'),
   rq('¿Qué dicen algunas personas de sus canciones?', ['Son aburridas.', 'Al principio son difíciles, pero después enganchan.', 'Son muy cortas.', 'Son todas iguales.'], 'B', 'al principio sus canciones son difíciles … después «enganchan»。', 'después «enganchan»'),
   rq('¿Por qué los fans se llaman NSWER?', ['Porque son la «respuesta» para el grupo.', 'Porque es una palabra coreana.', 'Porque son nuevos.', 'Porque bailan.'], 'A', 'los fans son la «respuesta»。', 'los fans son la «respuesta»'),
  ]),
  PASS('B', '学校广播通知', 'school announcement', [
   'Atención, estudiantes: el club de K-pop está buscando nuevos miembros. Si te gusta bailar o cantar, esta es tu oportunidad.',
   'Nos reunimos los martes y los jueves, de cinco a siete, en el gimnasio. No necesitas experiencia: los miembros mayores te van a enseñar. En este momento estamos preparando una actuación para la fiesta de fin de curso.',
   'Para apuntarte, habla con la profesora Ruiz o escríbenos un mensaje por la web del instituto. ¡Te esperamos!'], [
   rq('¿Qué está buscando el club?', ['Un profesor.', 'Nuevos miembros.', 'Dinero.', 'Un gimnasio.'], 'B', 'el club de K-pop está buscando nuevos miembros。', 'está buscando nuevos miembros'),
   rq('¿Cuándo se reúnen?', ['Lunes y miércoles.', 'Martes y jueves.', 'Todos los días.', 'Los sábados.'], 'B', 'los martes y los jueves。', 'los martes y los jueves'),
   rq('¿Qué están preparando ahora?', ['Un viaje.', 'Una actuación para la fiesta de fin de curso.', 'Un examen.', 'Un vídeo musical.'], 'B', 'estamos preparando una actuación para la fiesta de fin de curso。', 'estamos preparando una actuación'),
   rq('¿Cómo puedes apuntarte?', ['Por teléfono.', 'Hablando con la profesora Ruiz o por la web.', 'Pagando 10 euros.', 'Haciendo un examen.'], 'B', 'habla con la profesora Ruiz o escríbenos un mensaje por la web。', 'habla con la profesora Ruiz'),
  ]),
 ], 4),
 VOC([
  'Hola, Ana: te escribo {0} contarte una noticia. ¡Me he apuntado al club de K-pop del instituto! Ahora mismo estoy {1} en el gimnasio, esperando a mis compañeros.',
  'Estamos {2} una coreografía de NMIXX {3} la fiesta de fin de curso. Es muy difícil, pero la profesora nos está {4} mucho. Gracias {5} animarme a apuntarme. ¡Eres la mejor!',
 ], ['para', 'sentada', 'preparando', 'para', 'ayudando', 'por'], 2),
 ESSAY('学校要成立一个新的兴趣社团(K-pop、追剧、语言交换等任选)。请用西班牙语写一则招新通知,内容包括:<br>(1) 社团名称和活动内容;<br>(2) 活动时间、地点;<br>(3) 社团现在正在准备的活动和报名方式。<br>注意:(1) 词数 80 左右,开头和结尾已给出,不计入总词数;<br>(2) 使用进行时,并正确使用 por 和 para。', '¡Atención, estudiantes!', '¡Te esperamos!', 24),
], [
 PT('进行时', '1、2、6、11、12、22、23、24、26、27、29', 'estar + 副动词：estoy escuchando, está gritando, estamos ensayando；过去：estaba ensayando。', ['traducir → traduciendo，leer → leyendo']),
 PT('por 和 para', '3、4、5、13、14、16、25、28、30', 'para：目的、对象、期限；por：原因（por su forma de…）、gracias por；pagar con tarjeta。'),
 PT('简单过去时（有终点的时段）', '7、10', 'vivió allí hasta los quince años, creció en Australia。'),
 PT('间接 + 直接宾语', '8', 'te los presto（我把它们借给你）。'),
], [
 ['mezclar', 'v.', '混合', 'Mezcla diferentes géneros.'],
 ['el género', 'n.m.', '（音乐）类型', 'Une varios géneros.'],
 ['en directo', '短语', '现场', 'Cantan en directo.'],
 ['el ritmo', 'n.m.', '节奏', 'Cambian de ritmo.'],
 ['de repente', '短语', '突然', 'De repente pasan a otro estilo.'],
 ['enganchar', 'v.', '让人上瘾', 'Sus canciones enganchan.'],
 ['la respuesta', 'n.f.', '回答', 'Los fans son la respuesta.'],
 ['apuntarse', 'v.', '报名', 'Me he apuntado al club.'],
 ['reunirse', 'v.', '聚会，集合', 'Nos reunimos los martes.'],
 ['la actuación', 'n.f.', '表演', 'Preparamos una actuación.'],
 ['prestar', 'v.', '借给', 'Te los presto.'],
 ['animar', 'v.', '鼓励', 'Gracias por animarme.'],
])

# ---------- A2-18 国剧明星：新生代演员 ----------
save('a2-18', 'A2', 18, '内娱新生代演员特辑', '国剧', '综合复习：过去时、ser/estar 与比较', ['a2-04', 'a2-08', 'a2-07', 'a2-05', 'a1-09'], [
 MC([
  mc('Zhang Linghe ___ muy famoso en 2026 gracias a «Pursuit of Jade».', ['se hizo', 'se hacía', 'hizo', 'se ha hecho ayer'], 'A', 'hacerse famoso = 成名；2026 年的一次性变化。'),
  mc('Hou Minghao y Lu Yuxiao ___ los protagonistas de «Love in the Clouds».', ['son', 'están', 'hay', 'estaban'], 'A', '身份用 ser。'),
  mc('La fiesta de fin de rodaje ___ en un hotel del centro.', ['fue', 'estuvo a', 'era siendo', 'hubo'], 'A', '事件发生的地点用 ser。'),
  mc('Mi hermana ___ muy contenta cuando ganó el premio.', ['estaba', 'era', 'fue', 'es'], 'A', '当时的心情，estar 的未完成过去时。'),
  mc('Este año ___ (yo) tres series de Song Weilong.', ['he visto', 'vi', 'veía', 'he vido'], 'A', 'este año，现在完成时。'),
  mc('A mi prima le ___ mucho los dramas históricos.', ['gustan', 'gusta', 'gustaba ya', 'gustamos'], 'A', 'los dramas 复数，gustan。'),
  mc('Para mí, Bao Shangen actúa ___ bien como las actrices mayores.', ['tan', 'tanto', 'más', 'muy'], 'A', 'tan + 副词 + como。'),
  mc('Wang Anyu ___ rodando una nueva serie con Zhang Ruonan.', ['estaba', 'era', 'fue', 'ha'], 'A', '过去某时正在进行：estaba rodando。'),
 ], 2),
 CLOZE([
  'En los últimos años, muchos actores jóvenes chinos {0} muy populares, también fuera de China. Gracias a plataformas como Netflix, fans de todo el mundo ven sus series con subtítulos.',
  'Por ejemplo, Hou Minghao protagonizó la serie de fantasía «Love in the Clouds» en 2025. Song Weilong {1} con Zhao Jinmai en «骄阳似我», que se estrenó en diciembre de ese año. Y en 2026 Zhang Linghe y Tian Xiwei {2} un gran éxito con «Pursuit of Jade».',
  'Mi actor favorito es Zhang Linghe. Antes no lo {3}, pero mi amiga me recomendó su serie. Cuando vi el primer episodio, {4} enganchada. Para mí, actúa {5} que muchos actores mayores.',
  'Este año {6} todas sus series y he aprendido muchas palabras en chino. Mi madre dice que estoy obsesionada, pero yo creo que {7} aprendiendo mucho.',
 ], [
  cq(['se han hecho', 'se hicieron ya', 'se hacen ya', 'hacen'], 'A', 'en los últimos años（到现在为止），现在完成时。'),
  cq(['trabajó', 'trabajaba', 'trabaja', 'ha trabajado'], 'A', '具体作品（2025 年），简单过去时。'),
  cq(['tuvieron', 'tenían', 'han tenido ya', 'tienen'], 'A', 'en 2026 + 一次性成功，简单过去时。'),
  cq(['conocía', 'conocí', 'conozco', 'he conocido'], 'A', '“以前不认识他”是状态，未完成过去时。'),
  cq(['me quedé', 'me quedaba', 'quedé', 'me quedo'], 'A', 'quedarse enganchada = 一下子入迷了（一次性变化）。'),
  cq(['mejor', 'más bien', 'más bueno', 'tan bien'], 'A', 'bien 的比较级：mejor que。'),
  cq(['he visto', 'vi', 'veía', 'veré'], 'A', 'este año，现在完成时。'),
  cq(['estoy', 'soy', 'he', 'hay'], 'A', '进行时：estoy aprendiendo。'),
 ], 2),
 READ([
  PASS('A', '杂志内页', 'entertainment magazine page', [
   'Revista «Joven»: cinco actores chinos que debes conocer.',
   'Hou Minghao: protagonista de «Love in the Clouds» (2025), una serie de fantasía con 36 episodios. Antes ya era famoso por dramas históricos.',
   'Song Weilong: en diciembre de 2025 estrenó «骄阳似我» con Zhao Jinmai, una serie romántica moderna. Zhang Linghe y Tian Xiwei: protagonistas de «Pursuit of Jade» (2026), una historia de amor entre un marqués y una chica que vende carne. Bao Shangen: actriz de «炽夏» (2026), una historia de amor juvenil.'], [
   rq('¿Qué tipo de serie es «Love in the Clouds»?', ['Moderna.', 'De fantasía.', 'De terror.', 'Policíaca.'], 'B', 'una serie de fantasía。', 'una serie de fantasía'),
   rq('¿Con quién protagoniza Song Weilong «骄阳似我»?', ['Con Tian Xiwei.', 'Con Zhao Jinmai.', 'Con Bao Shangen.', 'Con Lu Yuxiao.'], 'B', 'con Zhao Jinmai。', 'con Zhao Jinmai'),
   rq('¿Qué historia cuenta «Pursuit of Jade»?', ['La de dos estudiantes.', 'La de un marqués y una chica que vende carne.', 'La de una cantante.', 'La de dos policías.'], 'B', 'entre un marqués y una chica que vende carne。', 'entre un marqués y una chica que vende carne'),
   rq('¿Cuántos actores presenta la revista?', ['Tres.', 'Cuatro.', 'Cinco.', 'Seis.'], 'C', 'cinco actores chinos。', 'cinco actores chinos'),
  ]),
  PASS('B', '追星日记', 'fan diary desk', [
   'Querido diario: hoy ha sido un día perfecto. Esta mañana he visto en internet que mi actor favorito va a venir a un evento en Shanghái, donde vive mi tía.',
   'Mi tía me ha dicho que puedo quedarme en su casa. Mis padres al principio no querían, porque estoy en época de exámenes. Pero les he prometido estudiar mucho y al final han dicho que sí.',
   'Ahora estoy muy nerviosa. Cuando era pequeña, siempre soñaba con ver a un actor famoso en persona. ¡Y por fin va a pasar!',
   '<span style="float:right">—Xiaoyu（虚构人物）</span>'], [
   rq('¿Dónde va a ser el evento?', ['En Pekín.', 'En Shanghái.', 'En Madrid.', 'En Seúl.'], 'B', 'un evento en Shanghái。', 'un evento en Shanghái'),
   rq('¿Por qué no querían sus padres al principio?', ['Porque era caro.', 'Porque está en época de exámenes.', 'Porque no conocen a la tía.', 'Porque está enferma.'], 'B', 'porque estoy en época de exámenes。', 'porque estoy en época de exámenes'),
   rq('¿Qué prometió Xiaoyu?', ['Estudiar mucho.', 'Volver temprano.', 'Llamar cada día.', 'No gastar dinero.'], 'A', 'les he prometido estudiar mucho。', 'les he prometido estudiar mucho'),
   rq('¿Con qué soñaba de pequeña?', ['Con ser actriz.', 'Con ver a un actor famoso en persona.', 'Con vivir en Shanghái.', 'Con viajar a Corea.'], 'B', 'soñaba con ver a un actor famoso en persona。', 'soñaba con ver a un actor famoso en persona'),
  ]),
 ], 4),
 VOC([
  'Cuando era pequeña, {0} ver dramas con mi madre todas las noches. Mi actor favorito era el {1} guapo de la tele, según yo.',
  'Hoy las cosas han {2}: ahora veo las series en el móvil y muchas veces con subtítulos en español. Este año he {3} más de diez series chinas. Mi madre dice que soy una experta, y es {4}: ¡sé el nombre de todos los actores! Pero todavía no he {5} a ninguno en persona.',
 ], ['solía', 'más', 'cambiado', 'visto', 'verdad', 'visto'], 2),
 ESSAY('学校西语杂志要做一期“Mi actor / actriz favorito/a”专栏。请写一篇短文,介绍你喜欢的一位演员或歌手,内容包括:<br>(1) 他/她是谁,演过或唱过什么作品;<br>(2) 你是怎么喜欢上他/她的;<br>(3) 你为什么喜欢他/她(可以和别人比较)。<br>注意:(1) 词数 80 左右,开头和结尾已给出,不计入总词数;<br>(2) 综合使用本册学过的过去时、ser/estar 和比较级。', 'Mi actor / actriz favorito/a', '(tu nombre)', 24),
], [
 PT('三种过去时综合', '1、5、8、9、10、11、12、13、15、22、23、27、28', '简单过去时（2025 年拍了、那一刻入迷）；未完成过去时（以前不认识、小时候常常）；现在完成时（este año, en los últimos años）。'),
 PT('ser vs estar', '2、3、4、16', '身份、事件用 ser；心情、进行时用 estar。'),
 PT('比较级', '7、14', 'tan bien como, mejor que。'),
 PT('soler + 原形', '25', '习惯做：solía ver dramas（以前常常看剧）。'),
], [
 ['hacerse famoso, -a', '短语', '成名', 'Se hizo famoso en 2026.'],
 ['protagonizar', 'v.', '主演', 'Protagonizó una serie de fantasía.'],
 ['el rodaje', 'n.m.', '拍摄', 'La fiesta de fin de rodaje fue en un hotel.'],
 ['rodar', 'v.', '拍摄（影视）', 'Está rodando una serie.'],
 ['actuar', 'v.', '表演', 'Actúa muy bien.'],
 ['quedarse enganchado, -a', '短语', '入迷', 'Me quedé enganchada.'],
 ['obsesionado, -a', 'adj.', '着迷的', 'Dice que estoy obsesionada.'],
 ['el evento', 'n.m.', '活动', 'Va a venir a un evento.'],
 ['en persona', '短语', '亲眼，本人', 'Quiero verlo en persona.'],
 ['prometer', 'v.', '承诺', 'Les he prometido estudiar.'],
 ['soler', 'v.', '习惯于', 'Solía ver dramas con mi madre.'],
 ['la época de exámenes', 'n.f.', '考试季', 'Estoy en época de exámenes.'],
])
