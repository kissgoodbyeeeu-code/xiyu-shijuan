from a1h import *

# ---------- A1-06 女团成员：Jennie ----------
A1('a1-06', 6, 'Jennie 与《Ruby》特辑', '女团', '一般现在时：不规则与词根变化动词', ['a1-08', 'a1-07', 'a1-09'], [
  mc('Jennie ___ un álbum nuevo.', ['tiene', 'tene', 'tienes', 'tengo'], 'A', 'tener e→ie：tiene。'),
  mc('Yo ___ ir al concierto con mis amigas.', ['quiero', 'quero', 'quiere', 'queremos'], 'A', 'querer e→ie：quiero。'),
  mc('¿Tú ___ cantar en inglés?', ['puedes', 'podes', 'puede', 'puedo'], 'A', 'poder o→ue：puedes。'),
  mc('Nosotros ___ cantar en coreano.', ['podemos', 'puedemos', 'pueden', 'puedo'], 'A', 'nosotros 不变：podemos。'),
  mc('Yo ___ los deberes por la tarde.', ['hago', 'hace', 'haco', 'hacemos'], 'A', 'hacer 第一人称不规则：hago。'),
  mc('Mi hermana ___ a casa a las nueve.', ['vuelve', 'volve', 'vuelvo', 'volvemos'], 'A', 'volver o→ue：vuelve。'),
  mc('El concierto ___ a las ocho.', ['empieza', 'empeza', 'empiezo', 'empiezan'], 'A', 'empezar e→ie：empieza。'),
  mc('¿Adónde ___ (vosotros) este sábado?', ['vais', 'van', 'vamos', 'vas'], 'A', 'ir：voy, vas, va, vamos, vais, van。'),
  mc('Yo ___ de casa a las siete y media.', ['salgo', 'sale', 'salo', 'salimos'], 'A', 'salir 第一人称 salgo。'),
  mc('En el restaurante, yo siempre ___ arroz.', ['pido', 'pedo', 'pide', 'pedimos'], 'A', 'pedir e→i：pido。'),
 ], ([
  'Jennie es una cantante de BLACKPINK. También {0} una carrera en solitario. En marzo de 2025 saca su primer álbum completo, «Ruby».',
  'En el álbum {1} canciones con otros artistas famosos. Muchos fans {2} que es un álbum muy personal.',
  'Yo {3} el álbum todos los días. Mi canción favorita {4} «like JENNIE». Cuando la escucho, {5} bailar. Mi hermano no {6} entender la letra porque está en inglés, pero le gusta el ritmo. Esta noche nosotros {7} a ver un vídeo de Jennie juntos.',
 ], [
  cq(['tiene', 'tene', 'tengo', 'tienen'], 'A', 'tener → tiene。'),
  cq(['hay', 'están', 'es', 'son'], 'A', '“有……歌”：hay。'),
  cq(['dicen', 'dice', 'decimos', 'dicemos'], 'A', 'decir：dicen（e→i）。'),
  cq(['escucho', 'escucha', 'escuchas', 'escuchan'], 'A', 'yo → escucho。'),
  cq(['es', 'está', 'hay', 'son'], 'A', 'ser 单数。'),
  cq(['quiero', 'quero', 'quiere', 'querer'], 'A', 'querer → quiero。'),
  cq(['puede', 'pode', 'puedo', 'pueden'], 'A', 'poder → puede。'),
  cq(['vamos', 'van', 'vais', 'voy'], 'A', 'nosotros → vamos。'),
 ]), [
  PASS('A', '专辑封面风格插画', 'Jennie Ruby album', [
   'Jennie es miembro de BLACKPINK. Nace en Corea, pero estudia unos años en Nueva Zelanda. Habla coreano, inglés y un poco de japonés.',
   'En 2025 saca «Ruby», su primer álbum completo en solitario. El álbum tiene canciones con artistas como Dua Lipa y Doechii.',
   'Jennie tiene también su propia empresa. Muchas personas la llaman «la reina del K-pop».'], [
   rq('¿Dónde estudia Jennie unos años?', ['En Japón.', 'En Nueva Zelanda.', 'En Australia.', 'En Estados Unidos.'], 'B', 'estudia unos años en Nueva Zelanda。', 'estudia unos años en Nueva Zelanda'),
   rq('¿Qué es «Ruby»?', ['Una película.', 'Su primer álbum completo en solitario.', 'Una canción de BLACKPINK.', 'Su perro.'], 'B', 'su primer álbum completo en solitario。', 'su primer álbum completo en solitario'),
   rq('¿Con quién canta en el álbum?', ['Con Bruno Mars.', 'Con Dua Lipa y Doechii.', 'Con Rosé.', 'Con BTS.'], 'B', 'con artistas como Dua Lipa y Doechii。', 'con artistas como Dua Lipa y Doechii'),
   rq('¿Cómo la llaman muchas personas?', ['«La reina del K-pop».', '«La princesa de Corea».', '«La chica del año».', '«La mejor bailarina».'], 'A', '«la reina del K-pop»。', '«la reina del K-pop»'),
  ]),
  PASS('B', '周末计划聊天', 'chat messages friends weekend', [
   'Marina: ¡Hola, Sara! ¿Qué haces el sábado? Yo quiero ir a la tienda de K-pop del centro. Hoy llega el nuevo álbum de Jennie.',
   'Sara: ¡Qué bien! Pero el sábado por la mañana no puedo: tengo clase de piano. ¿Puedes ir por la tarde?',
   'Marina: Sí, claro. La tienda cierra a las ocho. ¿Quedamos a las cinco en la plaza? Después podemos tomar un helado.',
   'Sara: ¡Perfecto! Hasta el sábado.'], [
   rq('¿Qué quiere hacer Marina el sábado?', ['Ir al cine.', 'Ir a una tienda de K-pop.', 'Ir a clase de piano.', 'Ir a un concierto.'], 'B', 'quiero ir a la tienda de K-pop。', 'quiero ir a la tienda de K-pop'),
   rq('¿Por qué Sara no puede ir por la mañana?', ['Tiene clase de piano.', 'Está enferma.', 'Trabaja.', 'Visita a su abuela.'], 'A', 'tengo clase de piano。', 'tengo clase de piano'),
   rq('¿A qué hora cierra la tienda?', ['A las cinco.', 'A las seis.', 'A las ocho.', 'A las diez.'], 'C', 'La tienda cierra a las ocho。', 'La tienda cierra a las ocho'),
   rq('¿Dónde quedan?', ['En la tienda.', 'En la plaza.', 'En casa de Sara.', 'En la heladería.'], 'B', '¿Quedamos a las cinco en la plaza?', 'en la plaza'),
  ]),
 ], ([
  'Los fines de semana yo me {0} tarde, a las diez. Después {1} el desayuno con mi madre.',
  'Por la tarde {2} a casa de mi amiga. Ella {3} un perro muy simpático. Nosotras {4} música y bailamos. A las ocho yo {5} a casa para cenar.',
 ], ['despierto', 'hago', 'voy', 'tiene', 'escuchamos', 'vuelvo']),
 E('请给西班牙朋友写一条消息,约他/她周末一起做一件事,内容包括:<br>(1) 你想做什么、在哪里;<br>(2) 几点见面;<br>(3) 之后可以一起做什么。<br>请至少使用三个不规则动词(querer, poder, ir, tener…)。', '¡Hola!', '¡Hasta el sábado!'),
 [PT('不规则现在时', '1–10、11、13、16–18、25–30', 'tener→tiene, querer→quiero, poder→puedes, hacer→hago, salir→salgo, ir→voy/vamos。', ['词根变化 nosotros / vosotros 不变：podemos, queréis']),
  PT('hay', '12', '“有”：En el álbum hay canciones…'),
  PT('约定时间地点', '22–24', '¿Quedamos a las cinco en la plaza?')],
 [['la carrera', 'n.f.', '事业；职业生涯', 'Tiene una carrera en solitario.'], ['completo, -a', 'adj.', '完整的', 'Es su primer álbum completo.'], ['personal', 'adj.', '个人的', 'Es un álbum muy personal.'], ['la empresa', 'n.f.', '公司', 'Tiene su propia empresa.'], ['la reina', 'n.f.', '女王', 'La llaman la reina del K-pop.'], ['llegar', 'v.', '到达', 'Hoy llega el álbum.'], ['cerrar', 'v.', '关门', 'La tienda cierra a las ocho.'], ['quedar', 'v.', '约见', '¿Quedamos a las cinco?'], ['la plaza', 'n.f.', '广场', 'Quedamos en la plaza.'], ['el helado', 'n.m.', '冰淇淋', 'Podemos tomar un helado.'], ['volver', 'v.', '回来', 'Vuelvo a casa a las ocho.'], ['pedir', 'v.', '点（餐）；要求', 'Siempre pido arroz.']])

# ---------- A1-07 韩剧：Can This Love Be Translated? ----------
A1('a1-07', 7, '《这份爱可以翻译吗？》特辑', '韩剧', '疑问词', ['a1-10', 'a1-04', 'a1-07'], [
  mc('—¿___ se llama la serie? —«Can This Love Be Translated?».', ['Cómo', 'Qué', 'Dónde', 'Cuándo'], 'A', '问名字：¿Cómo se llama…?'),
  mc('—¿___ es el protagonista? —Kim Seon-ho.', ['Quién', 'Qué', 'Cuál', 'Cuánto'], 'A', '问人：quién。'),
  mc('—¿___ idiomas habla Ho-jin? —Muchos.', ['Cuántos', 'Cuántas', 'Cuánto', 'Qué tal'], 'A', 'idiomas 阳性复数 → cuántos。'),
  mc('—¿___ es la serie? —De 2026.', ['De cuándo', 'Dónde', 'Cómo', 'Por qué'], 'A', '问年份：¿De cuándo es?'),
  mc('—¿___ ves la serie? —En Netflix.', ['Dónde', 'Cuándo', 'Quién', 'Cuál'], 'A', '问地点：dónde。'),
  mc('—¿___ te gusta la serie? —Porque es divertida.', ['Por qué', 'Porque', 'Qué', 'Cómo'], 'A', '问原因：por qué（分开写、带重音）。'),
  mc('—¿___ es tu personaje favorito? —Mu-hee.', ['Cuál', 'Qué', 'Quiénes', 'Cuánto'], 'A', '在几个中选：cuál。'),
  mc('—¿___ ves la serie? —Con mi madre.', ['Con quién', 'Quién', 'A quién', 'De quién'], 'A', '介词放在疑问词前：con quién。'),
  mc('—¿___ episodios ves al día? —Dos.', ['Cuántos', 'Cuántas', 'Cuál', 'Qué tal'], 'A', 'episodios 阳性复数 → cuántos。'),
  mc('—¿___ estás? —Muy bien, gracias.', ['Cómo', 'Qué', 'Dónde', 'Quién'], 'A', '问候：¿Cómo estás?'),
 ], ([
  'Entrevista a Laura, una fan española de los dramas coreanos.',
  '—Hola, Laura. ¿{0} serie estás viendo ahora? —«Can This Love Be Translated?». Es una serie coreana de 2026.',
  '—¿{1} son los protagonistas? —Kim Seon-ho y Go Youn-jung. —¿{2} es la historia? —Es romántica y divertida. Él es intérprete y habla muchos idiomas. Ella es una actriz muy famosa.',
  '—¿{3} la ves? —En Netflix, por la noche. —¿{4} la ves? —Con mi hermana. —¿{5} te gusta tanto? —Porque viajan a muchos países y aprendo palabras de otros idiomas. —¿{6} episodios ves al día? —Uno o dos. —¿Y {7} es tu escena favorita? —¡Una en Japón, pero no puedo contar más!',
 ], [
  cq(['Qué', 'Cuál', 'Quién', 'Cómo'], 'A', 'qué + 名词：¿Qué serie?'),
  cq(['Quiénes', 'Quién', 'Qué', 'Cuáles'], 'A', '问多个人：quiénes。'),
  cq(['Cómo', 'Qué', 'Cuál', 'Dónde'], 'A', '问“怎么样”：cómo。'),
  cq(['Dónde', 'Cuándo', 'Quién', 'Cuánto'], 'A', '回答 En Netflix → dónde。'),
  cq(['Con quién', 'Quién', 'Con qué', 'Cuál'], 'A', '回答 Con mi hermana → con quién。'),
  cq(['Por qué', 'Porque', 'Qué', 'Cómo'], 'A', '问原因 por qué。'),
  cq(['Cuántos', 'Cuántas', 'Cuánto', 'Qué tal'], 'A', 'episodios → cuántos。'),
  cq(['cuál', 'qué', 'quién', 'cómo'], 'A', 'ser 前在几个中选：cuál es。'),
 ]), [
  PASS('A', '剧照：机场', 'Kim Seon-ho Go Youn-jung drama', [
   '«Can This Love Be Translated?» es una serie coreana de Netflix de 2026. Los protagonistas son Kim Seon-ho y Go Youn-jung.',
   'Kim Seon-ho interpreta a Ho-jin, un intérprete que habla varios idiomas. Go Youn-jung es Mu-hee, una actriz muy famosa. Él trabaja como su intérprete y viajan juntos a otros países.',
   'La serie es una de las series coreanas más vistas en Netflix en 2026.'], [
   rq('¿Quién es Ho-jin?', ['Un actor.', 'Un intérprete.', 'Un cantante.', 'Un médico.'], 'B', 'Ho-jin, un intérprete。', 'un intérprete que habla varios idiomas'),
   rq('¿Quién es Mu-hee?', ['Una actriz famosa.', 'Una profesora.', 'Una periodista.', 'Una estudiante.'], 'A', 'Mu-hee, una actriz muy famosa。', 'una actriz muy famosa'),
   rq('¿Qué hacen juntos?', ['Estudian.', 'Viajan a otros países.', 'Cocinan.', 'Bailan.'], 'B', 'viajan juntos a otros países。', 'viajan juntos a otros países'),
   rq('¿Qué dice el texto sobre su éxito?', ['Nadie la ve.', 'Es una de las más vistas en Netflix en 2026.', 'Es solo para niños.', 'No está en Netflix.'], 'B', 'una de las series coreanas más vistas。', 'una de las series coreanas más vistas'),
  ]),
  PASS('B', '语言交换广告', 'language exchange poster', [
   '¿Hablas chino o coreano? ¿Quieres aprender español?',
   'Somos Pablo y Marta, dos estudiantes de Madrid. Queremos aprender chino y coreano. Buscamos personas para hacer intercambio de idiomas: media hora en español y media hora en tu idioma.',
   '¿Dónde? En la biblioteca del barrio. ¿Cuándo? Los miércoles a las seis. ¿Cuánto cuesta? ¡Es gratis! Escríbenos a intercambio.madrid@correo.es.'], [
   rq('¿Qué quieren aprender Pablo y Marta?', ['Inglés.', 'Chino y coreano.', 'Japonés.', 'Francés.'], 'B', 'Queremos aprender chino y coreano。', 'Queremos aprender chino y coreano'),
   rq('¿Dónde es el intercambio?', ['En un bar.', 'En la biblioteca del barrio.', 'En la universidad.', 'En casa.'], 'B', 'En la biblioteca del barrio。', 'En la biblioteca del barrio'),
   rq('¿Cuándo es?', ['Los lunes.', 'Los miércoles a las seis.', 'Los viernes.', 'Los sábados.'], 'B', 'Los miércoles a las seis。', 'Los miércoles a las seis'),
   rq('¿Cuánto cuesta?', ['Cinco euros.', 'Diez euros.', 'Es gratis.', 'No se dice.'], 'C', '¡Es gratis!', '¡Es gratis!'),
  ]),
 ], ([
  'Hola, me llamo Kai. Soy de Corea y vivo en Valencia. {0} tres idiomas: coreano, inglés y un poco de español.',
  'Quiero {1} más español, por eso hago intercambio con una chica española. Ella me pregunta: «¿{2} tiempo llevas en España?». Yo contesto: «Seis meses». Luego me pregunta: «¿{3} te gusta más de España?». Y yo digo: «¡La {4}! Sobre todo la paella». Al final, ella me enseña una {5} nueva cada día.',
 ], ['Hablo', 'aprender', 'Cuánto', 'Qué', 'comida', 'palabra']),
 E('你要采访一位西班牙同学。请用西班牙语写一段采访对话(至少 6 个问题和回答),内容可以包括:姓名、年龄、来自哪里、住在哪里、喜欢什么、最喜欢的歌手或剧。请使用不同的疑问词。', 'Entrevista', '—¡Muchas gracias!'),
 [PT('疑问词', '1–10、11–18', 'qué, quién/quiénes, cómo, dónde, cuándo, cuánto/a/os/as, cuál, por qué：都带重音；介词前置（con quién）。', ['¿Cuál es…? / ¿Qué + 名词…?']),
  PT('por qué / porque', '6、16', '问“为什么”分开带重音；答“因为”连写不带重音。'),
  PT('ser 表示身份', '21、22', 'Es un intérprete, es una actriz。')],
 [['el / la intérprete', 'n.', '口译员', 'Es intérprete.'], ['el idioma', 'n.m.', '语言', 'Habla muchos idiomas.'], ['traducir', 'v.', '翻译', 'Traduce del coreano al inglés.'], ['el / la actor, actriz', 'n.', '演员', 'Es una actriz famosa.'], ['viajar', 'v.', '旅行', 'Viajan a otros países.'], ['el país', 'n.m.', '国家', 'Visitan muchos países.'], ['la entrevista', 'n.f.', '采访', 'Es una entrevista.'], ['el intercambio', 'n.m.', '交换', 'Hacemos intercambio de idiomas.'], ['la biblioteca', 'n.f.', '图书馆', 'En la biblioteca del barrio.'], ['gratis', 'adj.', '免费的', '¡Es gratis!'], ['buscar', 'v.', '寻找', 'Buscamos personas.'], ['contestar', 'v.', '回答', 'Yo contesto: seis meses.']])

# ---------- A1-08 女团成员：Lisa ----------
A1('a1-08', 8, 'Lisa 与泰国特辑', '女团', 'estar 与 hay', ['a1-05', 'a1-06', 'a1-03'], [
  mc('Tailandia ___ en Asia.', ['está', 'es', 'hay', 'son'], 'A', '位置用 estar。'),
  mc('En Bangkok ___ muchos templos.', ['hay', 'están', 'son', 'es'], 'A', '“有很多寺庙”：hay。'),
  mc('El hotel de la serie ___ en una isla.', ['está', 'es', 'hay', 'están'], 'A', '位置：está en una isla。'),
  mc('¿Dónde ___ los baños, por favor?', ['están', 'hay', 'son', 'está'], 'A', '问已知东西的位置：están（复数）。'),
  mc('¿___ un supermercado cerca?', ['Hay', 'Está', 'Es', 'Están'], 'A', '问“有没有”：¿Hay…?'),
  mc('Lisa ___ de Tailandia.', ['es', 'está', 'hay', 'son'], 'A', '来源用 ser。'),
  mc('Hoy ___ (yo) muy cansada.', ['estoy', 'soy', 'hay', 'está'], 'A', '心情/状态：estoy。'),
  mc('La playa ___ muy bonita.', ['es', 'hay', 'son', 'están'], 'A', '描述特点：es bonita。'),
  mc('En mi ciudad no ___ playa.', ['hay', 'está', 'es', 'son'], 'A', 'hay 的否定：no hay。'),
  mc('Mis amigos ___ en la piscina.', ['están', 'son', 'hay', 'es'], 'A', '位置：están。'),
 ], ([
  'Lisa es una cantante de BLACKPINK. {0} de Tailandia. Su ciudad natal, Buriram, {1} en el noreste del país.',
  'En 2025 Lisa también {2} actriz: aparece en la tercera temporada de la serie estadounidense «The White Lotus». La serie pasa en un hotel de lujo que {3} en Tailandia.',
  'En el hotel {4} playas, piscinas y un spa. Los personajes {5} de vacaciones, pero tienen muchos problemas. Lisa interpreta a una chica que trabaja en el hotel.',
  'Mi familia y yo {6} de viaje en Tailandia ahora mismo. Nuestro hotel está cerca del mar. En el desayuno {7} frutas tropicales riquísimas. ¡Es un viaje fantástico!',
 ], [
  cq(['Es', 'Está', 'Hay', 'Son'], 'A', '来源：ser de。'),
  cq(['está', 'es', 'hay', 'son'], 'A', '城市的位置：estar。'),
  cq(['es', 'está', 'hay', 'son'], 'A', '身份/职业：es actriz。'),
  cq(['está', 'es', 'hay', 'están'], 'A', '酒店的位置：está。'),
  cq(['hay', 'están', 'es', 'son'], 'A', '“有”：hay playas…'),
  cq(['están', 'son', 'hay', 'es'], 'A', 'estar de vacaciones = 在度假。'),
  cq(['estamos', 'somos', 'hay', 'están'], 'A', 'estar de viaje = 在旅行；nosotros → estamos。'),
  cq(['hay', 'están', 'son', 'es'], 'A', '早餐里“有”水果：hay。'),
 ]), [
  PASS('A', '泰国海滩', 'Thailand beach resort', [
   'Lisa, de BLACKPINK, es tailandesa. Es una de las artistas más famosas de Asia. Habla tailandés, coreano, inglés y un poco de japonés.',
   'En 2025 participa en la serie «The White Lotus», de HBO. Es la tercera temporada y pasa en Tailandia. Para Lisa, es su primer papel como actriz.',
   'Tailandia es un país muy turístico. Hay playas preciosas, templos antiguos y comida muy rica.'], [
   rq('¿De dónde es Lisa?', ['De Corea.', 'De Tailandia.', 'De Japón.', 'De China.'], 'B', 'Lisa … es tailandesa。', 'es tailandesa'),
   rq('¿Cuántos idiomas habla, más o menos?', ['Uno.', 'Dos.', 'Cuatro.', 'Seis.'], 'C', '泰语、韩语、英语和一点日语，共四种。', 'Habla tailandés, coreano, inglés y un poco de japonés'),
   rq('¿Dónde pasa la tercera temporada de «The White Lotus»?', ['En Corea.', 'En Tailandia.', 'En Japón.', 'En España.'], 'B', 'pasa en Tailandia。', 'pasa en Tailandia'),
   rq('¿Qué hay en Tailandia, según el texto?', ['Nieve y montañas.', 'Playas, templos y comida rica.', 'Muchos castillos.', 'Desiertos.'], 'B', 'Hay playas preciosas, templos antiguos y comida muy rica。', 'Hay playas preciosas, templos antiguos y comida muy rica'),
  ]),
  PASS('B', '酒店介绍', 'hotel room description', [
   'Hotel Mar Azul. Nuestro hotel está en la playa, a diez minutos del centro.',
   'Hay cuarenta habitaciones. Todas tienen baño, aire acondicionado y wifi. En el primer piso están el restaurante y la cafetería. La piscina está en el jardín.',
   'El desayuno es de siete a diez y media. Los domingos hay música en directo en la terraza.'], [
   rq('¿Dónde está el hotel?', ['En el centro.', 'En la playa.', 'En la montaña.', 'En el aeropuerto.'], 'B', 'está en la playa。', 'Nuestro hotel está en la playa'),
   rq('¿Cuántas habitaciones hay?', ['Diez.', 'Veinte.', 'Cuarenta.', 'Cien.'], 'C', 'Hay cuarenta habitaciones。', 'Hay cuarenta habitaciones'),
   rq('¿Dónde está la piscina?', ['En el primer piso.', 'En el jardín.', 'En la terraza.', 'En el centro.'], 'B', 'La piscina está en el jardín。', 'La piscina está en el jardín'),
   rq('¿Qué hay los domingos?', ['Un mercado.', 'Música en directo.', 'Una fiesta en la piscina.', 'Clases de cocina.'], 'B', 'Los domingos hay música en directo。', 'hay música en directo'),
  ]),
 ], ([
  'Mi barrio es pequeño pero muy bonito. {0} un parque, dos supermercados y una biblioteca.',
  'Mi casa {1} al lado del parque. El instituto está {2} de mi casa, a cinco minutos a pie. Cerca del instituto {3} una tienda de K-pop. Mis amigos y yo siempre {4} allí después de clase. ¡Es mi {5} favorito!',
 ], ['Hay', 'está', 'cerca', 'hay', 'estamos', 'lugar']),
 E('请写一篇短文,介绍你住的街区或城市,内容包括:<br>(1) 它在哪里;<br>(2) 那里有什么(至少四样);<br>(3) 你最喜欢的地方在哪里、为什么。<br>请正确使用 estar 和 hay。', 'Mi barrio', '(tu nombre)'),
 [PT('estar 表示位置', '1、3、4、10、12、14、16、25、26、28', '已知的东西在哪里：El hotel está en la playa。'),
  PT('hay', '2、5、9、15、18、27', '引出新东西：Hay muchos templos；否定 no hay；单复数都是 hay。'),
  PT('estar 固定搭配', '16、17', 'estar de vacaciones（度假）、estar de viaje（在旅行）。'),
  PT('ser 表示来源、职业', '6、11、13', 'Es de Tailandia；Es actriz。')],
 [['la ciudad natal', 'n.f.', '家乡', 'Su ciudad natal es Buriram.'], ['el noreste', 'n.m.', '东北部', 'Está en el noreste del país.'], ['el lujo', 'n.m.', '奢华', 'Es un hotel de lujo.'], ['la temporada', 'n.f.', '季', 'Es la tercera temporada.'], ['el papel', 'n.m.', '角色', 'Es su primer papel.'], ['turístico, -a', 'adj.', '旅游的', 'Es un país turístico.'], ['el templo', 'n.m.', '寺庙', 'Hay templos antiguos.'], ['la piscina', 'n.f.', '游泳池', 'La piscina está en el jardín.'], ['el aire acondicionado', 'n.m.', '空调', 'Hay aire acondicionado.'], ['la terraza', 'n.f.', '露台', 'Hay música en la terraza.'], ['el barrio', 'n.m.', '街区', 'Mi barrio es pequeño.'], ['a pie', '短语', '步行', 'Está a cinco minutos a pie.']])
