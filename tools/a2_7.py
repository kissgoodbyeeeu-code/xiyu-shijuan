from pb import *

# ---------- A2-15 女团：BABYMONSTER ----------
save('a2-15', 'A2', 15, 'BABYMONSTER 特辑', '女团', '简单过去时综合与比较级', ['a2-01', 'a2-02', 'a2-07', 'a2-11'], [
 MC([
  mc('BABYMONSTER ___ su primera canción, «Batter Up», en noviembre de 2023.', ['lanzó', 'lanzaba', 'ha lanzado', 'lanza'], 'A', '具体时间，简单过去时。'),
  mc('El grupo tiene siete miembros. Es más grande ___ muchos otros grupos.', ['que', 'como', 'de', 'tan'], 'A', 'más … que。'),
  mc('Pharita y Chiquita ___ de Tailandia.', ['son', 'están', 'hay', 'es'], 'A', '来源用 ser。'),
  mc('Ayer ___ (yo) su vídeo tres veces.', ['vi', 'veía', 'he visto', 'vio'], 'A', 'ayer + 一次性，yo 形式 vi。'),
  mc('Mis amigos ___ la coreografía en una semana.', ['aprendieron', 'aprendían', 'aprenden', 'han aprendido ayer'], 'A', '一段时间内完成，简单过去时。'),
  mc('Chiquita es la ___ joven del grupo.', ['más', 'muy', 'tan', 'menos de'], 'A', '最高级：la más joven。'),
  mc('Anoche me ___ tarde viendo sus vídeos.', ['acosté', 'acostaba', 'acuesto', 'he acostado'], 'A', 'anoche + acostarse 的简单过去时。'),
  mc('Su voz es ___ potente como la de una cantante profesional.', ['tan', 'tanto', 'más', 'muy'], 'A', 'tan … como。'),
 ], 2),
 CLOZE([
  'BABYMONSTER es un grupo de YG Entertainment, la misma agencia de BLACKPINK. Tiene siete miembros: Ruka, Pharita, Asa, Ahyeon, Rami, Rora y Chiquita. Dos {0} tailandesas y dos, japonesas.',
  'El grupo {1} su primera canción, «Batter Up», en noviembre de 2023. En abril de 2024 {2} su primer mini álbum con la canción «Sheesh». Muchos fans dicen que sus voces son {3} fuertes que las de otros grupos nuevos.',
  'Yo las {4} por casualidad. Estaba en un centro comercial y {5} sonar «Sheesh». Me gustó tanto que busqué la canción en el móvil. Esa misma noche {6} todos sus vídeos.',
  'Ahora mi canción favorita es «Batter Up», pero mi hermana prefiere «Sheesh». Para ella, Ahyeon canta {7} que nadie.',
 ], [
  cq(['son', 'están', 'hay', 'es'], 'A', '国籍用 ser，复数。'),
  cq(['lanzó', 'lanzaba', 'lanza', 'ha lanzado'], 'A', 'en noviembre de 2023，简单过去时。'),
  cq(['sacó', 'sacaba', 'saca', 'sacará'], 'A', 'en abril de 2024，简单过去时。'),
  cq(['más', 'tan', 'muy', 'mejor'], 'A', 'más … que 比较。'),
  cq(['descubrí', 'descubría', 'he descubierto ya', 'descubro'], 'A', '一次性事件：发现了她们。'),
  cq(['oí', 'oía', 'oigo', 'he oído'], 'A', '一次性的感知：听到了。'),
  cq(['vi', 'veía', 'veo', 'vea'], 'A', 'esa misma noche 一次性完成。'),
  cq(['mejor', 'más bien', 'más bueno', 'buenísimo'], 'A', 'bien 的比较级 mejor：canta mejor que nadie。'),
 ], 2),
 READ([
  PASS('A', '团体概念照', 'BABYMONSTER group concept photo', [
   'BABYMONSTER es un grupo femenino de YG Entertainment que debutó después de BLACKPINK. Sus siete miembros vienen de Corea, Japón y Tailandia, por eso en sus programas a veces hablan tres idiomas.',
   'Antes de debutar, YG publicó muchos vídeos de las chicas cantando y bailando. Estos vídeos tuvieron millones de visitas y crearon muchos fans antes del debut.',
   'El grupo es famoso por sus voces potentes y por su rap. Sus fans se llaman MONSTIEZ.'], [
   rq('¿De dónde son las miembros?', ['Solo de Corea.', 'De Corea, Japón y Tailandia.', 'De China y Corea.', 'De Estados Unidos.'], 'B', 'vienen de Corea, Japón y Tailandia。', 'vienen de Corea, Japón y Tailandia'),
   rq('¿Qué hizo YG antes del debut?', ['Organizó un concierto.', 'Publicó muchos vídeos de las chicas.', 'Hizo una serie.', 'Vendió camisetas.'], 'B', 'YG publicó muchos vídeos de las chicas。', 'YG publicó muchos vídeos de las chicas'),
   rq('¿Por qué es famoso el grupo?', ['Por sus películas.', 'Por sus voces potentes y su rap.', 'Por su ropa.', 'Por sus libros.'], 'B', 'famoso por sus voces potentes y por su rap。', 'famoso por sus voces potentes y por su rap'),
   rq('¿Cómo se llaman sus fans?', ['BLINK.', 'MONSTIEZ.', 'GLLIT.', 'NSWER.'], 'B', 'Sus fans se llaman MONSTIEZ。', 'Sus fans se llaman MONSTIEZ'),
  ]),
  PASS('B', '音乐课笔记', 'music class students singing', [
   'Ayer tuvimos una clase de música diferente. La profesora nos pidió traer nuestra canción favorita. Yo llevé «Sheesh» de BABYMONSTER y mi compañero Iván llevó una canción de flamenco.',
   'Primero escuchamos las dos canciones. Después la profesora nos preguntó qué tenían en común. Al principio nadie dijo nada, pero luego Iván dijo: «Las dos tienen mucha fuerza». ¡Tenía razón!',
   'Al final de la clase, cantamos un trozo de cada canción. Iván cantó en coreano y yo intenté cantar flamenco. Fue la clase más divertida del curso.',
   '<span style="float:right">—Daniela（虚构人物）</span>'], [
   rq('¿Qué pidió la profesora?', ['Un dibujo.', 'Traer la canción favorita.', 'Un examen.', 'Un instrumento.'], 'B', 'nos pidió traer nuestra canción favorita。', 'nos pidió traer nuestra canción favorita'),
   rq('¿Qué tipo de música llevó Iván?', ['K-pop.', 'Rock.', 'Flamenco.', 'Jazz.'], 'C', 'llevó una canción de flamenco。', 'llevó una canción de flamenco'),
   rq('Según Iván, ¿qué tienen en común las canciones?', ['Son muy lentas.', 'Tienen mucha fuerza.', 'Son en inglés.', 'Son tristes.'], 'B', 'Las dos tienen mucha fuerza。', 'Las dos tienen mucha fuerza'),
   rq('¿Cómo fue la clase para Daniela?', ['La más aburrida.', 'La más difícil.', 'La más divertida del curso.', 'Normal.'], 'C', 'Fue la clase más divertida del curso。', 'Fue la clase más divertida del curso'),
  ]),
 ], 4),
 VOC([
  'El fin de semana pasado {0} al karaoke con mis primas. Elegimos canciones de K-pop y cantamos durante tres horas. Mi prima Laura canta {1} que todas nosotras.',
  'Yo canté «Sheesh», pero la parte del rap me {2} fatal. Todas se {3} mucho. Al final pagamos la cuenta y cada una {4} diez euros. ¡Fue la tarde más {5} del mes!',
 ], ['fuimos', 'mejor', 'salió', 'rieron', 'pagó', 'divertida'], 2),
 ESSAY('请给西班牙朋友 Irene 写一封邮件,讲一讲你上周末和朋友一起做的一件开心的事,内容包括:<br>(1) 时间、地点、和谁;<br>(2) 你们做了什么(至少三件事);<br>(3) 对比一下大家的表现或感受。<br>注意:(1) 词数 80 左右,开头和结尾已给出,不计入总词数;<br>(2) 使用简单过去时和比较级。', 'Hola, Irene:', 'Besos,<br>(tu nombre)', 24),
], [
 PT('简单过去时综合', '1、4、5、7、10、11、13、14、15、25、27、28', '规则 + 不规则：lanzó, sacó, descubrí, oí, vi, fuimos, salió, pagó。'),
 PT('比较级与最高级', '2、6、8、12、16、26、30', 'más … que, tan … como, mejor que nadie, la más divertida del mes。'),
 PT('ser 表示国籍', '3、9', 'Son tailandesas / japonesas。'),
 PT('salir bien / mal', '27', '某事做得好/不好：el rap me salió fatal。'),
], [
 ['lanzar', 'v.', '发布', 'Lanzó su primera canción.'],
 ['debutar después de', '短语', '在……之后出道', 'Debutó después de BLACKPINK.'],
 ['publicar', 'v.', '发布，发表', 'Publicó muchos vídeos.'],
 ['por casualidad', '短语', '偶然地', 'Las descubrí por casualidad.'],
 ['el centro comercial', 'n.m.', '商场', 'Estaba en un centro comercial.'],
 ['sonar', 'v.', '响起', 'Oí sonar la canción.'],
 ['tener en común', '短语', '有共同点', '¿Qué tienen en común?'],
 ['la fuerza', 'n.f.', '力量', 'Tienen mucha fuerza.'],
 ['el trozo', 'n.m.', '片段，一块', 'Cantamos un trozo.'],
 ['intentar', 'v.', '尝试', 'Intenté cantar flamenco.'],
 ['salir fatal', '短语', '搞砸了', 'El rap me salió fatal.'],
 ['reírse', 'v.', '笑', 'Todas se rieron.'],
])

# ---------- A2-16 韩剧：苦尽柑来 ----------
save('a2-16', 'A2', 16, '《苦尽柑来遇见你》特辑', '韩剧', '未完成过去时与现在完成时', ['a2-03', 'a2-05', 'a2-04', 'a2-07'], [
 MC([
  mc('En los años cincuenta, la gente de Jeju ___ del mar.', ['vivía', 'vivió ya', 'ha vivido', 'vive'], 'A', '过去长期的生活方式，未完成过去时。'),
  mc('Ae-sun ___ ser poeta cuando era niña.', ['quería', 'quiso', 'ha querido', 'quiere'], 'A', '小时候的愿望，背景。'),
  mc('Gwan-sik siempre la ___ en silencio.', ['ayudaba', 'ayudó', 'ha ayudado', 'ayuda'], 'A', 'siempre + 过去的习惯。'),
  mc('Este mes ___ (yo) la serie dos veces.', ['he visto', 'vi', 'veía', 'veo'], 'A', 'este mes，现在完成时。'),
  mc('¿Ya ___ (tú) el último episodio?', ['has visto', 'viste ayer', 'veías', 'ves'], 'A', 'ya + 现在完成时。'),
  mc('La serie tiene 16 episodios y es ___ larga que otras.', ['más', 'muy', 'tan', 'mejor'], 'A', 'más … que。'),
  mc('Mi abuela ___ mucho cuando vio el final.', ['lloró', 'lloraba', 'ha llorado', 'llora'], 'A', '一次性反应，简单过去时。'),
  mc('Nunca ___ (yo) una historia tan bonita.', ['he visto', 'vi', 'veía', 'ver'], 'A', 'nunca + 现在完成时表示经历。'),
 ], 2),
 CLOZE([
  '«When Life Gives You Tangerines» (《苦尽柑来遇见你》) es una serie coreana de Netflix de 2025, protagonizada por IU y Park Bo-gum. La historia {0} en la isla de Jeju, en los años cincuenta.',
  'Ae-sun era una chica inteligente que {1} escribir poemas. Su familia {2} pobre y ella tenía que trabajar mucho. Gwan-sik era un chico tranquilo que la {3} desde pequeño.',
  'La serie cuenta su vida durante muchas décadas: su juventud, su matrimonio, sus hijos y su vejez. Por eso tiene muchos actores que {4} a los mismos personajes en diferentes edades.',
  'Yo la vi con mi abuela. Ella me contó que su vida de joven {5} parecida: en su pueblo no {6} agua corriente y caminaba una hora para ir al colegio. Este año mi abuela y yo {7} muchas series juntas, pero esta es nuestra favorita.',
 ], [
  cq(['empieza', 'empezaba', 'empezó', 'ha empezado'], 'A', '介绍剧情用现在时。'),
  cq(['soñaba con', 'soñó', 'sueña', 'ha soñado'], 'A', 'soñar con = 梦想；过去持续的愿望。'),
  cq(['era', 'estaba', 'fue', 'es'], 'A', '家境贫穷是长期状态，ser pobre，背景用 era。'),
  cq(['quería', 'quiso', 'quiere', 'ha querido'], 'A', '从小一直爱着她：持续状态。'),
  cq(['interpretan', 'interpretaban', 'interpretaron', 'interpretan a'], 'A', '介绍现在仍成立的事实，现在时。'),
  cq(['fue', 'estuvo', 'era', 'ha sido'], 'C', '描写过去的情况，未完成过去时 era。'),
  cq(['había', 'hubo', 'hay', 'ha habido'], 'A', 'haber 的未完成过去时 había，描写背景。'),
  cq(['hemos visto', 'vimos', 'veíamos', 'veremos'], 'A', 'este año，现在完成时。'),
 ], 2),
 READ([
  PASS('A', '济州岛橘子园', 'Jeju island tangerines', [
   '«When Life Gives You Tangerines» se estrenó en Netflix en marzo de 2025. Los episodios no salieron todos el mismo día: Netflix los publicó en cuatro partes, una por semana.',
   'La protagonista, Ae-sun, quiere ser poeta, pero la vida no es fácil en la isla de Jeju. Gwan-sik la quiere desde que son niños y siempre está a su lado. La serie muestra más de cincuenta años de su historia.',
   'Muchos espectadores dijeron que lloraron en todos los episodios. La serie fue una de las más vistas del año y ganó varios premios en Corea.'], [
   rq('¿Cómo publicó Netflix los episodios?', ['Todos el mismo día.', 'En cuatro partes, una por semana.', 'Uno cada día.', 'Uno cada mes.'], 'B', 'en cuatro partes, una por semana。', 'en cuatro partes, una por semana'),
   rq('¿Qué quiere ser Ae-sun?', ['Actriz.', 'Poeta.', 'Médica.', 'Pescadora.'], 'B', 'Ae-sun, quiere ser poeta。', 'quiere ser poeta'),
   rq('¿Cuántos años de historia muestra la serie?', ['Diez.', 'Veinte.', 'Más de cincuenta.', 'Cien.'], 'C', 'más de cincuenta años de su historia。', 'más de cincuenta años de su historia'),
   rq('¿Qué dijeron muchos espectadores?', ['Que era aburrida.', 'Que lloraron en todos los episodios.', 'Que era muy corta.', 'Que no la entendían.'], 'B', 'lloraron en todos los episodios。', 'lloraron en todos los episodios'),
  ]),
  PASS('B', '老照片', 'old family photo grandmother', [
   'Mi abuela nació en un pueblo pequeño de Galicia. De niña, se levantaba a las seis para ayudar a sus padres con las vacas. No tenía juguetes, pero jugaba con sus hermanos en el río.',
   'A los dieciséis años se fue a trabajar a la ciudad. Allí conoció a mi abuelo en un baile. Él era tímido y no sabía bailar, pero la invitó a un café al día siguiente.',
   'Este año mi abuela ha cumplido ochenta años. Ha tenido una vida difícil, pero siempre dice: «He sido muy feliz». Cuando vimos juntas «When Life Gives You Tangerines», me dijo: «Esta historia se parece a la mía».',
   '<span style="float:right">—Uxía（虚构人物）</span>'], [
   rq('¿Qué hacía la abuela de niña?', ['Iba al cine.', 'Ayudaba con las vacas.', 'Estudiaba piano.', 'Trabajaba en una tienda.'], 'B', 'se levantaba a las seis para ayudar … con las vacas。', 'para ayudar a sus padres con las vacas'),
   rq('¿Dónde conoció a su marido?', ['En el río.', 'En un baile.', 'En el colegio.', 'En un café.'], 'B', 'conoció a mi abuelo en un baile。', 'conoció a mi abuelo en un baile'),
   rq('¿Cómo era el abuelo?', ['Tímido.', 'Muy hablador.', 'Muy buen bailarín.', 'Rico.'], 'A', 'Él era tímido y no sabía bailar。', 'Él era tímido'),
   rq('¿Qué edad ha cumplido la abuela este año?', ['Sesenta.', 'Setenta.', 'Ochenta.', 'Noventa.'], 'C', 'ha cumplido ochenta años。', 'ha cumplido ochenta años'),
  ]),
 ], 4),
 VOC([
  'Cuando mi madre era joven, no {0} móviles. Para hablar con sus amigas, les {1} cartas o las llamaba desde una cabina.',
  'Los domingos {2} con su familia a casa de los abuelos y comían todos juntos. Hoy le he {3} si echa de menos esa época. Me ha dicho que sí, pero que ahora es más fácil hablar con la gente que {4}. Y también me ha confesado que nunca ha {5} un día sin mirar el móvil.',
 ], ['había', 'escribía', 'iba', 'preguntado', 'quiere', 'pasado'], 2),
 ESSAY('请采访你的一位长辈(爷爷奶奶、外公外婆或父母),然后写一篇短文,内容包括:<br>(1) 他/她年轻时住在哪里、过着怎样的生活;<br>(2) 他/她这一生做过的一件重要的事;<br>(3) 你从中学到了什么。<br>注意:(1) 词数 80 左右,开头和结尾已给出,不计入总词数;<br>(2) 使用未完成过去时和现在完成时。', 'La vida de mi ___', '(tu nombre)', 24),
], [
 PT('未完成过去时：描写过去的生活', '1、2、3、10、11、12、14、15、25、26、27', '过去的生活方式、性格、愿望、习惯：vivía, quería, soñaba con, se levantaba, había。'),
 PT('现在完成时：经历与“今年”', '4、5、8、16、28、30', 'este mes, este año, ya, nunca：he visto, ha cumplido, ha sido。'),
 PT('简单过去时：一生中的重要事件', '7、22', 'nació, se fue, conoció, la invitó。'),
 PT('haber 的用法', '15、25', 'había（过去“有”）— hay 的未完成过去时。'),
], [
 ['la isla', 'n.f.', '岛', 'La historia pasa en una isla.'],
 ['el / la poeta', 'n.', '诗人', 'Quiere ser poeta.'],
 ['soñar con', 'v.', '梦想', 'Soñaba con escribir poemas.'],
 ['la década', 'n.f.', '十年', 'Cuenta muchas décadas.'],
 ['la juventud', 'n.f.', '青春', 'Su juventud fue difícil.'],
 ['la vejez', 'n.f.', '老年', 'Muestra su vejez.'],
 ['parecido, -a', 'adj.', '相似的', 'Su vida era parecida.'],
 ['el agua corriente', 'n.f.', '自来水', 'No había agua corriente.'],
 ['parecerse a', 'v.', '像', 'Se parece a la mía.'],
 ['cumplir … años', '短语', '满……岁', 'Ha cumplido ochenta años.'],
 ['echar de menos', '短语', '想念', 'Echa de menos esa época.'],
 ['confesar', 'v.', '坦白', 'Me ha confesado algo.'],
])
