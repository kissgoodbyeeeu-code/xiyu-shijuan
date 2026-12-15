from a1h import *

# ---------- A1-04 男团：BTS 的一天 ----------
A1('a1-04', 4, 'BTS 成员的一天', '男团', '反身动词与日常作息', ['a1-12', 'a1-07', 'a1-08'], [
  mc('Yo ___ a las siete de la mañana.', ['me levanto', 'te levantas', 'se levanta', 'levanto'], 'A', 'yo → me levanto。'),
  mc('Los chicos ___ muy tarde después del concierto.', ['se acuestan', 'se acuesta', 'nos acostamos', 'acuestan'], 'A', 'ellos → se acuestan（o→ue）。'),
  mc('¿A qué hora ___ tú?', ['te duchas', 'me ducho', 'se ducha', 'duchas'], 'A', 'tú → te duchas。'),
  mc('Nosotros ___ en el gimnasio por la mañana.', ['entrenamos', 'entrenan', 'entreno', 'entrenas'], 'A', 'nosotros → -amos。'),
  mc('Jungkook ___ mucho deporte.', ['hace', 'haces', 'hago', 'hacen'], 'A', 'hacer 第三人称 hace。'),
  mc('¿Cómo ___ llamas?', ['te', 'se', 'me', 'tu'], 'A', 'tú → te llamas。'),
  mc('Primero desayuno y ___ voy al instituto.', ['después', 'antes', 'nunca', 'ya'], 'A', '先……然后……：primero … después。'),
  mc('Mi madre ___ a las seis.', ['se despierta', 'me despierto', 'despierta', 'se despiertan'], 'A', 'despertarse e→ie，ella → se despierta。'),
  mc('Los ensayos ___ cuatro horas.', ['duran', 'dura', 'duramos', 'duro'], 'A', 'los ensayos 复数 → duran。'),
  mc('Por la noche yo ___ los dientes.', ['me lavo', 'se lava', 'lavo me', 'me lava'], 'A', 'lavarse los dientes = 刷牙。'),
 ], ([
  'Este es un día normal de un idol imaginario de K-pop. Se {0} a las siete de la mañana y desayuna arroz y fruta. Después {1} al gimnasio con los otros miembros.',
  'A las diez empiezan los ensayos de baile. Los chicos bailan mucho y {2} muy cansados. A las dos comen juntos en la agencia.',
  'Por la tarde graban música en el estudio. A veces {3} entrevistas o programas de televisión. Cenan a las nueve y luego {4} un rato con los fans por internet. Después se {5} y se lavan los dientes. Normalmente se {6} a la una. ¡Es un día muy {7}!',
 ], [
  cq(['levanta', 'levantan', 'levanto', 'levantas'], 'A', 'se levanta，主语单数。'),
  cq(['va', 'van', 'voy', 'vas'], 'A', 'ir 第三人称单数 va。'),
  cq(['terminan', 'termina', 'termino', 'terminas'], 'A', 'los chicos → terminan。'),
  cq(['hacen', 'hace', 'hago', 'haces'], 'A', 'ellos → hacen。'),
  cq(['hablan', 'habla', 'hablo', 'hablas'], 'A', 'ellos → hablan。'),
  cq(['duchan', 'ducha', 'ducho', 'duchas'], 'A', 'se duchan。'),
  cq(['acuestan', 'acosta', 'acuesto', 'acostan'], 'A', 'acostarse o→ue：se acuestan。'),
  cq(['largo', 'larga', 'largos', 'largas'], 'A', 'día 阳性 → largo。'),
 ]), [
  PASS('A', '练习室', 'kpop practice room mirror', [
   'BTS es un grupo de siete chicos: RM, Jin, Suga, j-hope, Jimin, V y Jungkook. Debutan en 2013 con la agencia Big Hit.',
   'Jungkook es el miembro más joven. Le gusta mucho el deporte y también dibujar. RM es el líder y habla inglés muy bien.',
   'En marzo de 2026 el grupo saca un nuevo álbum, «ARIRANG». Sus fans se llaman ARMY.'], [
   rq('¿Cuántos miembros tiene BTS?', ['Cinco.', 'Seis.', 'Siete.', 'Ocho.'], 'C', 'siete chicos。', 'siete chicos'),
   rq('¿Quién es el más joven?', ['RM.', 'Jin.', 'Jungkook.', 'V.'], 'C', 'Jungkook es el miembro más joven。', 'Jungkook es el miembro más joven'),
   rq('¿Quién es el líder?', ['Suga.', 'RM.', 'Jimin.', 'j-hope.'], 'B', 'RM es el líder。', 'RM es el líder'),
   rq('¿Cómo se llaman sus fans?', ['BLINK.', 'ARMY.', 'MIDZY.', 'FEARNOT.'], 'B', 'Sus fans se llaman ARMY。', 'Sus fans se llaman ARMY'),
  ]),
  PASS('B', '学生的一天', 'student morning routine', [
   'Me llamo Tomás y tengo catorce años. De lunes a viernes me despierto a las siete. Me ducho, me visto y desayuno leche con galletas.',
   'Voy al instituto en bicicleta. Las clases empiezan a las ocho y media y terminan a las dos y media. Como en casa con mi madre.',
   'Por la tarde hago los deberes y escucho música. Los martes y los jueves voy a clase de baile. Me acuesto a las diez y media.',
   '<span style="float:right">（虚构人物）</span>'], [
   rq('¿Qué desayuna Tomás?', ['Pan y café.', 'Leche con galletas.', 'Fruta.', 'Arroz.'], 'B', 'desayuno leche con galletas。', 'desayuno leche con galletas'),
   rq('¿Cómo va al instituto?', ['En autobús.', 'A pie.', 'En bicicleta.', 'En coche.'], 'C', 'Voy al instituto en bicicleta。', 'Voy al instituto en bicicleta'),
   rq('¿A qué hora terminan las clases?', ['A las dos y media.', 'A las ocho y media.', 'A las tres.', 'A la una.'], 'A', 'terminan a las dos y media。', 'terminan a las dos y media'),
   rq('¿Qué hace los martes y los jueves?', ['Va a clase de baile.', 'Juega al fútbol.', 'Va al cine.', 'Estudia inglés.'], 'A', 'Los martes y los jueves voy a clase de baile。', 'voy a clase de baile'),
  ]),
 ], ([
  'Mi hermana mayor se {0} Elena. Todas las mañanas se {1} a las seis y media porque trabaja lejos.',
  'Primero se ducha y luego se {2} el pelo. {3} un café y sale de casa a las siete. Vuelve por la noche, {4} con nosotros y se {5} muy pronto.',
 ], ['llama', 'levanta', 'seca', 'Toma', 'cena', 'acuesta']),
 E('请写一篇短文,介绍你平时的一天,内容包括:<br>(1) 几点起床、早上做什么;<br>(2) 上学或白天的活动;<br>(3) 晚上做什么、几点睡觉。<br>请至少使用四个反身动词(levantarse, ducharse, acostarse…)。', 'Mi día', '(tu nombre)'),
 [PT('反身动词', '1、2、3、6、8、10、11、16、17、25、26、27、30', 'me levanto, te duchas, se acuesta, nos lavamos…：代词随主语变。', ['acostarse o→ue，despertarse e→ie，vestirse e→i']),
  PT('现在时规则与不规则', '4、5、9、12–15', 'hace, va, van, hacen：常用不规则动词。'),
  PT('表示顺序的词', '7、26', 'primero, después, luego, por la tarde, por la noche。'),
  PT('钟点', '21–24', 'a las siete, a las dos y media, a la una。')],
 [['levantarse', 'v.', '起床', 'Me levanto a las siete.'], ['ducharse', 'v.', '洗澡', 'Se ducha por la mañana.'], ['vestirse', 'v.', '穿衣服', 'Me visto rápido.'], ['acostarse', 'v.', '睡觉，上床', 'Se acuestan a la una.'], ['lavarse los dientes', '短语', '刷牙', 'Me lavo los dientes.'], ['desayunar', 'v.', '吃早饭', 'Desayuno fruta.'], ['el gimnasio', 'n.m.', '健身房', 'Van al gimnasio.'], ['el ensayo', 'n.m.', '排练', 'Los ensayos duran cuatro horas.'], ['grabar', 'v.', '录制', 'Graban música.'], ['la entrevista', 'n.f.', '采访', 'Hacen entrevistas.'], ['los deberes', 'n.m.pl.', '作业', 'Hago los deberes.'], ['dibujar', 'v.', '画画', 'Le gusta dibujar.']])

# ---------- A1-05 国剧：难哄 ----------
A1('a1-05', 5, '《难哄》特辑', '国剧', 'ser 与 estar 入门', ['a1-06', 'a1-05', 'a1-04'], [
  mc('Mi prima Ana ___ una chica alegre.', ['es', 'está', 'hay', 'son'], 'A', '性格用 ser。'),
  mc('Hoy Ana ___ triste.', ['es', 'está', 'hay', 'son'], 'B', '暂时的心情用 estar。'),
  mc('La universidad ___ en una ciudad grande.', ['es', 'está', 'hay', 'son'], 'B', '位置用 estar。'),
  mc('En la serie ___ muchos personajes.', ['están', 'son', 'hay', 'es'], 'C', '引出“有很多人物”用 hay。'),
  mc('Bai Jingting ___ actor.', ['es', 'está', 'hay', 'soy'], 'A', '职业用 ser。'),
  mc('Mis padres ___ en casa ahora.', ['son', 'están', 'hay', 'es'], 'B', '位置用 estar。'),
  mc('¿Qué hora ___?', ['es', 'está', 'hay', 'son'], 'A', '问时间：¿Qué hora es?'),
  mc('Estoy muy ___ porque tengo un examen.', ['nerviosa', 'nervioso es', 'nerviosas', 'nervios'], 'A', '女生说：estoy nerviosa。'),
  mc('El café ___ muy caliente. ¡Cuidado!', ['es', 'está', 'hay', 'son'], 'B', '此刻很烫：estar caliente。'),
  mc('Ana y yo ___ amigas.', ['somos', 'estamos', 'hay', 'son'], 'A', '关系用 ser，nosotras → somos。'),
 ], ([
  '«难哄» (The First Frost) {0} una serie china de 2025. Los protagonistas son Bai Jingting y Zhang Ruonan. La historia {1} romántica y también un poco triste.',
  'La protagonista, Wen Yifan, {2} una chica tranquila y trabajadora. El protagonista, Sang Yan, es inteligente y un poco orgulloso. Ellos {3} compañeros de instituto, pero luego no se ven durante muchos años.',
  'En la serie {4} muchas escenas en la ciudad. Mi escena favorita {5} en un restaurante pequeño. Cuando veo la serie, {6} muy contenta. Mi hermana dice que Bai Jingting es muy {7}.',
 ], [
  cq(['es', 'está', 'hay', 'son'], 'A', '身份：es una serie。'),
  cq(['es', 'está', 'hay', 'son'], 'A', '性质：es romántica。'),
  cq(['es', 'está', 'hay', 'son'], 'A', '性格：es tranquila。'),
  cq(['son', 'están', 'hay', 'es'], 'A', '关系：son compañeros。'),
  cq(['hay', 'están', 'son', 'es'], 'A', '引出“有很多场景”：hay。'),
  cq(['está', 'es', 'hay', 'son'], 'A', '场景发生地点（位置）：está en un restaurante。'),
  cq(['estoy', 'soy', 'hay', 'es'], 'A', '心情：estoy contenta。'),
  cq(['guapo', 'guapa', 'guapos', 'guapas'], 'A', '形容男生：guapo。'),
 ]), [
  PASS('A', '剧集海报', 'The First Frost Bai Jingting Zhang Ruonan', [
   '«The First Frost» (《难哄》) es una serie china romántica. Se estrena en 2025 y es muy popular en internet: sus vídeos cortos tienen miles de millones de visitas.',
   'Los protagonistas son Bai Jingting y Zhang Ruonan. Ella interpreta a Wen Yifan y él, a Sang Yan. Son compañeros de clase en el instituto y se encuentran otra vez años después.',
   'La serie está basada en una novela muy famosa.'], [
   rq('¿De qué año es la serie?', ['2023.', '2024.', '2025.', '2026.'], 'C', 'Se estrena en 2025。', 'Se estrena en 2025'),
   rq('¿A quién interpreta Zhang Ruonan?', ['A Sang Yan.', 'A Wen Yifan.', 'A una profesora.', 'A la madre.'], 'B', 'Ella interpreta a Wen Yifan。', 'Ella interpreta a Wen Yifan'),
   rq('¿Dónde se conocen los protagonistas?', ['En el trabajo.', 'En el instituto.', 'En un restaurante.', 'En un viaje.'], 'B', 'Son compañeros de clase en el instituto。', 'Son compañeros de clase en el instituto'),
   rq('¿En qué está basada la serie?', ['En una película.', 'En una novela.', 'En una canción.', 'En un videojuego.'], 'B', 'está basada en una novela muy famosa。', 'está basada en una novela'),
  ]),
  PASS('B', '房间照片', 'bedroom desk poster', [
   'Mi habitación es pequeña, pero es muy bonita. Está en el segundo piso de la casa. Hay una cama, una mesa y una silla.',
   'En la pared hay un póster de mi serie favorita. La mesa está al lado de la ventana. Encima de la mesa están mi ordenador y mis libros.',
   'Hoy estoy un poco cansada porque estudio mucho, pero en mi habitación siempre estoy tranquila.',
   '<span style="float:right">（虚构人物）</span>'], [
   rq('¿Cómo es la habitación?', ['Grande y fea.', 'Pequeña pero bonita.', 'Muy oscura.', 'Muy grande.'], 'B', 'es pequeña, pero es muy bonita。', 'es pequeña, pero es muy bonita'),
   rq('¿Qué hay en la pared?', ['Una ventana.', 'Un póster.', 'Una foto de familia.', 'Un reloj.'], 'B', 'En la pared hay un póster。', 'En la pared hay un póster'),
   rq('¿Dónde está la mesa?', ['Al lado de la ventana.', 'Al lado de la puerta.', 'Debajo de la cama.', 'En la cocina.'], 'A', 'La mesa está al lado de la ventana。', 'La mesa está al lado de la ventana'),
   rq('¿Cómo está hoy la chica?', ['Enfadada.', 'Un poco cansada.', 'Enferma.', 'Muy contenta.'], 'B', 'Hoy estoy un poco cansada。', 'Hoy estoy un poco cansada'),
  ]),
 ], ([
  'Mi casa {0} en el centro de la ciudad. {1} un piso con tres habitaciones. En el salón {2} un sofá grande y una tele.',
  'Mi madre es profesora y mi padre es médico. Hoy mi padre {3} en el hospital y mi madre está en casa. Ella está {4} porque tiene muchos exámenes para corregir. Yo estoy {5} porque mañana es sábado.',
 ], ['está', 'Es', 'hay', 'está', 'cansada', 'contenta']),
 E('请写一篇短文,介绍你的家或房间,内容包括:<br>(1) 它在哪里、是什么样的;<br>(2) 里面有什么、东西放在哪里;<br>(3) 你在里面的心情。<br>请正确使用 ser、estar 和 hay。', 'Mi casa', '(tu nombre)'),
 [PT('ser vs estar', '1、2、3、5、6、7、9、10、11–18、25–30', 'ser：身份、性格、职业、关系、时间；estar：位置、心情、暂时状态。'),
  PT('hay', '4、15、27', '“有”：hay + un/una/数字/mucho + 名词。'),
  PT('位置表达', '22、23', 'al lado de, encima de, debajo de, en la pared。')],
 [['romántico, -a', 'adj.', '浪漫的', 'Es una serie romántica.'], ['triste', 'adj.', '难过的', 'Hoy está triste.'], ['tranquilo, -a', 'adj.', '安静的，平静的', 'Es una chica tranquila.'], ['trabajador, -a', 'adj.', '勤奋的', 'Es muy trabajadora.'], ['orgulloso, -a', 'adj.', '骄傲的', 'Es un poco orgulloso.'], ['el / la compañero, -a', 'n.', '同学，同事', 'Son compañeros de clase.'], ['la escena', 'n.f.', '场景', 'Mi escena favorita.'], ['la novela', 'n.f.', '小说', 'Está basada en una novela.'], ['la pared', 'n.f.', '墙', 'Hay un póster en la pared.'], ['al lado de', '短语', '在……旁边', 'Está al lado de la ventana.'], ['encima de', '短语', '在……上面', 'Encima de la mesa.'], ['el piso', 'n.m.', '楼层；公寓', 'Está en el segundo piso.']])
