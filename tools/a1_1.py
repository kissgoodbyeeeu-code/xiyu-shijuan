from pb import *

def A1(id, no, title, theme, focus, units, mcs, cloze, reads, voc, essay, pts, vocab):
    save(id, 'A1', no, title, theme, focus, units, [MC(mcs, 2), CLOZE(cloze[0], cloze[1], 2), READ(reads, 4), VOC(voc[0], voc[1], 2), essay], pts, vocab, minutes=50)

def E(prompt, opening, closing): return ESSAY(prompt + '<br>注意:(1) 词数 50 左右,开头和结尾已给出,不计入总词数;<br>(2) 使用一般现在时。', opening, closing, 20, 50)

# ---------- A1-01 女团：MEOVV ----------
A1('a1-01', 1, 'MEOVV 特辑', '女团', 'ser、名词的性数与冠词', ['a1-04', 'a1-02', 'a1-03'], [
  mc('MEOVV ___ un grupo de chicas.', ['es', 'son', 'está', 'soy'], 'A', '主语 MEOVV 单数，ser → es。'),
  mc('Las chicas ___ de Corea.', ['es', 'son', 'somos', 'eres'], 'B', '主语复数，ser → son。'),
  mc('Yo ___ fan de MEOVV.', ['es', 'soy', 'eres', 'son'], 'B', 'yo → soy。'),
  mc('___ canción «MEOW» es muy bonita.', ['El', 'La', 'Los', 'Un'], 'B', 'canción 阴性单数 → la。'),
  mc('Tengo ___ álbum de MEOVV.', ['una', 'un', 'unos', 'la'], 'B', 'álbum 阳性单数 → un。'),
  mc('Las chicas son muy ___.', ['guapo', 'guapas', 'guapos', 'guapa'], 'B', '形容词与 las chicas 一致：guapas。'),
  mc('—¿De dónde ___ tú? —Soy de China.', ['es', 'eres', 'soy', 'son'], 'B', 'tú → eres。'),
  mc('El grupo tiene cinco ___.', ['miembro', 'miembros', 'miembras', 'miembroes'], 'B', '复数：miembros。'),
  mc('Mi amiga y yo ___ estudiantes.', ['somos', 'son', 'sois', 'es'], 'A', 'mi amiga y yo = nosotras → somos。'),
  mc('—¿Cómo se llama la canción? —Se llama «MEOW». Es ___ canción nueva.', ['un', 'una', 'el', 'los'], 'B', 'canción 阴性 → una。'),
 ], ([
  'MEOVV {0} un grupo de chicas de Corea del Sur. El grupo {1} de la agencia THEBLACKLABEL. Tiene cinco miembros: Sooin, Gawon, Anna, Narin y Ella.',
  'La primera canción del grupo se llama «MEOW». Es {2} canción muy divertida. En el vídeo, las chicas llevan ropa {3} y bailan mucho.',
  'Yo {4} Lucía y soy fan de MEOVV. Mi canción favorita es «MEOW». Mi amiga Carmen también es fan. Nosotras {5} estudiantes y tenemos catorce años. {6} chicas de MEOVV son nuestras {7} favoritas.',
 ], [
  cq(['es', 'son', 'está', 'hay'], 'A', '身份用 ser，单数。'),
  cq(['es', 'está', 'son', 'hay'], 'A', 'ser de + 公司。'),
  cq(['una', 'un', 'la', 'unas'], 'A', 'canción 阴性单数，不定冠词 una。'),
  cq(['negra', 'negro', 'negras', 'negros'], 'A', 'ropa 阴性单数 → negra。'),
  cq(['me llamo', 'se llama', 'llamo', 'me llama'], 'A', '我叫：me llamo。'),
  cq(['somos', 'son', 'sois', 'es'], 'A', 'nosotras → somos。'),
  cq(['Las', 'Los', 'La', 'Unas'], 'A', 'chicas 阴性复数 → las。'),
  cq(['cantantes', 'cantante', 'cantantas', 'cantantos'], 'A', 'cantante 以 -e 结尾，复数加 -s。'),
 ]), [
  PASS('A', '团体照片', 'MEOVV group photo', [
   'MEOVV es un grupo de K-pop. Debuta en septiembre de 2024 con la canción «MEOW». Es un grupo de la agencia THEBLACKLABEL.',
   'El grupo tiene cinco miembros. Son jóvenes y bailan muy bien. El nombre del grupo es especial: viene de «meow», el sonido de los gatos.',
   'Muchos fans dicen que el estilo del grupo es fuerte y elegante.'], [
   rq('¿Cuántos miembros tiene MEOVV?', ['Tres.', 'Cuatro.', 'Cinco.', 'Siete.'], 'C', 'El grupo tiene cinco miembros。', 'El grupo tiene cinco miembros'),
   rq('¿Cuál es su primera canción?', ['«Magnetic».', '«MEOW».', '«Golden».', '«APT.».'], 'B', 'con la canción «MEOW»。', 'con la canción «MEOW»'),
   rq('¿De dónde viene el nombre del grupo?', ['Del sonido de los gatos.', 'De una ciudad.', 'De un color.', 'De una comida.'], 'A', 'el sonido de los gatos。', 'el sonido de los gatos'),
   rq('¿Cómo es el estilo del grupo, según los fans?', ['Triste y lento.', 'Fuerte y elegante.', 'Infantil.', 'Aburrido.'], 'B', 'el estilo del grupo es fuerte y elegante。', 'fuerte y elegante'),
  ]),
  PASS('B', '个人资料卡', 'student profile card', [
   'Hola. Me llamo Lin Yue y soy china. Tengo quince años y vivo en Pekín con mis padres y mi hermano pequeño.',
   'Soy estudiante de un instituto. Mis asignaturas favoritas son el español y la música. Mi grupo favorito es MEOVV y mi canción favorita es «MEOW».',
   'Mi hermano tiene diez años. Él no es fan del K-pop: su pasión es el fútbol.',
   '<span style="float:right">（虚构人物）</span>'], [
   rq('¿De dónde es Lin Yue?', ['De España.', 'De China.', 'De Corea.', 'De Japón.'], 'B', 'soy china。', 'soy china'),
   rq('¿Cuántos años tiene?', ['Diez.', 'Catorce.', 'Quince.', 'Dieciséis.'], 'C', 'Tengo quince años。', 'Tengo quince años'),
   rq('¿Cuáles son sus asignaturas favoritas?', ['El español y la música.', 'Las matemáticas.', 'La historia.', 'El inglés y el arte.'], 'A', 'el español y la música。', 'el español y la música'),
   rq('¿Qué le gusta a su hermano?', ['El K-pop.', 'El fútbol.', 'El baile.', 'Los dramas.'], 'B', 'su pasión es el fútbol。', 'su pasión es el fútbol'),
  ]),
 ], ([
  'Hola, me {0} Paula. Soy {1} y vivo en Sevilla. Tengo trece {2}.',
  'Me gusta mucho la música coreana. Mi grupo {3} es MEOVV. Tengo dos {4} del grupo y un póster en mi {5}.',
 ], ['llamo', 'española', 'años', 'favorito', 'álbumes', 'habitación']),
 E('请用西班牙语写一张自我介绍卡片,内容包括:<br>(1) 姓名、国籍、年龄、住在哪里;<br>(2) 你的家人;<br>(3) 你最喜欢的组合或歌手。', '¡Hola!', '¡Hasta pronto!'),
 [PT('动词 ser', '1、2、3、7、9、11、16', 'soy, eres, es, somos, sois, son：身份、国籍、来源。'),
  PT('名词的性数与冠词', '4、5、8、10、13、17、18、24', 'el/la/los/las、un/una；-e 结尾复数加 -s，辅音结尾加 -es（álbum → álbumes）。'),
  PT('形容词一致', '6、14、26', 'guapas, negra, española：与名词性数一致。'),
  PT('llamarse', '15、25', 'me llamo, te llamas, se llama。')],
 [['el grupo', 'n.m.', '组合', 'MEOVV es un grupo de chicas.'], ['la agencia', 'n.f.', '公司', 'Es de la agencia THEBLACKLABEL.'], ['el miembro', 'n.m.', '成员', 'Tiene cinco miembros.'], ['la canción', 'n.f.', '歌曲', 'Es una canción divertida.'], ['bailar', 'v.', '跳舞', 'Bailan muy bien.'], ['la ropa', 'n.f.', '衣服', 'Llevan ropa negra.'], ['el sonido', 'n.m.', '声音', 'El sonido de los gatos.'], ['el gato', 'n.m.', '猫', 'Me gustan los gatos.'], ['la asignatura', 'n.f.', '科目', 'Mi asignatura favorita es la música.'], ['el instituto', 'n.m.', '中学', 'Soy estudiante de un instituto.'], ['el hermano pequeño', 'n.m.', '弟弟', 'Vivo con mi hermano pequeño.'], ['la pasión', 'n.f.', '热爱', 'Su pasión es el fútbol.']])

# ---------- A1-02 动画：KPop Demon Hunters ----------
A1('a1-02', 2, '《KPop 猎魔女团》特辑', '韩剧', '一般现在时：规则动词', ['a1-07', 'a1-02', 'a1-09'], [
  mc('Las chicas ___ muy bien.', ['canta', 'cantan', 'cantamos', 'canto'], 'B', 'ellas → cantan。'),
  mc('Yo ___ la película con mi hermano.', ['miro', 'mira', 'miras', 'miran'], 'A', 'yo → -o。'),
  mc('¿Tú ___ la canción «Golden»?', ['escucho', 'escuchas', 'escucha', 'escuchan'], 'B', 'tú → -as。'),
  mc('Nosotros ___ en Madrid.', ['vivimos', 'viven', 'vivo', 'vivís'], 'A', 'nosotros → -imos。'),
  mc('Rumi ___ con sus amigas.', ['baila', 'bailas', 'bailo', 'bailan'], 'A', 'ella → -a。'),
  mc('Mis padres ___ pizza los viernes.', ['comen', 'come', 'comemos', 'como'], 'A', 'ellos → -en。'),
  mc('¿Vosotras ___ español en clase?', ['habláis', 'hablan', 'hablamos', 'hablas'], 'A', 'vosotras → -áis。'),
  mc('La película ___ en Netflix.', ['está', 'es', 'hay', 'son'], 'A', '位置/在哪里能看：está en Netflix。'),
  mc('Mi hermana ___ cartas a sus amigas.', ['escribe', 'escribes', 'escriben', 'escribo'], 'A', 'ella → -e。'),
  mc('—¿Te gusta la película? —Sí, me ___ mucho.', ['gusta', 'gustan', 'gusto', 'gustas'], 'A', 'la película 单数 → gusta。'),
 ], ([
  '«KPop Demon Hunters» es una película de animación de Netflix. {0} de 2025. En la película, tres chicas, Rumi, Mira y Zoey, {1} en un grupo de K-pop que se llama HUNTR/X.',
  'Pero las chicas tienen un secreto: de día cantan y por la noche {2} contra demonios. Sus canciones son muy importantes, porque su música {3} a las personas.',
  'Mi hermana y yo {4} la película muchas veces. Ella {5} todas las canciones y yo bailo en el salón. Nuestra canción favorita {6} «Golden». ¡Es muy {7}!',
 ], [
  cq(['Es', 'Está', 'Son', 'Hay'], 'A', '身份/年份：Es de 2025。'),
  cq(['cantan', 'canta', 'cantamos', 'cantas'], 'A', 'tres chicas → cantan。'),
  cq(['luchan', 'lucha', 'luchamos', 'luchas'], 'A', 'las chicas → luchan。'),
  cq(['protege', 'proteges', 'protegen', 'protejo'], 'A', 'su música 单数 → protege。'),
  cq(['vemos', 'ven', 'veo', 'ves'], 'A', 'mi hermana y yo = nosotras → vemos。'),
  cq(['canta', 'cantan', 'canto', 'cantas'], 'A', 'ella → canta。'),
  cq(['es', 'son', 'está', 'eres'], 'A', 'ser 单数。'),
  cq(['bonita', 'bonito', 'bonitas', 'bonitos'], 'A', 'canción 阴性 → bonita。'),
 ]), [
  PASS('A', '动画电影海报', 'KPop Demon Hunters Netflix', [
   '«KPop Demon Hunters» es una película de animación de 2025. Está en Netflix y es muy popular en todo el mundo.',
   'Las protagonistas son tres chicas de un grupo de K-pop: Rumi, Mira y Zoey. En la película hay también un grupo de chicos, los Saja Boys. Pero ellos no son chicos normales: son demonios.',
   'La canción «Golden» es un gran éxito. Llega al número uno en la lista Billboard Hot 100 de Estados Unidos.'], [
   rq('¿Qué tipo de película es?', ['De animación.', 'De terror.', 'Un documental.', 'Una película antigua.'], 'A', 'una película de animación。', 'una película de animación'),
   rq('¿Cuántas chicas hay en el grupo?', ['Dos.', 'Tres.', 'Cuatro.', 'Cinco.'], 'B', 'tres chicas。', 'tres chicas'),
   rq('¿Qué son los Saja Boys en realidad?', ['Bailarines.', 'Demonios.', 'Profesores.', 'Fans.'], 'B', 'son demonios。', 'son demonios'),
   rq('¿Qué consigue la canción «Golden»?', ['Llega al número uno en Billboard.', 'Gana un Óscar.', 'Es la canción más larga.', 'Está en español.'], 'A', 'Llega al número uno en la lista Billboard Hot 100。', 'Llega al número uno'),
  ]),
  PASS('B', '电影院告示', 'cinema schedule board', [
   'Cine Sol: sesión especial de «KPop Demon Hunters» para cantar.',
   'Día: sábado. Hora: 18:00. Precio: 6 euros. Para niños menores de 12 años: 4 euros.',
   'En esta sesión las letras de las canciones aparecen en la pantalla. ¡Todo el público canta! Puedes llevar ropa de tu personaje favorito. No está permitido comer en la sala.'], [
   rq('¿A qué hora es la sesión?', ['A las 12:00.', 'A las 16:00.', 'A las 18:00.', 'A las 20:00.'], 'C', 'Hora: 18:00。', 'Hora: 18:00'),
   rq('¿Cuánto paga un niño de 10 años?', ['2 euros.', '4 euros.', '6 euros.', '8 euros.'], 'B', 'menores de 12 años: 4 euros。', 'menores de 12 años: 4 euros'),
   rq('¿Qué aparece en la pantalla?', ['Las letras de las canciones.', 'Anuncios.', 'Fotos de fans.', 'El precio.'], 'A', 'las letras de las canciones aparecen en la pantalla。', 'las letras de las canciones aparecen en la pantalla'),
   rq('¿Qué NO puedes hacer?', ['Cantar.', 'Llevar ropa de personaje.', 'Comer en la sala.', 'Ir con amigos.'], 'C', 'No está permitido comer en la sala。', 'No está permitido comer en la sala'),
  ]),
 ], ([
  'Los sábados mi familia y yo {0} una película en casa. Mi padre {1} palomitas y mi madre prepara zumo.',
  'Mi hermano pequeño {2} los dibujos animados. Yo {3} las películas musicales porque me gusta {4}. Después de la película, todos {5} en la cocina juntos.',
 ], ['vemos', 'compra', 'prefiere', 'prefiero', 'cantar', 'cenamos']),
 E('请写一篇短文,介绍你最喜欢的一部电影或动画,内容包括:<br>(1) 名字、类型;<br>(2) 主角是谁、做什么;<br>(3) 你为什么喜欢它,和谁一起看。', 'Mi película favorita', '(tu nombre)'),
 [PT('一般现在时：规则动词', '1–7、9、11–16、25–30', '-ar: -o, -as, -a, -amos, -áis, -an；-er: -o, -es, -e, -emos, -éis, -en；-ir: -o, -es, -e, -imos, -ís, -en。'),
  PT('gustar', '10、29', 'me gusta + 单数或原形：me gusta cantar。'),
  PT('es / está', '8、11、17', '电影的年份、身份用 ser；在哪个平台能看用 estar。'),
  PT('阅读：告示', '21–24', '看清时间、价格、禁止事项（no está permitido）。')],
 [['la película', 'n.f.', '电影', 'Es una película de animación.'], ['la animación', 'n.f.', '动画', 'Me gusta la animación.'], ['el demonio', 'n.m.', '恶魔', 'Luchan contra demonios.'], ['luchar', 'v.', '战斗', 'Por la noche luchan.'], ['proteger', 'v.', '保护', 'Su música protege a las personas.'], ['el secreto', 'n.m.', '秘密', 'Tienen un secreto.'], ['el éxito', 'n.m.', '成功，热门', 'Es un gran éxito.'], ['la sesión', 'n.f.', '场次', 'Hay una sesión especial.'], ['la pantalla', 'n.f.', '屏幕', 'Las letras aparecen en la pantalla.'], ['las palomitas', 'n.f.pl.', '爆米花', 'Mi padre compra palomitas.'], ['el zumo', 'n.m.', '果汁', 'Mi madre prepara zumo.'], ['los dibujos animados', 'n.m.pl.', '动画片', 'Mi hermano prefiere los dibujos animados.']])

# ---------- A1-03 女团成员：Rosé ----------
A1('a1-03', 3, 'Rosé 与《APT.》特辑', '女团', 'gustar 类动词', ['a1-09', 'a1-07', 'a1-03'], [
  mc('Me ___ la canción «APT.».', ['gusta', 'gustan', 'gusto', 'gustas'], 'A', 'la canción 单数 → gusta。'),
  mc('A mi hermano le ___ los videojuegos.', ['gusta', 'gustan', 'gustamos', 'gustas'], 'B', 'los videojuegos 复数 → gustan。'),
  mc('¿Te ___ bailar?', ['gusta', 'gustan', 'gustas', 'gusto'], 'A', '动词原形当主语 → gusta。'),
  mc('A nosotros ___ encanta el K-pop.', ['nos', 'les', 'me', 'os'], 'A', 'a nosotros → nos。'),
  mc('A Rosé le ___ la guitarra.', ['encanta', 'encantan', 'encanto', 'encantas'], 'A', 'la guitarra 单数。'),
  mc('—Me gusta mucho Rosé. —A mí ___.', ['también', 'tampoco', 'sí también', 'yo también'], 'A', 'gustar 句型里回答“我也是”：a mí también。'),
  mc('A mis amigas ___ gustan las canciones lentas.', ['les', 'le', 'nos', 'me'], 'A', 'a mis amigas → les。'),
  mc('—No me gusta el café. —A mí ___.', ['también', 'tampoco', 'sí', 'no también'], 'B', '否定的“我也不”：a mí tampoco。'),
  mc('Rosé ___ en inglés y en coreano.', ['canta', 'cantan', 'canto', 'cantas'], 'A', 'ella → canta。'),
  mc('¿A ti ___ interesan los idiomas?', ['te', 'le', 'me', 'nos'], 'A', 'a ti → te。'),
 ], ([
  'Rosé es una cantante de BLACKPINK. {0} en Nueva Zelanda, pero vive en Australia de pequeña. Le {1} mucho la música desde niña y toca la guitarra muy bien.',
  'En 2024 canta «APT.» con el cantante estadounidense Bruno Mars. La canción es un éxito enorme. A muchas personas les {2} el ritmo y el baile del vídeo.',
  'A mí me {3} mucho «APT.». La escucho en el autobús y en casa. A mi madre no le {4} el K-pop, pero esta canción sí le gusta. A mi hermano y a mí nos {5} el baile: ¡lo bailamos en la cocina! Mi padre dice: «A mí no me gusta bailar». Y mi madre contesta: «A mí {6}». Pero al final los cuatro bailamos {7}.',
 ], [
  cq(['Nace', 'Nacen', 'Nazco', 'Naces'], 'A', 'nacer 第三人称单数 nace（历史现在时）。'),
  cq(['gusta', 'gustan', 'gusto', 'gustas'], 'A', 'la música 单数。'),
  cq(['encantan', 'encanta', 'encanto', 'encantamos'], 'A', 'el ritmo y el baile 两样东西 → encantan。'),
  cq(['encanta', 'encantan', 'encanto', 'encantas'], 'A', '«APT.» 单数。'),
  cq(['gusta', 'gustan', 'gusto', 'gustas'], 'A', 'el K-pop 单数。'),
  cq(['encanta', 'encantan', 'encantamos', 'encantas'], 'A', 'el baile 单数。'),
  cq(['tampoco', 'también', 'sí', 'nunca'], 'A', '回应否定句“我也不喜欢”。'),
  cq(['juntos', 'junto', 'juntas', 'junta'], 'A', 'los cuatro（有男有女）→ juntos。'),
 ]), [
  PASS('A', '吉他与麦克风', 'guitar microphone music', [
   'Rosé es cantante y miembro de BLACKPINK. Nace en Nueva Zelanda y crece en Australia. Habla coreano e inglés.',
   'En octubre de 2024 sale «APT.», una canción de Rosé con Bruno Mars. El nombre de la canción viene de un juego de beber coreano. La canción tiene mucho éxito en todo el mundo.',
   'A Rosé le gusta mucho la guitarra. En sus conciertos muchas veces canta y toca la guitarra al mismo tiempo.'], [
   rq('¿Dónde nace Rosé?', ['En Corea.', 'En Australia.', 'En Nueva Zelanda.', 'En Estados Unidos.'], 'C', 'Nace en Nueva Zelanda。', 'Nace en Nueva Zelanda'),
   rq('¿Qué idiomas habla?', ['Coreano e inglés.', 'Chino y coreano.', 'Español e inglés.', 'Japonés.'], 'A', 'Habla coreano e inglés。', 'Habla coreano e inglés'),
   rq('¿Con quién canta «APT.»?', ['Con Jennie.', 'Con Bruno Mars.', 'Con Lisa.', 'Sola.'], 'B', 'con Bruno Mars。', 'con Bruno Mars'),
   rq('¿Qué instrumento le gusta a Rosé?', ['El piano.', 'La guitarra.', 'El violín.', 'La batería.'], 'B', 'le gusta mucho la guitarra。', 'le gusta mucho la guitarra'),
  ]),
  PASS('B', '问卷结果', 'class survey chart', [
   'Encuesta de la clase 3.ºB: ¿Qué te gusta hacer en tu tiempo libre?',
   'A doce estudiantes les gusta escuchar música. A ocho les gusta hacer deporte. A cinco les gustan los videojuegos. A tres les encanta leer.',
   'Además, a casi todos les gusta el K-pop. Su canción favorita es «APT.». Solo a dos estudiantes no les gusta nada la música coreana.'], [
   rq('¿Qué es lo que más les gusta a los estudiantes?', ['Hacer deporte.', 'Escuchar música.', 'Leer.', 'Los videojuegos.'], 'B', 'A doce estudiantes les gusta escuchar música。', 'A doce estudiantes les gusta escuchar música'),
   rq('¿A cuántos estudiantes les gustan los videojuegos?', ['Tres.', 'Cinco.', 'Ocho.', 'Doce.'], 'B', 'A cinco les gustan los videojuegos。', 'A cinco les gustan los videojuegos'),
   rq('¿Cuál es la canción favorita de la clase?', ['«Golden».', '«APT.».', '«MEOW».', '«Dynamite».'], 'B', 'Su canción favorita es «APT.»。', 'Su canción favorita es «APT.»'),
   rq('¿A cuántos estudiantes no les gusta la música coreana?', ['A dos.', 'A tres.', 'A cinco.', 'A ninguno.'], 'A', 'Solo a dos estudiantes no les gusta。', 'Solo a dos estudiantes no les gusta'),
  ]),
 ], ([
  'Me llamo Óscar. Me {0} mucho la música, sobre todo el K-pop. A mi hermana le {1} los dramas coreanos.',
  'A mis padres no les {2} el K-pop. Ellos prefieren la música {3}, como el flamenco. Pero a toda la familia nos {4} cantar en el coche. ¡Es muy {5}!',
 ], ['gusta', 'gustan', 'gusta', 'española', 'encanta', 'divertido']),
 E('请写一篇短文,介绍你和家人的爱好,内容包括:<br>(1) 你喜欢和不喜欢什么;<br>(2) 家里其他人喜欢什么;<br>(3) 你们都喜欢的一件事。<br>请至少使用四次 gustar 或 encantar。', 'Mi familia y nuestros gustos', '(tu nombre)'),
 [PT('gustar / encantar', '1–8、10、12–16、25–29', '被喜欢的东西是主语：单数或原形用 gusta，复数用 gustan；人用 me/te/le/nos/os/les。', ['a mí también / a mí tampoco']),
  PT('现在时（历史现在时）', '9、11', '介绍人物经历时可以用现在时：Nace en Nueva Zelanda。'),
  PT('形容词一致', '18、28、30', 'juntos, española, divertido：与名词一致。')],
 [['el / la cantante', 'n.', '歌手', 'Rosé es cantante.'], ['nacer', 'v.', '出生', 'Nace en Nueva Zelanda.'], ['crecer', 'v.', '长大', 'Crece en Australia.'], ['tocar la guitarra', '短语', '弹吉他', 'Toca la guitarra muy bien.'], ['el ritmo', 'n.m.', '节奏', 'Me gusta el ritmo.'], ['el juego', 'n.m.', '游戏', 'Viene de un juego coreano.'], ['al mismo tiempo', '短语', '同时', 'Canta y toca al mismo tiempo.'], ['la encuesta', 'n.f.', '问卷调查', 'Es una encuesta de la clase.'], ['el tiempo libre', 'n.m.', '空闲时间', '¿Qué haces en tu tiempo libre?'], ['hacer deporte', '短语', '做运动', 'Me gusta hacer deporte.'], ['leer', 'v.', '阅读', 'Les encanta leer.'], ['casi', 'adv.', '几乎', 'A casi todos les gusta.']])
