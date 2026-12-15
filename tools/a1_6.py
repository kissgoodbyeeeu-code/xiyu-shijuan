from a1h import *

# ---------- A1-16 国剧：想把你和时间藏起来（王安宇） ----------
A1('a1-16', 16, '王安宇与《想把你和时间藏起来》', '国剧', '一般现在时：规则动词', ['a1-07', 'a1-10', 'a1-05'], [
  mc('Ji Qinghe ___ relojes antiguos.', ['repara', 'reparo', 'reparan', 'reparas'], 'A', 'él → -ar 动词 -a。'),
  mc('Yo ___ en una biblioteca los sábados.', ['trabajo', 'trabaja', 'trabajas', 'trabajamos'], 'A', 'yo → -o。'),
  mc('¿Tú ___ novelas románticas?', ['lees', 'lee', 'leo', 'leen'], 'A', 'tú → -er 动词 -es。'),
  mc('Nosotros ___ en Madrid.', ['vivimos', 'vivemos', 'viven', 'vivo'], 'A', 'nosotros -ir → -imos。'),
  mc('Los actores ___ mucho antes del rodaje.', ['ensayan', 'ensaya', 'ensayamos', 'ensayo'], 'A', 'ellos → -an。'),
  mc('Shen Qianzhan ___ series de televisión.', ['produce', 'produzca', 'producen', 'produzco'], 'A', 'producir 第三人称 produce。'),
  mc('¿Vosotros ___ el chino?', ['comprendéis', 'comprenden', 'comprendemos', 'comprendes'], 'A', 'vosotros -er → -éis。'),
  mc('Mi hermana y yo ___ la serie juntas.', ['vemos', 'ven', 'veis', 'veo'], 'A', 'nosotras → vemos。'),
  mc('Él ___ correos a su jefe.', ['escribe', 'escriba', 'escribo', 'escriben'], 'A', 'él -ir → -e。'),
  mc('¿Dónde ___ (ustedes)?', ['viven', 'vivís', 'vive', 'vivimos'], 'A', 'ustedes 用第三人称复数。'),
 ], ([
  '«I Live in Your Time» (《想把你和时间藏起来》) es una serie romántica de iQiyi. Los protagonistas son Wang Anyu y Zhang Ruonan. La serie está basada en una novela de Bei Qing.',
  'Wang Anyu es Ji Qinghe, un hombre tranquilo que {0} en el Museo del Palacio de Pekín. Él {1} relojes antiguos con mucho cuidado.',
  'Zhang Ruonan es Shen Qianzhan, una productora de series. Ella {2} mucho y siempre {3} rápido. Cinco años después de conocerse, los dos se {4} otra vez por los derechos de una novela.',
  'Yo {5} la novela original en chino. Mis amigas y yo {6} la serie con mucha ilusión. ¿Y tú? ¿{7} novelas chinas?',
 ], [
  cq(['trabaja', 'trabajan', 'trabajo', 'trabajas'], 'A', 'él → trabaja。'),
  cq(['repara', 'reparan', 'reparo', 'reparamos'], 'A', 'él → repara。'),
  cq(['trabaja', 'trabajan', 'trabajo', 'trabajas'], 'A', 'ella → trabaja。'),
  cq(['camina', 'caminan', 'camino', 'caminas'], 'A', 'ella → camina。'),
  cq(['encuentran', 'encuentra', 'encontran', 'encuentramos'], 'A', 'los dos → se encuentran（o→ue）。'),
  cq(['leo', 'lee', 'lees', 'leemos'], 'A', 'yo → leo。'),
  cq(['esperamos', 'esperan', 'espero', 'esperáis'], 'A', 'nosotras → esperamos。'),
  cq(['Lees', 'Lee', 'Leo', 'Leen'], 'A', 'tú → lees。'),
 ]), [
  PASS('A', '古董钟表', 'antique clock repair workshop', [
   '«I Live in Your Time» (《想把你和时间藏起来》) es una serie de iQiyi con Wang Anyu y Zhang Ruonan. Está basada en una novela de la escritora Bei Qing.',
   'Él es un experto que repara relojes antiguos en el Museo del Palacio. Ella es una productora de cine y televisión. Ella vive muy deprisa; él vive despacio y con calma.',
   'La historia habla del tiempo: los dos viven a dos velocidades diferentes, pero poco a poco se entienden.'], [
   rq('¿En qué se basa la serie?', ['En una película.', 'En una novela de Bei Qing.', 'En un cómic coreano.', 'En una historia real.'], 'B', 'basada en una novela de … Bei Qing。', 'Está basada en una novela de la escritora Bei Qing'),
   rq('¿Qué hace el protagonista?', ['Es actor.', 'Repara relojes antiguos.', 'Es productor.', 'Es profesor.'], 'B', 'repara relojes antiguos。', 'repara relojes antiguos en el Museo del Palacio'),
   rq('¿Cómo vive la protagonista?', ['Muy deprisa.', 'Muy despacio.', 'Sin trabajo.', 'En el museo.'], 'A', 'Ella vive muy deprisa。', 'Ella vive muy deprisa'),
   rq('¿De qué habla la historia?', ['Del tiempo.', 'De la comida.', 'De deportes.', 'De viajes espaciales.'], 'A', 'La historia habla del tiempo。', 'La historia habla del tiempo'),
  ]),
  PASS('B', '钟表店广告', 'watch repair shop sign', [
   'Relojería Martín — Desde 1975.',
   'Reparamos relojes de pared, de bolsillo y de pulsera. Limpiamos y cambiamos pilas en diez minutos.',
   'Abrimos de lunes a viernes de 10:00 a 14:00 y de 17:00 a 20:00. Los sábados abrimos solo por la mañana. Los domingos cerramos.',
   'Calle Mayor, 25. Teléfono: 912 345 678.'], [
   rq('¿Desde cuándo existe la relojería?', ['Desde 1957.', 'Desde 1975.', 'Desde 2005.', 'Desde 2025.'], 'B', 'Desde 1975。', 'Desde 1975'),
   rq('¿Cuánto tiempo necesitan para cambiar una pila?', ['Diez minutos.', 'Una hora.', 'Un día.', 'Una semana.'], 'A', 'cambiamos pilas en diez minutos。', 'cambiamos pilas en diez minutos'),
   rq('¿Cuándo abren los sábados?', ['Todo el día.', 'Solo por la mañana.', 'Solo por la tarde.', 'No abren.'], 'B', 'Los sábados abrimos solo por la mañana。', 'Los sábados abrimos solo por la mañana'),
   rq('¿Qué día cierra la tienda?', ['El lunes.', 'El sábado.', 'El domingo.', 'El viernes.'], 'C', 'Los domingos cerramos。', 'Los domingos cerramos'),
  ]),
 ], ([
  'Mi abuelo {0} en un pueblo pequeño. Por la mañana {1} el periódico y bebe café. Luego {2} por el parque con su perro.',
  'Por la tarde él y mi abuela {3} la comida juntos. Mi abuelo también {4} relojes viejos: ¡es su gran pasión! Los domingos mi familia y yo {5} a verlos.',
 ], ['vive', 'lee', 'pasea', 'preparan', 'repara', 'viajamos']),
 E('请写一篇短文,介绍一位家人或你喜欢的剧中人物的工作和日常,内容包括:<br>(1) 他/她做什么工作、在哪里工作;<br>(2) 他/她每天做什么(至少四件事);<br>(3) 你对他/她的看法。<br>请使用 -ar、-er、-ir 规则动词。', 'Su trabajo y su día', '(tu nombre)'),
 [PT('一般现在时：规则动词', '1–10、11–18、27–32', '-ar: -o, -as, -a, -amos, -áis, -an；-er: -o, -es, -e, -emos, -éis, -en；-ir: -o, -es, -e, -imos, -ís, -en。', ['ustedes 用第三人称复数：viven']),
  PT('个别不规则', '6、15', 'producir → produce；encontrar → encuentran（o→ue）。'),
  PT('钟点与营业时间', '23–26', 'de 10:00 a 14:00；los domingos cerramos。')],
 [['el reloj', 'n.m.', '钟，表', 'Repara relojes antiguos.'], ['reparar', 'v.', '修理', 'Él repara relojes.'], ['con cuidado', '短语', '小心地', 'Trabaja con cuidado.'], ['el / la productor, -a', 'n.', '制片人', 'Es productora de series.'], ['los derechos', 'n.m.pl.', '版权', 'Los derechos de una novela.'], ['la ilusión', 'n.f.', '期待，憧憬', 'Esperamos con ilusión.'], ['deprisa', 'adv.', '匆忙地', 'Vive muy deprisa.'], ['despacio', 'adv.', '慢慢地', 'Vive despacio.'], ['la velocidad', 'n.f.', '速度', 'Dos velocidades diferentes.'], ['la pila', 'n.f.', '电池', 'Cambiamos pilas.'], ['abrir', 'v.', '开门', 'Abrimos a las diez.'], ['pasear', 'v.', '散步', 'Pasea por el parque.']])

# ---------- A1-17 女团：aespa 粉丝的一天 ----------
A1('a1-17', 17, 'aespa 粉丝的一天', '女团', '反身动词与日常作息', ['a1-12', 'a1-07', 'a1-11'], [
  mc('Yo ___ a las siete.', ['me levanto', 'levanto', 'se levanta', 'me levanta'], 'A', 'levantarse：me levanto。'),
  mc('¿A qué hora ___ tú?', ['te acuestas', 'te acostas', 'se acuesta', 'me acuesto'], 'A', 'acostarse o→ue：te acuestas。'),
  mc('Mi hermana ___ en el baño veinte minutos.', ['se ducha', 'ducha', 'me ducho', 'se duchan'], 'A', 'ducharse：se ducha。'),
  mc('Nosotros ___ temprano los lunes.', ['nos despertamos', 'nos despertemos', 'se despiertan', 'nos despiertamos'], 'A', 'nosotros 不变：nos despertamos。'),
  mc('Karina ___ antes de salir al escenario.', ['se maquilla', 'maquilla', 'me maquillo', 'se maquillan'], 'A', 'maquillarse：se maquilla。'),
  mc('¿Cómo ___ (vosotros)? —Somos Lucía y Pau.', ['os llamáis', 'se llaman', 'nos llamamos', 'te llamas'], 'A', 'vosotros：os llamáis。'),
  mc('Después de cenar, yo ___ los dientes.', ['me lavo', 'lavo me', 'se lava', 'me lava'], 'A', 'lavarse los dientes：me lavo。'),
  mc('Los fines de semana mis padres ___ tarde.', ['se levantan', 'se levanta', 'levantan', 'nos levantamos'], 'A', 'ellos：se levantan。'),
  mc('Me ___ un vestido negro para el concierto.', ['pongo', 'pone', 'pongas', 'pono'], 'A', 'ponerse：me pongo（不规则）。'),
  mc('Voy a ___ temprano porque mañana hay examen.', ['acostarme', 'me acostar', 'acostar', 'acuestarme'], 'A', '原形后接代词：acostarme。'),
 ], ([
  'Me llamo Daniela y soy una gran fan de aespa. Los días de colegio {0} a las siete menos cuarto. Primero me ducho y {1} la ropa. Después desayuno con mi madre.',
  'Hoy es un día especial: ¡aespa tiene concierto en Madrid! Por la tarde me {2} el pelo y me maquillo un poco. Me pongo la camiseta del grupo y {3} de casa a las cinco.',
  'Mi amiga Sofía y yo nos {4} en la puerta del estadio. ¡Hay muchísimas personas! Cantamos y gritamos los nombres de Karina, Giselle, Winter y Ningning.',
  'Volvemos a casa a medianoche. Estoy muy cansada, pero muy feliz. Me {5} los dientes, me pongo el pijama y me {6} a la una. ¡Mañana va a ser difícil {7}!',
 ], [
  cq(['me despierto', 'me despierta', 'despierto', 'me desperto'], 'A', 'despertarse e→ie：me despierto。'),
  cq(['me pongo', 'me pone', 'pongo me', 'me pono'], 'A', 'ponerse：me pongo。'),
  cq(['peino', 'peina', 'peinas', 'peinan'], 'A', 'me peino。'),
  cq(['salgo', 'sale', 'salo', 'salimos'], 'A', 'salir：yo salgo。'),
  cq(['encontramos', 'encuentramos', 'encuentran', 'encontráis'], 'A', 'encontrarse：nos encontramos（nosotros 不变）。'),
  cq(['lavo', 'lava', 'lavas', 'lavamos'], 'A', 'me lavo los dientes。'),
  cq(['acuesto', 'acosto', 'acuesta', 'acostamos'], 'A', 'acostarse o→ue：me acuesto。'),
  cq(['levantarme', 'me levantar', 'levantar', 'me levanto'], 'A', '原形 + 代词：levantarme。'),
 ]), [
  PASS('A', '演唱会入场', 'concert crowd lightsticks', [
   'aespa es un grupo de chicas de SM Entertainment. Debuta en noviembre de 2020 con la canción «Black Mamba».',
   'Las miembros son Karina, Giselle, Winter y Ningning. Giselle es mitad coreana y mitad japonesa, y Ningning es de China.',
   'El grupo es famoso por su concepto de mundo virtual: cada miembro tiene un avatar llamado «ae».'], [
   rq('¿Cuándo debuta aespa?', ['En 2018.', 'En noviembre de 2020.', 'En 2022.', 'En 2024.'], 'B', 'Debuta en noviembre de 2020。', 'Debuta en noviembre de 2020'),
   rq('¿Cuál es su primera canción?', ['«Next Level».', '«Black Mamba».', '«Supernova».', '«Whiplash».'], 'B', 'con la canción «Black Mamba»。', 'con la canción «Black Mamba»'),
   rq('¿De dónde es Ningning?', ['De Japón.', 'De China.', 'De Corea.', 'De Tailandia.'], 'B', 'Ningning es de China。', 'Ningning es de China'),
   rq('¿Cómo se llaman los avatares?', ['«ae».', '«MY».', '«naevis».', '«KWANGYA».'], 'A', 'un avatar llamado «ae»。', 'un avatar llamado «ae»'),
  ]),
  PASS('B', '作息时间表', 'daily routine schedule', [
   'El horario de Hugo, estudiante de 14 años:',
   '7:00 Se despierta y se levanta. 7:15 Se ducha y se viste. 7:30 Desayuna. 8:00 Va al instituto en bicicleta.',
   '14:30 Come en casa. 16:00 Hace los deberes. 18:00 Entrena al baloncesto. 21:00 Cena con su familia. 22:30 Se acuesta.',
   '<span style="float:right">（虚构人物）</span>'], [
   rq('¿Qué hace Hugo a las 7:15?', ['Desayuna.', 'Se ducha y se viste.', 'Se levanta.', 'Va al instituto.'], 'B', '7:15 Se ducha y se viste。', '7:15 Se ducha y se viste'),
   rq('¿Cómo va al instituto?', ['A pie.', 'En autobús.', 'En bicicleta.', 'En coche.'], 'C', 'en bicicleta。', 'Va al instituto en bicicleta'),
   rq('¿Qué deporte practica?', ['Fútbol.', 'Tenis.', 'Baloncesto.', 'Natación.'], 'C', 'Entrena al baloncesto。', 'Entrena al baloncesto'),
   rq('¿A qué hora se acuesta?', ['A las 21:00.', 'A las 22:00.', 'A las 22:30.', 'A las 23:30.'], 'C', '22:30 Se acuesta。', '22:30 Se acuesta'),
  ]),
 ], ([
  'Los domingos son mis días favoritos. No {0} temprano: me levanto a las diez. Primero me ducho y me {1} ropa cómoda.',
  'Por la tarde mis amigas y yo nos {2} en el parque. Charlamos, escuchamos música y {3} vídeos de baile. Por la noche me {4} el pelo y preparo la mochila. Me acuesto pronto porque el lunes me tengo que {5} a las siete.',
 ], ['me despierto', 'pongo', 'vemos', 'grabamos', 'lavo', 'levantar']),
 E('请写一篇短文,描述你的一天(普通的一天或特别的一天,比如去看演唱会),内容包括:<br>(1) 早上几点起床、做什么;<br>(2) 白天的活动;<br>(3) 晚上几点睡觉。<br>请使用至少五个反身动词(levantarse, ducharse, ponerse, acostarse…)。', 'Mi día', '(tu nombre)'),
 [PT('反身动词', '1–10、11–18、27–32', 'me, te, se, nos, os, se + 动词：me levanto, te acuestas, se ducha, nos despertamos。', ['原形时代词放后面：acostarme, levantarme']),
  PT('反身动词中的词根变化', '2、4、11、17', 'despertarse e→ie，acostarse o→ue，nosotros/vosotros 不变。'),
  PT('ponerse / salir 第一人称', '9、12、14', 'me pongo, salgo。')],
 [['levantarse', 'v.', '起床', 'Me levanto a las siete.'], ['despertarse', 'v.', '醒来', 'Me despierto temprano.'], ['ducharse', 'v.', '淋浴', 'Me ducho por la mañana.'], ['vestirse', 'v.', '穿衣服', 'Se viste rápido.'], ['ponerse', 'v.', '穿上', 'Me pongo la camiseta.'], ['peinarse', 'v.', '梳头', 'Me peino el pelo.'], ['maquillarse', 'v.', '化妆', 'Me maquillo un poco.'], ['lavarse los dientes', '短语', '刷牙', 'Me lavo los dientes.'], ['acostarse', 'v.', '上床睡觉', 'Me acuesto a la una.'], ['la medianoche', 'n.f.', '午夜', 'Volvemos a medianoche.'], ['el estadio', 'n.m.', '体育场', 'En la puerta del estadio.'], ['el horario', 'n.m.', '时间表', 'El horario de Hugo.']])

# ---------- A1-18 国剧：今天是太阳雨（综合复习） ----------
A1('a1-18', 18, '《今天是太阳雨》（A1 综合复习）', '国剧', 'A1 综合复习：现在时与常用结构', ['a1-08', 'a1-12', 'a1-06'], [
  mc('Zheng Yu ___ biología en la universidad.', ['estudia', 'estudio', 'estudian', 'estudias'], 'A', '规则 -ar：ella estudia。'),
  mc('Ella ___ tres trabajos para pagar sus estudios.', ['tiene', 'tene', 'tienen', 'tengo'], 'A', 'tener e→ie：tiene。'),
  mc('Chen Yanzhou ___ un chico serio y tranquilo.', ['es', 'está', 'hay', 'son'], 'A', '性格：ser。'),
  mc('Hoy Zheng Yu ___ muy cansada.', ['está', 'es', 'hay', 'son'], 'A', '状态：estar。'),
  mc('En la universidad ___ un premio muy importante.', ['hay', 'está', 'es', 'son'], 'A', '引出新事物：hay。'),
  mc('A los fans les ___ mucho la pareja.', ['gusta', 'gustan', 'gustas', 'gusto'], 'A', 'la pareja 单数 → gusta。'),
  mc('Zheng Yu ___ muy temprano todos los días.', ['se levanta', 'levanta', 'se levantan', 'me levanto'], 'A', '反身动词：se levanta。'),
  mc('¿___ es el actor principal? —Dong Sicheng.', ['Quién', 'Qué', 'Cuál', 'Cómo'], 'A', '问人：quién。'),
  mc('Esta noche ___ a ver dos episodios.', ['voy', 'vas', 'va', 'van'], 'A', 'yo → voy a + 原形。'),
  mc('Ellos no ___ ganar el premio los dos: solo hay uno.', ['pueden', 'puede', 'poden', 'podemos'], 'A', 'poder o→ue：pueden。'),
 ], ([
  '«It\'s Sunny and Rainy Today» (《今天是太阳雨》) es una serie juvenil china con Yang Chaoyue y Dong Sicheng. Dong Sicheng también {0} WinWin, cantante de NCT y WayV.',
  'Zheng Yu {1} una estudiante de biología. Es muy trabajadora: estudia mucho y {2} en una tienda por la noche. Siempre {3} muy temprano y nunca tiene tiempo para descansar.',
  'Chen Yanzhou es un estudiante brillante. {4} a la universidad después de un año fuera. Al principio, los dos {5} rivales: quieren ganar el mismo premio.',
  'Poco a poco, ellos se conocen mejor y se ayudan. A mí me {6} esta serie porque es tierna y realista. ¡Y la música {7} preciosa!',
 ], [
  cq(['es', 'está', 'se llama', 'hay'], 'A', 'Dong Sicheng 也就是 WinWin：es WinWin。'),
  cq(['es', 'está', 'hay', 'son'], 'A', '身份：es una estudiante。'),
  cq(['trabaja', 'trabajan', 'trabajo', 'trabajas'], 'A', 'ella → trabaja。'),
  cq(['se levanta', 'levanta', 'se levantan', 'me levanto'], 'A', '反身：se levanta。'),
  cq(['Vuelve', 'Volve', 'Vuelvo', 'Vuelven'], 'A', 'volver o→ue：vuelve。'),
  cq(['son', 'están', 'es', 'hay'], 'A', '身份/关系：son rivales。'),
  cq(['encanta', 'encantan', 'encanto', 'encantas'], 'A', 'esta serie 单数 → encanta。'),
  cq(['es', 'está', 'son', 'hay'], 'A', '特点：es preciosa。'),
 ]), [
  PASS('A', '雨中晴天', 'sun shower rain sunlight', [
   '«It\'s Sunny and Rainy Today» (《今天是太阳雨》) es una serie juvenil de Mango TV. Los protagonistas son Yang Chaoyue y Dong Sicheng.',
   'Zheng Yu, la protagonista, estudia biología. Su familia tiene problemas de dinero, por eso ella estudia con una beca y tiene varios trabajos a tiempo parcial.',
   'Chen Yanzhou es un chico inteligente pero muy cerrado. Los dos compiten por una beca, pero con el tiempo se ayudan y se entienden.'], [
   rq('¿En qué plataforma está la serie?', ['En Youku.', 'En Mango TV.', 'En Netflix.', 'En iQiyi.'], 'B', 'una serie juvenil de Mango TV。', 'una serie juvenil de Mango TV'),
   rq('¿Qué estudia Zheng Yu?', ['Medicina.', 'Biología.', 'Historia.', 'Música.'], 'B', 'estudia biología。', 'estudia biología'),
   rq('¿Por qué tiene varios trabajos?', ['Porque le gusta trabajar.', 'Porque su familia tiene problemas de dinero.', 'Para comprar ropa.', 'Para viajar.'], 'B', 'Su familia tiene problemas de dinero, por eso…', 'Su familia tiene problemas de dinero'),
   rq('¿Cómo es Chen Yanzhou al principio?', ['Inteligente pero muy cerrado.', 'Hablador y divertido.', 'Perezoso.', 'Muy pobre.'], 'A', 'inteligente pero muy cerrado。', 'es un chico inteligente pero muy cerrado'),
  ]),
  PASS('B', '兼职招聘', 'part time job poster cafe', [
   'Se busca estudiante para trabajar en la cafetería «Sol y Lluvia».',
   'Horario: viernes, sábados y domingos, de 17:00 a 21:00. Sueldo: 9 euros la hora.',
   'Buscamos una persona simpática, responsable y puntual. Es necesario hablar español e inglés. Si hablas chino, ¡mucho mejor!',
   'Envía tu currículum a trabajo@solylluvia.es antes del 30 de enero.'], [
   rq('¿Qué días es el trabajo?', ['De lunes a viernes.', 'Viernes, sábados y domingos.', 'Solo los domingos.', 'Todos los días.'], 'B', 'viernes, sábados y domingos。', 'viernes, sábados y domingos'),
   rq('¿Cuántas horas trabaja cada día?', ['Dos.', 'Tres.', 'Cuatro.', 'Ocho.'], 'C', '17:00 a 21:00 = 4 小时。', 'de 17:00 a 21:00'),
   rq('¿Qué idiomas son necesarios?', ['Español e inglés.', 'Solo español.', 'Chino y coreano.', 'Francés.'], 'A', 'Es necesario hablar español e inglés。', 'Es necesario hablar español e inglés'),
   rq('¿Hasta cuándo puedes enviar el currículum?', ['Hasta el 30 de enero.', 'Hasta el 30 de junio.', 'Hasta el viernes.', 'No hay fecha.'], 'A', 'antes del 30 de enero。', 'antes del 30 de enero'),
  ]),
 ], ([
  'Me llamo Lucas y {0} estudiante de primero en la universidad. Vivo en una residencia con otros estudiantes. Mi habitación {1} en el tercer piso.',
  'Todos los días me levanto a las ocho y voy a clase. Por la tarde {2} en una librería porque necesito dinero. Me {3} mucho mi trabajo: ¡hay libros por todas partes! Este fin de semana {4} a visitar a mi familia. {5} muchas ganas de verlos.',
 ], ['soy', 'está', 'trabajo', 'gusta', 'voy', 'Tengo']),
 E('请写一篇短文,介绍你的学习和生活,内容包括:<br>(1) 你是谁、在哪里学习、性格怎么样;<br>(2) 你平时的一天;<br>(3) 你喜欢什么,以及这个周末的计划。<br>请综合使用 ser / estar / hay、gustar、反身动词和 ir a + 原形。', 'Mi vida de estudiante', '(tu nombre)'),
 [PT('ser / estar / hay', '3、4、5、11、12、16、18、27–28', 'ser：身份、性格；estar：状态、位置；hay：引出新事物。'),
  PT('规则与不规则现在时', '1、2、10、13、15、29、32', 'estudia, trabaja；tiene, vuelve, pueden（词根变化）。'),
  PT('gustar / encantar', '6、17、30', '被喜欢的东西作主语：me encanta esta serie。'),
  PT('反身动词与 ir a', '7、9、14、31', 'se levanta；voy a ver。'),
  PT('疑问词', '8', '¿Quién es el actor principal?')],
 [['juvenil', 'adj.', '青春的', 'Una serie juvenil.'], ['la biología', 'n.f.', '生物学', 'Estudia biología.'], ['brillante', 'adj.', '优秀的；耀眼的', 'Es un estudiante brillante.'], ['el / la rival', 'n.', '对手', 'Son rivales.'], ['el premio', 'n.m.', '奖', 'Quieren ganar el premio.'], ['la beca', 'n.f.', '奖学金', 'Estudia con una beca.'], ['a tiempo parcial', '短语', '兼职的', 'Un trabajo a tiempo parcial.'], ['cerrado, -a', 'adj.', '封闭的，内向的', 'Es muy cerrado.'], ['tierno, -a', 'adj.', '温柔的；动人的', 'La serie es tierna.'], ['el sueldo', 'n.m.', '工资', 'Sueldo: 9 euros la hora.'], ['puntual', 'adj.', '守时的', 'Buscamos una persona puntual.'], ['el currículum', 'n.m.', '简历', 'Envía tu currículum.']])
