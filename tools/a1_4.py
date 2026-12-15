from a1h import *

# ---------- A1-09 男团：CORTIS ----------
A1('a1-09', 9, 'CORTIS 的计划', '男团', '近将来时与情态表达', ['a1-11', 'a1-08', 'a1-07'], [
  mc('Mañana yo ___ a ver un concierto de CORTIS.', ['voy', 'va', 'vamos', 'vas'], 'A', 'yo → voy a + 原形。'),
  mc('¿Qué ___ a hacer tú este fin de semana?', ['vas', 'va', 'voy', 'van'], 'A', 'tú → vas。'),
  mc('Los chicos van ___ grabar un vídeo.', ['a', 'de', 'en', '—'], 'A', 'ir a + 原形，不能漏 a。'),
  mc('Para el examen ___ que estudiar mucho.', ['tengo', 'voy', 'quiero', 'puedo'], 'A', 'tener que = 必须。'),
  mc('Nosotros ___ ir a Seúl en verano.', ['queremos', 'quieremos', 'quieren', 'quiero'], 'A', 'querer，nosotros 不变：queremos。'),
  mc('¿___ (yo) pasar? —Sí, claro.', ['Puedo', 'Pueden', 'Podo', 'Puede'], 'A', 'poder：puedo。'),
  mc('Para entrar al concierto ___ que llevar la entrada.', ['hay', 'es', 'está', 'tiene'], 'A', 'hay que + 原形 = 大家都要。'),
  mc('Esta tarde mis amigos y yo ___ a bailar.', ['vamos', 'van', 'voy', 'vais'], 'A', 'nosotros → vamos a。'),
  mc('—¿Vas a venir? —No, no ___ venir, estoy enfermo.', ['puedo', 'quiero ir', 'tengo', 'voy'], 'A', '因为生病“不能来”：no puedo venir。'),
  mc('Martin ___ que practicar todos los días.', ['tiene', 'tienen', 'tengo', 'hay'], 'A', 'él → tiene que。'),
 ], ([
  'CORTIS es un grupo de cinco chicos de BigHit Music. Ellos no solo cantan: también escriben canciones y {0} sus propias coreografías.',
  'Este sábado el grupo {1} a tener un evento con fans en Seúl. Mi prima vive allí y va a ir. Antes del evento, ella {2} que hacer cola durante muchas horas.',
  'Yo no {3} ir porque estoy en España, pero voy a {4} el evento en directo por internet. Mi amiga Clara {5} a venir a mi casa. Vamos a {6} palomitas y vamos a cantar todas las canciones. ¡Va a {7} una noche genial!',
 ], [
  cq(['crean', 'crea', 'creo', 'creamos'], 'A', 'ellos → crean。'),
  cq(['va', 'van', 'vamos', 'voy'], 'A', 'el grupo（单数）→ va a。'),
  cq(['tiene', 'hay', 'va', 'puede'], 'A', 'tener que = 必须。'),
  cq(['puedo', 'podo', 'puede', 'puedes'], 'A', 'no puedo ir。'),
  cq(['ver', 'veo', 'visto', 'viendo'], 'A', 'voy a + 原形。'),
  cq(['va', 'viene', 'tiene', 'puede'], 'A', 'va a venir。'),
  cq(['comer', 'comemos', 'come', 'comido'], 'A', 'vamos a + 原形。'),
  cq(['ser', 'es', 'estar', 'hay'], 'A', 'va a ser una noche…'),
 ]), [
  PASS('A', '创作工作室', 'music studio young creators', [
   'CORTIS debuta en 2025 con BigHit Music, la agencia de BTS. Tiene cinco miembros: Martin, James, Juhoon, Seonghyeon y Keonho.',
   'El nombre CORTIS viene de «Color Outside the Lines». Los chicos dicen que quieren pensar con libertad. Por eso escriben su música, crean sus bailes y ayudan con sus vídeos.',
   'Su primer álbum tiene mucho éxito en Corea, en Japón y en Estados Unidos.'], [
   rq('¿Cuántos miembros tiene CORTIS?', ['Cuatro.', 'Cinco.', 'Seis.', 'Siete.'], 'B', 'Tiene cinco miembros。', 'Tiene cinco miembros'),
   rq('¿De qué agencia es el grupo?', ['De YG.', 'De BigHit Music.', 'De JYP.', 'De SM.'], 'B', 'con BigHit Music。', 'con BigHit Music'),
   rq('¿Qué quieren los chicos?', ['Pensar con libertad.', 'Ser actores.', 'Vivir en Japón.', 'Dejar la música.'], 'A', 'quieren pensar con libertad。', 'quieren pensar con libertad'),
   rq('¿Dónde tiene éxito su primer álbum?', ['Solo en Corea.', 'En Corea, Japón y Estados Unidos.', 'En España.', 'En China.'], 'B', 'en Corea, en Japón y en Estados Unidos。', 'en Corea, en Japón y en Estados Unidos'),
  ]),
  PASS('B', '假期计划', 'summer holiday plan calendar', [
   'Mis planes para el verano: en julio voy a ir a la playa con mi familia. Vamos a estar diez días en Málaga.',
   'En agosto voy a hacer un curso de baile K-pop en Madrid. Tengo que ahorrar dinero para el curso, porque cuesta 150 euros. Por eso voy a trabajar dos semanas en la tienda de mi tío.',
   'También quiero leer tres libros y aprender a cocinar. ¡Va a ser un verano perfecto!',
   '<span style="float:right">（虚构人物）</span>'], [
   rq('¿Adónde va a ir en julio?', ['A Madrid.', 'A la playa, en Málaga.', 'A Corea.', 'A la montaña.'], 'B', 'voy a ir a la playa … Málaga。', 'en Málaga'),
   rq('¿Qué va a hacer en agosto?', ['Un curso de baile.', 'Un curso de inglés.', 'Un viaje.', 'Nada.'], 'A', 'voy a hacer un curso de baile K-pop。', 'voy a hacer un curso de baile K-pop'),
   rq('¿Cuánto cuesta el curso?', ['50 euros.', '100 euros.', '150 euros.', '200 euros.'], 'C', 'cuesta 150 euros。', 'cuesta 150 euros'),
   rq('¿Para qué va a trabajar en la tienda de su tío?', ['Para ahorrar dinero para el curso.', 'Para aprender a cocinar.', 'Porque le gusta.', 'Para comprar libros.'], 'A', 'Tengo que ahorrar dinero para el curso … Por eso voy a trabajar。', 'Tengo que ahorrar dinero para el curso'),
  ]),
 ], ([
  'Este fin de semana {0} a hacer muchas cosas. El sábado por la mañana tengo {1} estudiar matemáticas, porque el lunes hay examen.',
  'Por la tarde voy a ir al cine con mis amigos. {2} ver una película coreana. El domingo mi familia y yo {3} a comer en casa de mis abuelos. Después {4} que hacer los deberes. ¡No {5} descansar mucho!',
 ], ['voy', 'que', 'Queremos', 'vamos', 'tengo', 'puedo']),
 E('请写一篇短文,介绍你这个周末或假期的计划,内容包括:<br>(1) 你打算去哪里、做什么;<br>(2) 你必须做的事;<br>(3) 你想做的事。<br>请使用 ir a + 原形、tener que 和 querer / poder。', 'Mis planes', '(tu nombre)'),
 [PT('ir a + 原形', '1、2、3、8、12、15、16、17、18、25、28', '表示打算、将要：voy a ver, va a ser；不能漏掉 a。'),
  PT('tener que / hay que', '4、7、10、13、26、29', 'tener que = 某人必须；hay que = 大家都应该。'),
  PT('querer / poder + 原形', '5、6、9、14、27、30', 'querer 想，poder 能：quiero ir, no puedo venir。')],
 [['crear', 'v.', '创造', 'Crean sus coreografías.'], ['propio, -a', 'adj.', '自己的', 'Sus propias canciones.'], ['el evento', 'n.m.', '活动', 'Va a tener un evento.'], ['en directo', '短语', '直播，现场', 'Lo veo en directo.'], ['la libertad', 'n.f.', '自由', 'Piensan con libertad.'], ['el plan', 'n.m.', '计划', 'Mis planes para el verano.'], ['el curso', 'n.m.', '课程', 'Voy a hacer un curso.'], ['ahorrar', 'v.', '存钱', 'Tengo que ahorrar.'], ['costar', 'v.', '花费', 'Cuesta 150 euros.'], ['descansar', 'v.', '休息', 'No puedo descansar.'], ['el tío', 'n.m.', '叔叔，舅舅', 'Trabajo en la tienda de mi tío.'], ['perfecto, -a', 'adj.', '完美的', '¡Va a ser perfecto!']])

# ---------- A1-10 国剧：国色芳华 ----------
A1('a1-10', 10, '《国色芳华》特辑', '国剧', '形容词的性数一致', ['a1-03', 'a1-02', 'a1-04'], [
  mc('La protagonista es una mujer muy ___.', ['inteligente', 'inteligentes', 'inteligenta', 'inteligento'], 'A', '-e 结尾形容词单数阴阳同形。'),
  mc('Las flores son ___.', ['preciosas', 'precioso', 'preciosa', 'preciosos'], 'A', 'las flores 阴性复数。'),
  mc('Li Xian es un actor muy ___.', ['famoso', 'famosa', 'famosos', 'famosas'], 'A', 'actor 阳性单数。'),
  mc('Los trajes de la serie son muy ___.', ['bonitos', 'bonitas', 'bonito', 'bonita'], 'A', 'los trajes 阳性复数。'),
  mc('Es una serie ___.', ['china', 'chino', 'chinos', 'chinas'], 'A', 'serie 阴性单数 → china。'),
  mc('Mi amiga y yo somos muy ___.', ['trabajadoras', 'trabajador', 'trabajadora', 'trabajadores'], 'A', '两个女生 → trabajadoras。'),
  mc('Es un ___ día para ver una serie.', ['buen', 'bueno', 'buena', 'buenos'], 'A', 'bueno 在阳性单数名词前变 buen。'),
  mc('Las casas antiguas son muy ___.', ['grandes', 'grande', 'grandas', 'grandos'], 'A', '-e 结尾复数加 -s。'),
  mc('El vestido rojo es ___.', ['elegante', 'elegantes', 'eleganta', 'eleganto'], 'A', '单数 elegante。'),
  mc('Yang Zi es una actriz ___.', ['joven', 'jovena', 'jóvenes', 'joveno'], 'A', '辅音结尾形容词单数阴阳同形。'),
 ], ([
  '«Flourished Peony» (《国色芳华》) es una serie {0} de 2025. Los protagonistas son Yang Zi y Li Xian. La historia pasa en la antigua China, en la época Tang.',
  'La protagonista, He Weifang, es una mujer {1} y valiente. Sabe cultivar peonías, unas flores muy {2}. Ella quiere ser libre y tener su propio negocio de flores.',
  'En la serie hay muchos trajes {3} y casas {4}. Los colores son muy {5}: rojo, rosa, verde y dorado.',
  'Mi madre y yo vemos la serie juntas. Ella dice que Li Xian es muy {6}. Yo creo que Yang Zi es una actriz {7}. ¡Nos encanta la serie!',
 ], [
  cq(['china', 'chino', 'chinas', 'chinos'], 'A', 'serie 阴性单数。'),
  cq(['inteligente', 'inteligentes', 'inteligenta', 'inteligento'], 'A', '单数，阴阳同形。'),
  cq(['bonitas', 'bonitos', 'bonita', 'bonito'], 'A', 'flores 阴性复数。'),
  cq(['elegantes', 'elegante', 'eleganta', 'elegantas'], 'A', 'trajes 复数。'),
  cq(['antiguas', 'antiguos', 'antigua', 'antiguo'], 'A', 'casas 阴性复数。'),
  cq(['alegres', 'alegre', 'alegras', 'alegros'], 'A', 'colores 复数。'),
  cq(['guapo', 'guapa', 'guapos', 'guapas'], 'A', '形容 Li Xian（男）→ guapo。'),
  cq(['fantástica', 'fantástico', 'fantásticas', 'fantásticos'], 'A', 'actriz 阴性单数。'),
 ]), [
  PASS('A', '牡丹花', 'peony flowers', [
   '«Flourished Peony» (《国色芳华》) es una serie histórica china que se estrena en enero de 2025. Los protagonistas son Yang Zi y Li Xian.',
   'La historia pasa en la época Tang. La protagonista sabe mucho de peonías y quiere tener su propio negocio. Es una mujer fuerte e independiente.',
   'La serie es muy popular y tiene muchos espectadores en internet. A muchas personas les gustan los trajes y los colores de la serie.'], [
   rq('¿Cuándo se estrena la serie?', ['En enero de 2025.', 'En marzo de 2026.', 'En octubre de 2025.', 'En diciembre de 2024.'], 'A', 'se estrena en enero de 2025。', 'se estrena en enero de 2025'),
   rq('¿En qué época pasa la historia?', ['En la época Tang.', 'En la época moderna.', 'En el futuro.', 'En la época Ming.'], 'A', 'pasa en la época Tang。', 'La historia pasa en la época Tang'),
   rq('¿De qué sabe mucho la protagonista?', ['De música.', 'De peonías.', 'De medicina.', 'De cocina.'], 'B', 'sabe mucho de peonías。', 'sabe mucho de peonías'),
   rq('¿Cómo es la protagonista?', ['Débil y tímida.', 'Fuerte e independiente.', 'Perezosa.', 'Mala.'], 'B', 'Es una mujer fuerte e independiente。', 'Es una mujer fuerte e independiente'),
  ]),
  PASS('B', '花店', 'flower shop', [
   'Me llamo Rosa y tengo una floristería en Valencia. Mi tienda es pequeña pero muy bonita. Tengo flores rojas, blancas, amarillas y rosas.',
   'Mis flores favoritas son las peonías. Son grandes, suaves y huelen muy bien. Pero son un poco caras: una peonía cuesta cuatro euros.',
   'Muchos clientes jóvenes vienen a mi tienda después de ver una serie china. ¡Todos quieren peonías!',
   '<span style="float:right">（虚构人物）</span>'], [
   rq('¿Cómo es la tienda de Rosa?', ['Grande y moderna.', 'Pequeña pero muy bonita.', 'Fea.', 'Muy oscura.'], 'B', 'es pequeña pero muy bonita。', 'Mi tienda es pequeña pero muy bonita'),
   rq('¿Cómo son las peonías?', ['Pequeñas y baratas.', 'Grandes, suaves y huelen bien.', 'Azules.', 'Feas.'], 'B', 'Son grandes, suaves y huelen muy bien。', 'Son grandes, suaves y huelen muy bien'),
   rq('¿Cuánto cuesta una peonía?', ['Dos euros.', 'Cuatro euros.', 'Seis euros.', 'Diez euros.'], 'B', 'cuesta cuatro euros。', 'una peonía cuesta cuatro euros'),
   rq('¿Por qué vienen muchos clientes jóvenes?', ['Porque es barato.', 'Porque ven una serie china.', 'Porque es San Valentín.', 'Porque Rosa es famosa.'], 'B', 'después de ver una serie china。', 'después de ver una serie china'),
  ]),
 ], ([
  'Mi mejor amiga se llama Nuria. Es {0} y delgada, y tiene el pelo largo y {1}. Es muy {2} y siempre ayuda a todos.',
  'Sus ojos son {3} y grandes. Le gustan las series {4} y la ropa elegante. Nuria y yo somos muy {5}: ¡hablamos por teléfono todos los días!',
 ], ['alta', 'negro', 'simpática', 'marrones', 'chinas', 'amigas']),
 E('请写一篇短文,描述一位你喜欢的演员或朋友,内容包括:<br>(1) 他/她是谁;<br>(2) 外貌(至少三个形容词);<br>(3) 性格(至少三个形容词)。<br>请注意形容词的性数一致。', 'Mi persona favorita', '(tu nombre)'),
 [PT('形容词的性数一致', '1–10、11–18、25–30', '-o/-a 变四种：bonito, bonita, bonitos, bonitas；-e 和辅音结尾只变单复数：grande(s), joven/jóvenes。', ['buen día, gran actor']),
  PT('国籍形容词', '5、11', 'chino, china, chinos, chinas；español, española。'),
  PT('saber + 原形 / saber de', '22', 'sabe cultivar peonías；sabe mucho de flores。')],
 [['valiente', 'adj.', '勇敢的', 'Es una mujer valiente.'], ['cultivar', 'v.', '种植', 'Sabe cultivar peonías.'], ['la peonía', 'n.f.', '牡丹', 'Las peonías son preciosas.'], ['libre', 'adj.', '自由的', 'Quiere ser libre.'], ['el negocio', 'n.m.', '生意', 'Quiere tener su negocio.'], ['el traje', 'n.m.', '服装', 'Los trajes son bonitos.'], ['antiguo, -a', 'adj.', '古代的，古老的', 'Casas antiguas.'], ['dorado, -a', 'adj.', '金色的', 'Rojo y dorado.'], ['independiente', 'adj.', '独立的', 'Es independiente.'], ['la floristería', 'n.f.', '花店', 'Tengo una floristería.'], ['suave', 'adj.', '柔软的', 'Son suaves.'], ['oler', 'v.', '闻起来', 'Huelen muy bien.']])

# ---------- A1-11 女团：K-pop 舞蹈课 ----------
A1('a1-11', 11, 'K-pop 舞蹈课', '女团', '数字、时间与名词', ['a1-02', 'a1-01', 'a1-07'], [
  mc('La clase de baile es ___ martes.', ['los', 'el', 'las', 'en'], 'A', '每周二：los martes。'),
  mc('—¿Qué hora es? —Son ___ cinco y media.', ['las', 'los', 'la', 'el'], 'A', '钟点用 las：son las cinco y media。'),
  mc('—¿Qué hora es? —Es ___ una.', ['la', 'las', 'el', 'una'], 'A', '一点用单数：es la una。'),
  mc('En la clase hay quince ___.', ['estudiantes', 'estudiante', 'estudiantas', 'estudiantos'], 'A', '复数：estudiantes。'),
  mc('La clase cuesta veinte ___.', ['euros', 'euro', 'euroes', 'euras'], 'A', '复数 euros。'),
  mc('Bailamos ___ canciones de ITZY y IVE.', ['las', 'los', 'el', 'la'], 'A', 'canciones 阴性复数。'),
  mc('Mi cumpleaños es el ___ de mayo.', ['quince', 'quinceavo', 'quinto', 'quincena'], 'A', '日期用基数词：el quince de mayo。'),
  mc('Treinta y cinco más diez son ___.', ['cuarenta y cinco', 'cincuenta', 'cuarenta', 'treinta y quince'], 'A', '35 + 10 = 45。'),
  mc('La profesora ___ muy bien.', ['baila', 'bailan', 'bailo', 'bailas'], 'A', 'ella → baila。'),
  mc('Necesito unos ___ nuevos para bailar.', ['zapatos', 'zapatas', 'zapato', 'zapatoes'], 'A', 'zapatos 阳性复数。'),
 ], ([
  'Me llamo Irene y tengo trece años. Los lunes y los miércoles voy a una clase de baile K-pop. La clase {0} a las seis y termina a {1} siete y media.',
  'En mi clase hay doce chicas y tres {2}. La profesora se llama Ana y es muy simpática. Cada mes aprendemos {3} coreografía nueva.',
  'Este mes bailamos una canción de IVE. Mis amigas y yo {4} mucho en casa. La clase cuesta treinta {5} al mes. El {6} 20 de junio hay un festival y todos los estudiantes vamos a bailar en el teatro. ¡Estoy muy {7}!',
 ], [
  cq(['empieza', 'empiezan', 'empezo', 'empezamos'], 'A', 'la clase → empieza。'),
  cq(['las', 'la', 'los', 'el'], 'A', 'a las siete y media。'),
  cq(['chicos', 'chico', 'chicas', 'chicoes'], 'A', 'tres + 复数 chicos。'),
  cq(['una', 'un', 'la', 'unas'], 'A', 'coreografía 阴性单数。'),
  cq(['practicamos', 'practican', 'practico', 'practicas'], 'A', 'mis amigas y yo = nosotras。'),
  cq(['euros', 'euro', 'euras', 'euroes'], 'A', '复数 euros。'),
  cq(['día', 'mes', 'año', 'hora'], 'A', 'el día 20 de junio。'),
  cq(['emocionada', 'emocionado', 'emocionadas', 'emociona'], 'A', 'Irene 是女生 → emocionada。'),
 ]), [
  PASS('A', '舞蹈课时间表', 'dance class schedule', [
   'Academia de baile «Estrella». Clases de K-pop para jóvenes de 12 a 18 años.',
   'Nivel inicial: lunes y miércoles, de 17:00 a 18:30. Nivel medio: martes y jueves, de 18:00 a 19:30. Nivel avanzado: viernes, de 17:00 a 20:00.',
   'Precio: 30 euros al mes (un día a la semana) o 50 euros al mes (dos días). El primer día es gratis.'], [
   rq('¿Para quién son las clases?', ['Para niños de 6 años.', 'Para jóvenes de 12 a 18 años.', 'Para adultos.', 'Para profesores.'], 'B', 'para jóvenes de 12 a 18 años。', 'para jóvenes de 12 a 18 años'),
   rq('¿Cuándo es el nivel medio?', ['Lunes y miércoles.', 'Martes y jueves.', 'Los viernes.', 'Los sábados.'], 'B', 'Nivel medio: martes y jueves。', 'Nivel medio: martes y jueves'),
   rq('¿Cuántas horas dura la clase de nivel avanzado?', ['Una hora.', 'Hora y media.', 'Dos horas.', 'Tres horas.'], 'D', '17:00 a 20:00 = 3 小时。', 'de 17:00 a 20:00'),
   rq('¿Cuánto cuesta ir dos días a la semana?', ['30 euros al mes.', '50 euros al mes.', 'Es gratis.', '20 euros.'], 'B', '50 euros al mes (dos días)。', '50 euros al mes (dos días)'),
  ]),
  PASS('B', '购物清单', 'shopping list', [
   'Lista de compras para el festival de baile:',
   'Dos camisetas negras (12 euros cada una). Un pantalón blanco (20 euros). Unos zapatos de deporte (35 euros). Una gorra (8 euros).',
   'Mi madre paga los zapatos y yo pago lo demás con mi dinero. ¡Tengo que ahorrar!',
   '<span style="float:right">（虚构人物）</span>'], [
   rq('¿Cuántas camisetas necesita?', ['Una.', 'Dos.', 'Tres.', 'Cuatro.'], 'B', 'Dos camisetas negras。', 'Dos camisetas negras'),
   rq('¿De qué color es el pantalón?', ['Negro.', 'Blanco.', 'Rojo.', 'Azul.'], 'B', 'Un pantalón blanco。', 'Un pantalón blanco'),
   rq('¿Cuánto cuestan las dos camisetas?', ['12 euros.', '20 euros.', '24 euros.', '35 euros.'], 'C', '12 × 2 = 24。', '12 euros cada una'),
   rq('¿Qué paga la madre?', ['La gorra.', 'Las camisetas.', 'Los zapatos.', 'Todo.'], 'C', 'Mi madre paga los zapatos。', 'Mi madre paga los zapatos'),
  ]),
 ], ([
  'Hoy es {0}, el diez de octubre. Son las cuatro de la {1}.',
  'Tengo clase de baile a las {2}. Antes tengo que comprar unos zapatos nuevos. Cuestan cuarenta {3}. Mi hermana dice: «¡Son muy {4}!». Pero yo tengo el dinero: ahorro cinco euros cada {5}.',
 ], ['viernes', 'tarde', 'seis', 'euros', 'caros', 'semana']),
 E('请写一篇短文,介绍你一周的课外活动安排,内容包括:<br>(1) 你参加什么活动、在哪里;<br>(2) 星期几、几点到几点;<br>(3) 费用和你的感受。<br>请正确使用数字、钟点和星期。', 'Mi semana', '(tu nombre)'),
 [PT('钟点', '2、3、10、11、20、23', 'es la una；son las dos/tres…；y media, y cuarto, menos cuarto。'),
  PT('星期与日期', '1、7、17、25', 'los lunes（每周一）；el quince de mayo（日期用基数词）。'),
  PT('名词复数', '4、5、6、10、13、16', '元音结尾 +s，辅音结尾 +es：estudiantes, euros, zapatos。'),
  PT('数字', '8、15、24', '16–29 写成一个词（dieciséis…veintinueve）；31 以后用 y：treinta y cinco。')],
 [['la academia', 'n.f.', '培训学校', 'Voy a una academia de baile.'], ['el nivel', 'n.m.', '级别', 'Nivel inicial.'], ['inicial', 'adj.', '初级的', 'Es el nivel inicial.'], ['avanzado, -a', 'adj.', '高级的', 'Nivel avanzado.'], ['al mes', '短语', '每月', 'Cuesta 30 euros al mes.'], ['la camiseta', 'n.f.', 'T恤', 'Dos camisetas negras.'], ['el pantalón', 'n.m.', '裤子', 'Un pantalón blanco.'], ['los zapatos de deporte', 'n.m.pl.', '运动鞋', 'Necesito zapatos de deporte.'], ['la gorra', 'n.f.', '鸭舌帽', 'Una gorra de 8 euros.'], ['lo demás', '短语', '其余的', 'Pago lo demás.'], ['empezar', 'v.', '开始', 'La clase empieza a las seis.'], ['terminar', 'v.', '结束', 'Termina a las siete y media.']])
