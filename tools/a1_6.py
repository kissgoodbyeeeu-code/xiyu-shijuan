from a1h import *

# ---------- A1-16 国剧：早春晴朗 ----------
A1('a1-16', 16, '《早春晴朗》特辑', '国剧', '一般现在时：规则动词', ['a1-07', 'a1-10', 'a1-05'], [
  mc('Shang Zhitao ___ en una agencia de publicidad.', ['trabaja', 'trabajo', 'trabajan', 'trabajas'], 'A', 'ella → -ar 动词 -a。'),
  mc('Yo ___ en el metro todos los días.', ['leo', 'lee', 'lees', 'leemos'], 'A', 'yo → -o。'),
  mc('¿Tú ___ en Pekín?', ['vives', 'vive', 'vivo', 'viven'], 'A', 'tú → -ir 动词 -es。'),
  mc('Nosotros ___ un anuncio nuevo.', ['diseñamos', 'diseñan', 'diseño', 'diseñáis'], 'A', 'nosotros → -amos。'),
  mc('Los jefes ___ las ideas de los empleados.', ['escuchan', 'escucha', 'escuchamos', 'escucho'], 'A', 'ellos → -an。'),
  mc('Luan Nian ___ mucho y habla poco.', ['observa', 'observan', 'observo', 'observas'], 'A', 'él → -a。'),
  mc('¿Vosotros ___ café por la mañana?', ['bebéis', 'beben', 'bebemos', 'bebes'], 'A', 'vosotros -er → -éis。'),
  mc('Mi compañera y yo ___ la comida juntas.', ['compartimos', 'comparten', 'compartemos', 'comparto'], 'A', 'nosotras -ir → -imos。'),
  mc('Ella ___ correos a los clientes.', ['escribe', 'escriba', 'escribo', 'escriben'], 'A', 'ella -ir → -e。'),
  mc('¿Dónde ___ (ustedes)?', ['trabajan', 'trabajáis', 'trabaja', 'trabajamos'], 'A', 'ustedes 用第三人称复数。'),
 ], ([
  '«Early Spring» (《早春晴朗》) es una serie china de 2026. Los protagonistas son Sun Qian y Jing Boran. La historia está basada en una novela.',
  'Sun Qian es Shang Zhitao, una chica joven que {0} a Pekín para buscar trabajo. Ella {1} en una agencia de publicidad muy famosa.',
  'Jing Boran es Luan Nian, su jefe. Él es un genio, pero {2} palabras muy duras. Shang Zhitao {3} mucho y no {4} nunca.',
  'Poco a poco, los dos {5} juntos y forman un buen equipo. Mis amigas y yo {6} la serie juntas los viernes. ¿Y tú? ¿{7} series de oficina?',
 ], [
  cq(['llega', 'llegan', 'llego', 'llegas'], 'A', 'ella → llega。'),
  cq(['entra', 'entran', 'entro', 'entramos'], 'A', 'entrar en = 进入（公司）；ella → entra。'),
  cq(['usa', 'usan', 'uso', 'usas'], 'A', 'él → usa。'),
  cq(['aprende', 'aprenden', 'aprendo', 'aprendes'], 'A', 'ella -er → aprende。'),
  cq(['abandona', 'abandonan', 'abandono', 'abandonas'], 'A', 'no abandona nunca = 从不放弃。'),
  cq(['trabajan', 'trabaja', 'trabajamos', 'trabajo'], 'A', 'los dos = ellos → trabajan。'),
  cq(['miramos', 'miran', 'miro', 'miráis'], 'A', 'nosotras → miramos。'),
  cq(['Miras', 'Mira', 'Miro', 'Miran'], 'A', 'tú → miras。'),
 ]), [
  PASS('A', '城市写字楼', 'office building city morning', [
   '«Early Spring» (《早春晴朗》) es una de las series chinas más vistas de 2026. Los protagonistas son Sun Qian y Jing Boran.',
   'Shang Zhitao es una chica que llega a Pekín sin experiencia. Entra en una agencia de publicidad muy importante. Su jefe, Luan Nian, es un hombre muy inteligente, pero tiene mal carácter.',
   'Ella trabaja mucho y mejora cada día. La serie habla del trabajo, de los sueños de los jóvenes y del amor.'], [
   rq('¿Cómo es la serie en 2026?', ['Una de las más vistas.', 'Muy aburrida.', 'Solo para niños.', 'Una película.'], 'A', 'una de las series chinas más vistas de 2026。', 'una de las series chinas más vistas de 2026'),
   rq('¿Dónde trabaja Shang Zhitao?', ['En un hospital.', 'En una agencia de publicidad.', 'En una escuela.', 'En un restaurante.'], 'B', 'Entra en una agencia de publicidad。', 'Entra en una agencia de publicidad'),
   rq('¿Cómo es Luan Nian?', ['Inteligente pero con mal carácter.', 'Tímido y simpático.', 'Perezoso.', 'Muy hablador.'], 'A', 'muy inteligente, pero tiene mal carácter。', 'es un hombre muy inteligente, pero tiene mal carácter'),
   rq('¿De qué habla la serie?', ['De deportes.', 'Del trabajo, los sueños y el amor.', 'De historia antigua.', 'De animales.'], 'B', 'habla del trabajo, de los sueños de los jóvenes y del amor。', 'habla del trabajo, de los sueños de los jóvenes y del amor'),
  ]),
  PASS('B', '公司告示', 'office notice board', [
   'Agencia Creativa Luna — Normas para los nuevos empleados:',
   'Llegamos a la oficina a las nueve y terminamos a las seis. Comemos de dos a tres en el comedor del segundo piso.',
   'Los lunes a las diez celebramos una reunión con todo el equipo. Cada viernes presentamos nuestras ideas a los clientes.',
   'Usamos el ordenador solo para el trabajo. ¡Bienvenidos!',
   '<span style="float:right">（虚构公司）</span>'], [
   rq('¿A qué hora empiezan a trabajar?', ['A las ocho.', 'A las nueve.', 'A las diez.', 'A las seis.'], 'B', 'Llegamos a la oficina a las nueve。', 'Llegamos a la oficina a las nueve'),
   rq('¿Dónde comen?', ['En un restaurante.', 'En el comedor del segundo piso.', 'En casa.', 'En la reunión.'], 'B', 'en el comedor del segundo piso。', 'en el comedor del segundo piso'),
   rq('¿Cuándo es la reunión de equipo?', ['Los lunes a las diez.', 'Los viernes.', 'Todos los días.', 'Los domingos.'], 'A', 'Los lunes a las diez celebramos una reunión。', 'Los lunes a las diez celebramos una reunión'),
   rq('¿Qué hacen los viernes?', ['Descansan.', 'Presentan ideas a los clientes.', 'Comen fuera.', 'Limpian la oficina.'], 'B', 'Cada viernes presentamos nuestras ideas a los clientes。', 'presentamos nuestras ideas a los clientes'),
  ]),
 ], ([
  'Mi tía {0} en una agencia de diseño en Barcelona. Por la mañana {1} el correo y toma un café. Luego {2} carteles en el ordenador.',
  'Al mediodía ella y sus compañeros {3} juntos en la oficina. Mi tía también {4} clases de dibujo los martes: ¡es su gran pasión! Los domingos mi familia y yo {5} a su casa.',
 ], ['trabaja', 'lee', 'diseña', 'comen', 'enseña', 'viajamos']),
 E('请写一篇短文,介绍一位家人或你喜欢的剧中人物的工作和日常,内容包括:<br>(1) 他/她做什么工作、在哪里工作;<br>(2) 他/她每天做什么(至少四件事);<br>(3) 你对他/她的看法。<br>请使用 -ar、-er、-ir 规则动词。', 'Su trabajo y su día', '(tu nombre)'),
 [PT('一般现在时：规则动词', '1–10、11–18、27–32', '-ar: -o, -as, -a, -amos, -áis, -an；-er: -o, -es, -e, -emos, -éis, -en；-ir: -o, -es, -e, -imos, -ís, -en。', ['ustedes 用第三人称复数：trabajan']),
  PT('复数主语', '16', 'los dos, mi madre y yo 等复数主语：动词用复数（trabajan, miramos）。'),
  PT('钟点与日程', '23–26', 'a las nueve；de dos a tres；los lunes a las diez。')],
 [['la agencia de publicidad', 'n.f.', '广告公司', 'Trabaja en una agencia de publicidad.'], ['el jefe / la jefa', 'n.', '上司', 'Su jefe es muy serio.'], ['el genio', 'n.m.', '天才', 'Es un genio.'], ['duro, -a', 'adj.', '严厉的；硬的', 'Usa palabras duras.'], ['abandonar', 'v.', '放弃', 'No abandona nunca.'], ['la experiencia', 'n.f.', '经验', 'Llega sin experiencia.'], ['el carácter', 'n.m.', '性格，脾气', 'Tiene mal carácter.'], ['mejorar', 'v.', '进步，改善', 'Mejora cada día.'], ['el empleado', 'n.m.', '员工', 'Normas para los empleados.'], ['la reunión', 'n.f.', '会议', 'Celebramos una reunión.'], ['el cliente', 'n.m.', '客户', 'Presentamos ideas a los clientes.'], ['el cartel', 'n.m.', '海报', 'Diseña carteles.']])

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
