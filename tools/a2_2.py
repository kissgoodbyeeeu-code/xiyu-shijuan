from pb import *

# ---------- A2-05 国剧：入青云 ----------
save('a2-05', 'A2', 5, '《入青云》特辑', '国剧', '进行时与肯定命令式', ['a2-10', 'a2-12', 'a2-04', 'a2-08'], [
 MC([
  mc('—¿Qué haces? —___ el nuevo episodio de «Love in the Clouds».', ['Estoy viendo', 'Estoy visto', 'Soy viendo', 'Estaba ver'], 'A', 'estar + 副动词表示正在做。'),
  mc('¡___ (tú) esta serie, te va a encantar!', ['Mira', 'Miras', 'Mirar', 'Mire'], 'A', 'tú 的肯定命令式 = 第三人称单数现在时。'),
  mc('Cuando llegué, mi hermana ___ y no me oyó.', ['estaba llorando', 'está llorando', 'lloró', 'ha llorado'], 'A', '过去某时刻正在进行：estaba + 副动词。'),
  mc('¡___ aquí y siéntate conmigo! (venir)', ['Ven', 'Viene', 'Vienes', 'Venga'], 'A', 'venir 的 tú 命令式不规则：ven。'),
  mc('La protagonista ___ una gran guerrera antes del veneno.', ['era', 'estaba', 'fue siendo', 'está'], 'A', '过去的身份背景用 ser 的未完成过去时。'),
  mc('¡No me lo cuentes! ___ (decírmelo) mañana.', ['Dímelo', 'Me lo di', 'Me lo dices', 'Dilo me'], 'A', '代词连写在命令式后：di + me + lo → dímelo。'),
  mc('El estreno ___ el 8 de octubre de 2025.', ['fue', 'estuvo', 'era', 'estaba'], 'A', '事件发生用 ser：el estreno fue…'),
  mc('Leer el capítulo final me ___ (poner) muy nerviosa.', ['puso', 'ponía', 'pone a', 'pusé'], 'A', 'poner 的简单过去时 puso。'),
 ], 2),
 CLOZE([
  'Anoche, mientras mi madre {0} la cena, yo veía «Love in the Clouds» (《入青云》) en el móvil. Es una serie china de fantasía protagonizada por Hou Minghao y Lu Yuxiao.',
  'En la historia, Ming Yi es una diosa de la guerra que {1} siete años seguidos en una gran competición. Pero un día pierde contra Ji Bozai, un luchador que viene de un lugar de prisioneros.',
  'Después descubre que alguien la {2}: tiene veneno en el cuerpo y ha perdido su fuerza. Para encontrar el antídoto (解药), {3} esconder quién es y se acerca a Ji Bozai como bailarina.',
  'Mi madre entró en la habitación y me dijo: «¡{4} la tele, la cena está lista!». Yo le contesté: «¡Un momento! Ellos {5} a punto de besarse». Al final mi madre se sentó a mi lado y {6} el episodio conmigo. Ahora ella también {7} la serie.',
 ], [
  cq(['preparaba', 'preparó', 'ha preparado', 'prepara'], 'A', 'mientras 后的持续动作，用未完成过去时。'),
  cq(['ganó', 'ganaba', 'gana', 'ganará'], 'A', '“连续七年获胜”是已完成的整体事实，用简单过去时。'),
  cq(['ha envenenado', 'envenena', 'envenenará', 'envenenaba'], 'A', '对现在有影响的刚发生的事，用现在完成时。'),
  cq(['decide', 'decidía', 'decidió', 'decidido'], 'A', '介绍剧情用现在时。'),
  cq(['Apaga', 'Apagas', 'Apagar', 'Apague'], 'A', 'tú 的肯定命令式：apaga。'),
  cq(['están', 'son', 'hay', 'estaban'], 'A', 'estar a punto de = 正要；此刻正在播，用现在时。'),
  cq(['vio', 'veía', 'ha visto', 've'], 'A', '一次性完成的动作，简单过去时。'),
  cq(['está siguiendo', 'es siguiendo', 'estaba seguido', 'sigue a'], 'A', '现在正在追剧：estar + siguiendo。'),
 ], 2),
 READ([
  PASS('A', '剧照：青云大会', 'Love in the Clouds Hou Minghao Lu Yuxiao', [
   '«Love in the Clouds» (入青云) es una serie china de fantasía y romance que se estrenó en Youku el 8 de octubre de 2025. Tiene 36 episodios y está basada en una novela con el mismo nombre.',
   'Los protagonistas son Hou Minghao y Lu Yuxiao. Antes de esta serie, Hou Minghao ya era conocido por dramas históricos como «Dashing Youth» (少年白马醉春风). En la serie, Lu Yuxiao interpreta a una guerrera muy fuerte y Hou Minghao, a un luchador misterioso.',
   'La serie se puede ver también en otras plataformas internacionales, por eso tiene seguidores en muchos países de Asia y de América.'], [
   rq('¿Cuándo se estrenó la serie?', ['En octubre de 2025.', 'En marzo de 2026.', 'En diciembre de 2024.', 'En agosto de 2025.'], 'A', 'se estrenó en Youku el 8 de octubre de 2025。', 'el 8 de octubre de 2025'),
   rq('¿Cuántos episodios tiene?', ['24.', '36.', '40.', '48.'], 'B', 'Tiene 36 episodios。', 'Tiene 36 episodios'),
   rq('¿En qué está basada la serie?', ['En un videojuego.', 'En una novela.', 'En una película.', 'En una historia real.'], 'B', 'está basada en una novela。', 'está basada en una novela'),
   rq('¿Por qué tiene seguidores en muchos países?', ['Porque es gratis.', 'Porque se puede ver en otras plataformas internacionales.', 'Porque está en español.', 'Porque los actores son extranjeros.'], 'B', 'se puede ver también en otras plataformas internacionales。', 'se puede ver también en otras plataformas internacionales'),
  ]),
  PASS('B', '追剧笔记', 'chinese drama fan notebook', [
   'Querida Lin: ¿Todavía no has visto «Love in the Clouds»? ¡Empieza hoy mismo! Te doy unos consejos para disfrutarla más.',
   'Primero, mira el primer episodio entero: al principio hay muchos nombres y lugares, pero luego todo es más claro. Segundo, pon los subtítulos en español; así aprendes palabras nuevas. Tercero, ten pañuelos cerca, porque hay escenas muy tristes.',
   'Y lo más importante: no busques el final en internet. Yo lo hice y me arrepentí. Escríbeme cuando termines, ¡quiero hablar contigo de Ji Bozai!',
   '<span style="float:right">—Elena（虚构人物）</span>'], [
   rq('¿Qué le recomienda Elena a Lin sobre el primer episodio?', ['Saltarlo.', 'Verlo entero.', 'Verlo dos veces.', 'Verlo sin sonido.'], 'B', 'mira el primer episodio entero。', 'mira el primer episodio entero'),
   rq('¿Para qué sirven los subtítulos en español?', ['Para dormir mejor.', 'Para aprender palabras nuevas.', 'Para ver más rápido.', 'Para entender el chino.'], 'B', 'así aprendes palabras nuevas。', 'así aprendes palabras nuevas'),
   rq('¿Por qué necesita pañuelos?', ['Porque hace frío.', 'Porque hay escenas muy tristes.', 'Porque está enferma.', 'Porque come mientras mira.'], 'B', 'porque hay escenas muy tristes。', 'porque hay escenas muy tristes'),
   rq('¿Qué hizo Elena y luego lo lamentó?', ['Buscó el final en internet.', 'Vio la serie sin subtítulos.', 'Se durmió en el último episodio.', 'Le contó el final a Lin.'], 'A', 'no busques el final en internet. Yo lo hice y me arrepentí。', 'Yo lo hice y me arrepentí'),
  ]),
 ], 4),
 VOC([
  'Mi profesora de español siempre nos dice: «{0} series con subtítulos y aprenderéis más rápido». Por eso ahora estoy {1} un drama chino con subtítulos en español.',
  'Ayer, cuando mi padre llegó a casa, yo estaba {2} las palabras nuevas en un cuaderno. Me preguntó qué hacía y le expliqué: «La {3} principal es una guerrera, pero pierde su poder». Él me dijo: «{4} mucho, pero no te acuestes tarde». ¡Pero el final del episodio era tan {5} que no pude dormir!',
 ], ['Mirad', 'viendo', 'escribiendo', 'protagonista', 'Estudia', 'emocionante'], 2),
 ESSAY('你的西班牙朋友 Diego 想开始看中国电视剧。请给他写一封邮件,内容包括:<br>(1) 推荐一部你喜欢的剧并简单介绍;<br>(2) 告诉他你现在正在追的剧;<br>(3) 给他至少三条追剧建议。<br>注意:(1) 词数 80 左右,开头和结尾已给出,不计入总词数;<br>(2) 使用进行时(estar + gerundio)和 tú 的肯定命令式。', 'Hola, Diego:', 'Un abrazo,<br>(tu nombre)', 24),
], [
 PT('进行时', '1、3、14、22、23、作文', 'estar + 副动词表示正在做；过去正在做用 estaba + 副动词。', ['ver → viendo，escribir → escribiendo，seguir → siguiendo']),
 PT('tú 的肯定命令式', '2、4、6、13、21、25', '规则动词 = 现在时第三人称单数（mira, apaga）；不规则：ven, pon, di, haz, sal, ten, ve, sé。', ['代词连写在后：dímelo, siéntate']),
 PT('ser vs estar', '5、7、14', '事件发生用 ser；estar a punto de = 正要。'),
 PT('三种过去时的选择', '8、9、10、11、15', '背景（未完成）、一次性事件（简单过去）、对现在有影响（现在完成）。'),
 PT('阅读：建议类文章', '21–24', 'Primero / Segundo / Tercero / Lo más importante 是建议的标志词。'),
], [
 ['estrenarse', 'v.', '首播', 'La serie se estrenó en octubre.'],
 ['la fantasía', 'n.f.', '奇幻', 'Es una serie de fantasía.'],
 ['la diosa', 'n.f.', '女神', 'Es una diosa de la guerra.'],
 ['el / la guerrero, -a', 'n.', '战士', 'Interpreta a una guerrera.'],
 ['el veneno', 'n.m.', '毒药', 'Tiene veneno en el cuerpo.'],
 ['esconder', 'v.', '隐藏', 'Decide esconder quién es.'],
 ['acercarse a', 'v.', '接近', 'Se acerca a Ji Bozai.'],
 ['el / la bailarín, -ina', 'n.', '舞者', 'Se disfraza de bailarina.'],
 ['interpretar', 'v.', '饰演', 'Interpreta a una guerrera.'],
 ['estar a punto de', '短语', '正要', 'Están a punto de besarse.'],
 ['el pañuelo', 'n.m.', '纸巾；手帕', 'Ten pañuelos cerca.'],
 ['arrepentirse', 'v.', '后悔', 'Lo hice y me arrepentí.'],
])

# ---------- A2-06 女团：IVE ----------
save('a2-06', 'A2', 6, 'IVE 特辑', '女团', 'ser vs estar 与代词式动词', ['a2-08', 'a2-11', 'a1-06', 'a2-03'], [
 MC([
  mc('IVE ___ un grupo de Starship Entertainment.', ['es', 'está', 'hay', 'son'], 'A', '身份用 ser。'),
  mc('El fanmeeting ___ en un teatro de Madrid.', ['es', 'está', 'hay', 'son'], 'A', '活动地点用 ser。'),
  mc('Las entradas ya ___ agotadas.', ['son', 'están', 'hay', 'es'], 'B', '结果状态用 estar。'),
  mc('Rei es de Japón, pero ahora ___ en Corea.', ['vive', 'es', 'hay', 'está a'], 'A', '居住地：vive en…'),
  mc('Cuando era pequeña, Wonyoung ya ___ muy alta.', ['era', 'estaba', 'fue', 'es'], 'A', '外貌特征用 ser，过去背景用未完成过去时。'),
  mc('Mi hermana ___ de Yujin cuando la vio en un programa.', ['se enamoró', 'enamoró', 'se enamoraba', 'enamoraba'], 'A', 'enamorarse de 代词式，一次性事件。'),
  mc('Después del concierto, nosotras ___ en el hotel.', ['nos quedamos', 'quedamos', 'se quedaron', 'quedaron'], 'A', 'quedarse = 留下，nos 随主语。'),
  mc('¡Qué rica ___ esta tarta! (今天吃的)', ['es', 'está', 'hay', 'son'], 'B', 'estar rico = 好吃。'),
 ], 2),
 CLOZE([
  'IVE {0} el 1 de diciembre de 2021 con la canción «Eleven». El grupo tiene seis miembros: Yujin, Gaeul, Rei, Wonyoung, Liz y Leeseo. Yujin {1} la líder y Leeseo es la más joven.',
  'Muchas fans las admiran porque {2} muy seguras de sí mismas. Su canción «I AM» habla de quererse a una misma. Cuando la escuché por primera vez, yo {3} muy triste por un examen, pero la canción me ayudó mucho.',
  'El año pasado mi amiga Paula y yo {4} a ver a IVE en un festival. El festival {5} en un parque enorme. {6} allí desde las diez de la mañana hasta medianoche. Al día siguiente, Paula {7} en la cama todo el día porque estaba agotada.',
 ], [
  cq(['debutó', 'debutaba', 'ha debutado', 'debuta'], 'A', '具体日期，简单过去时。'),
  cq(['es', 'está', 'hay', 'son'], 'A', '身份：es la líder。'),
  cq(['parecen', 'son parecen', 'están parecido', 'parece'], 'A', 'parecer = 看起来，主语复数 parecen。'),
  cq(['estaba', 'era', 'estuve', 'fui'], 'A', '过去暂时的心情，背景用 estaba。'),
  cq(['fuimos', 'íbamos', 'hemos ido', 'vamos'], 'A', 'el año pasado 的一次性事件。'),
  cq(['fue', 'estuvo', 'era', 'estaba'], 'A', '活动在哪里举行用 ser，简单过去时 fue。'),
  cq(['Estuvimos', 'Fuimos', 'Éramos', 'Hemos'], 'A', '在某地待了多久：estuvimos（estar 不规则简单过去时）。'),
  cq(['se quedó', 'quedó', 'se quedaba', 'quedaba'], 'A', 'quedarse en la cama = 待在床上。'),
 ], 2),
 READ([
  PASS('A', '舞台照', 'IVE stage performance', [
   'IVE es uno de los grupos femeninos más populares de la cuarta generación del K-pop. Debutó en 2021 con «Eleven» y un año después tuvo un gran éxito con «Love Dive».',
   'El grupo es famoso por su imagen elegante y segura. En sus canciones, las chicas no esperan a que alguien las quiera: se quieren a sí mismas primero. Por eso muchas jóvenes dicen que IVE les da confianza.',
   'Además de cantar, varias miembros participan en programas de televisión. Liz es conocida por su voz dulce y Gaeul, por su baile.'], [
   rq('¿Con qué canción debutó IVE?', ['«Love Dive».', '«Eleven».', '«I AM».', '«Kitsch».'], 'B', 'Debutó en 2021 con «Eleven»。', 'Debutó en 2021 con «Eleven»'),
   rq('¿Cuál fue su gran éxito un año después?', ['«Eleven».', '«Love Dive».', '«Next Level».', '«Supernova».'], 'B', 'un año después tuvo un gran éxito con «Love Dive»。', 'tuvo un gran éxito con «Love Dive»'),
   rq('Según el texto, IVE da a muchas jóvenes ___.', ['miedo', 'confianza', 'trabajo', 'dinero'], 'B', 'IVE les da confianza。', 'IVE les da confianza'),
   rq('¿Por qué es conocida Liz?', ['Por su baile.', 'Por su voz dulce.', 'Por ser la líder.', 'Por ser la más joven.'], 'B', 'Liz es conocida por su voz dulce。', 'Liz es conocida por su voz dulce'),
  ]),
  PASS('B', '粉丝见面会门票', 'kpop fanmeeting ticket', [
   'Mi primer fanmeeting fue el año pasado. Era invierno y hacía mucho frío, pero yo estaba tan emocionada que no lo sentía. La cola era larguísima: había fans de Francia, Italia y Portugal.',
   'Dentro, el teatro era pequeño y muy bonito. Las chicas jugaron con nosotros, cantaron tres canciones y contestaron preguntas. Cuando Rei dijo «¡Os quiero!» en español, todo el público gritó.',
   'Después me quedé un rato fuera con otras fans. Nos hicimos fotos y nos dimos los números de teléfono. Desde entonces somos amigas y nos llamamos casi todos los días.',
   '<span style="float:right">—Noa（虚构人物）</span>'], [
   rq('¿Cómo estaba Noa aquel día?', ['Cansada.', 'Muy emocionada.', 'Enfadada.', 'Enferma.'], 'B', 'yo estaba tan emocionada。', 'yo estaba tan emocionada'),
   rq('¿Cómo era el teatro?', ['Grande y moderno.', 'Pequeño y muy bonito.', 'Sucio.', 'Al aire libre.'], 'B', 'el teatro era pequeño y muy bonito。', 'el teatro era pequeño y muy bonito'),
   rq('¿Qué hizo el público cuando Rei habló en español?', ['Se fue.', 'Gritó.', 'Lloró en silencio.', 'Se sentó.'], 'B', 'todo el público gritó。', 'todo el público gritó'),
   rq('¿Qué pasó después del fanmeeting?', ['Noa se perdió.', 'Noa hizo nuevas amigas.', 'Noa conoció a Rei.', 'Noa volvió a entrar.'], 'B', 'Desde entonces somos amigas。', 'Desde entonces somos amigas'),
  ]),
 ], 4),
 VOC([
  'El concierto {0} el sábado en el estadio de la ciudad. Yo estaba muy {1} porque era mi primera vez. Mi madre me dijo: «Si te pierdes, {2} tranquila y llámame».',
  'Al final todo salió bien. Las chicas {3} guapísimas con sus vestidos blancos. Cuando terminó, mis amigas y yo nos {4} en una cafetería cerca del estadio hasta las doce. Al día siguiente me {5} en la cama hasta mediodía.',
 ], ['fue', 'nerviosa', 'quédate', 'estaban', 'quedamos', 'quedé'], 2),
 ESSAY('假如你叫 Sara,上个月参加了一次活动(粉丝见面会、签售会、演唱会或线上活动)。请给西班牙朋友 Martina 写一封邮件,内容包括:<br>(1) 活动在哪里、什么时候举行;<br>(2) 当时的情况和你的心情;<br>(3) 活动之后你做了什么。<br>注意:(1) 词数 80 左右,开头和结尾已给出,不计入总词数;<br>(2) 正确使用 ser 和 estar,并至少用一个代词式动词(quedarse, irse 等)。', 'Querida Martina:', 'Besos,<br>Sara', 24),
], [
 PT('ser vs estar 进阶', '1、2、3、5、8、10、14、23、28', '事件地点用 ser（el concierto fue en…）；物体位置、结果状态、心情用 estar（agotadas, emocionada）。', ['estar guapa = 今天很漂亮', 'estar rico = 好吃']),
 PT('代词式动词', '6、7、16、27、29、30', 'quedarse（留下）、enamorarse de（爱上）、irse（离开）：se 随主语变。', ['命令式连写：quédate']),
 PT('未完成过去时：描写', '12、21', '天气、心情、场景：hacía frío, estaba emocionada, el teatro era pequeño。'),
 PT('estar 的不规则简单过去时', '15', 'estuve, estuviste, estuvo, estuvimos, estuvisteis, estuvieron。'),
], [
 ['admirar', 'v.', '欣赏，钦佩', 'Muchas fans las admiran.'],
 ['seguro, -a de sí mismo, -a', '短语', '自信的', 'Parecen muy seguras de sí mismas.'],
 ['quererse', 'v.', '爱自己；相爱', 'Habla de quererse a una misma.'],
 ['la confianza', 'n.f.', '自信；信任', 'IVE les da confianza.'],
 ['elegante', 'adj.', '优雅的', 'Tienen una imagen elegante.'],
 ['el fanmeeting', 'n.m.', '粉丝见面会', 'Mi primer fanmeeting fue en invierno.'],
 ['la cola', 'n.f.', '队伍', 'La cola era larguísima.'],
 ['quedarse', 'v.', '留下', 'Me quedé un rato fuera.'],
 ['hacerse fotos', '短语', '拍照', 'Nos hicimos fotos.'],
 ['agotado, -a', 'adj.', '筋疲力尽的；售罄的', 'Estaba agotada.'],
 ['enamorarse de', 'v.', '爱上', 'Se enamoró de Yujin.'],
 ['el teatro', 'n.m.', '剧院', 'El teatro era pequeño.'],
])
