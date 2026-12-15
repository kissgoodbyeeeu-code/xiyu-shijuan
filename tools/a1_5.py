from a1h import *

# ---------- A1-10 国剧：飞到我心上 ----------
A1('a1-10', 10, '《飞到我心上》特辑', '国剧', '形容词的性数一致', ['a1-03', 'a1-02', 'a1-04'], [
  mc('Ruan Sixian es una chica muy ___.', ['valiente', 'valientes', 'valienta', 'valiento'], 'A', '-e 结尾形容词单数阴阳同形。'),
  mc('Los pilotos son muy ___.', ['trabajadores', 'trabajador', 'trabajadora', 'trabajadoras'], 'A', 'los pilotos 阳性复数；-or 结尾加 -es。'),
  mc('Fu Mingyu es un hombre ___.', ['serio', 'seria', 'serios', 'serias'], 'A', 'hombre 阳性单数。'),
  mc('Las azafatas llevan uniformes ___.', ['azules', 'azul', 'azula', 'azulas'], 'A', '辅音结尾复数 +es；修饰 uniformes。'),
  mc('Es una serie ___.', ['romántica', 'romántico', 'románticos', 'románticas'], 'A', 'serie 阴性单数。'),
  mc('El avión es muy ___.', ['grande', 'granda', 'grandes', 'grando'], 'A', '单数 grande。'),
  mc('Es un ___ piloto.', ['buen', 'bueno', 'buena', 'buenos'], 'A', 'bueno 在阳性单数名词前 → buen。'),
  mc('Mis amigas son ___.', ['simpáticas', 'simpático', 'simpáticos', 'simpática'], 'A', '阴性复数。'),
  mc('La protagonista es ___.', ['inteligente', 'inteligentes', 'inteligenta', 'inteligento'], 'A', '-e 结尾单数阴阳同形。'),
  mc('Los actores son ___.', ['chinos', 'chinas', 'china', 'chino'], 'A', 'actores 阳性复数。'),
 ], ([
  '«Blossom through the Cloud» (《飞到我心上》) es una serie {0} de 2026. Los protagonistas son Wei Zheming y Liu Xiening.',
  'Liu Xiening es Ruan Sixian, una azafata muy {1}. Su sueño es ser piloto. Wei Zheming es Fu Mingyu, el vicepresidente de una compañía aérea. Es un hombre {2} y un poco frío.',
  'Ruan Sixian estudia en una escuela de pilotos. Las clases son muy {3}, pero ella es la {4} de su clase.',
  'Me gusta mucho la serie porque los aviones son {5} y las escenas en el cielo son {6}. Mi hermano y yo vemos un episodio cada noche. ¡Estamos muy {7}!',
 ], [
  cq(['china', 'chino', 'chinas', 'chinos'], 'A', 'serie 阴性单数。'),
  cq(['trabajadora', 'trabajador', 'trabajadoras', 'trabajadores'], 'A', 'azafata 阴性单数：-or → -ora。'),
  cq(['serio', 'seria', 'serios', 'serias'], 'A', 'hombre 阳性单数。'),
  cq(['difíciles', 'difícil', 'difícila', 'difíciles de'], 'A', 'clases 复数：difícil → difíciles。'),
  cq(['mejor', 'buena', 'bien', 'más buena'], 'A', '“最好的”：la mejor。'),
  cq(['enormes', 'enorme', 'enormas', 'enormos'], 'A', 'aviones 复数。'),
  cq(['preciosas', 'precioso', 'preciosa', 'preciosos'], 'A', 'escenas 阴性复数。'),
  cq(['enganchados', 'enganchado', 'enganchada', 'enganchadas'], 'A', 'mi hermano y yo（一男一女）→ 阳性复数。'),
 ]), [
  PASS('A', '机场与客机', 'airplane runway pilot', [
   '«Blossom through the Cloud» (《飞到我心上》) es una serie china de 2026. Tiene 24 episodios y se estrena en agosto en Hunan TV y Mango TV.',
   'La protagonista, Ruan Sixian, es azafata, pero quiere ser piloto. Deja su trabajo y estudia en una escuela de vuelo. Tres años después, termina los estudios con la nota más alta de su clase.',
   'La serie es una historia de amor, pero también habla de sueños, de trabajo y de mujeres fuertes.'], [
   rq('¿Cuántos episodios tiene la serie?', ['12.', '24.', '36.', '40.'], 'B', 'Tiene 24 episodios。', 'Tiene 24 episodios'),
   rq('¿Qué quiere ser Ruan Sixian?', ['Azafata.', 'Piloto.', 'Médica.', 'Profesora.'], 'B', 'quiere ser piloto。', 'quiere ser piloto'),
   rq('¿Cuánto tiempo estudia en la escuela de vuelo?', ['Un año.', 'Dos años.', 'Tres años.', 'Cinco años.'], 'C', 'Tres años después, termina los estudios。', 'Tres años después'),
   rq('¿De qué habla también la serie?', ['De deportes.', 'De sueños, trabajo y mujeres fuertes.', 'De comida.', 'De historia antigua.'], 'B', 'habla de sueños, de trabajo y de mujeres fuertes。', 'habla de sueños, de trabajo y de mujeres fuertes'),
  ]),
  PASS('B', '职业介绍卡片', 'jobs icons flight attendant', [
   'Profesiones del aeropuerto:',
   'El piloto: conduce el avión. Tiene que ser tranquilo y responsable. Estudia muchos años.',
   'La azafata o el azafato: ayuda a los pasajeros en el avión. Tiene que ser amable y paciente. Habla dos o tres idiomas.',
   'El controlador aéreo: trabaja en la torre de control. Habla con los pilotos por radio. Tiene que ser muy rápido y atento.'], [
   rq('¿Qué hace el piloto?', ['Ayuda a los pasajeros.', 'Conduce el avión.', 'Trabaja en la torre.', 'Vende billetes.'], 'B', 'conduce el avión。', 'conduce el avión'),
   rq('¿Cómo tiene que ser una azafata?', ['Amable y paciente.', 'Serio y frío.', 'Rápido y nervioso.', 'Alto y fuerte.'], 'A', 'Tiene que ser amable y paciente。', 'Tiene que ser amable y paciente'),
   rq('¿Dónde trabaja el controlador aéreo?', ['En el avión.', 'En la torre de control.', 'En la tienda.', 'En el hotel.'], 'B', 'trabaja en la torre de control。', 'trabaja en la torre de control'),
   rq('¿Cómo habla el controlador con los pilotos?', ['Por radio.', 'Por carta.', 'Por correo.', 'En persona.'], 'A', 'Habla con los pilotos por radio。', 'por radio'),
  ]),
 ], ([
  'Mi tía es piloto. Es {0} y delgada, y tiene el pelo corto y {1}. Es una mujer muy {2}: nunca está nerviosa.',
  'Sus compañeros dicen que es muy {3} y simpática. Ella vuela a ciudades {4} como París y Tokio. Para mí, es una persona {5}. ¡Yo también quiero ser piloto!',
 ], ['alta', 'negro', 'tranquila', 'amable', 'grandes', 'especial']),
 E('请写一篇短文,介绍一个你梦想的职业,内容包括:<br>(1) 这个职业做什么、在哪里工作;<br>(2) 做这份工作需要什么样的性格(至少三个形容词);<br>(3) 你为什么喜欢它。<br>请注意形容词的性数一致。', 'Mi trabajo ideal', '(tu nombre)'),
 [PT('形容词的性数一致', '1–10、11–18、27–32', '-o/-a 四种形式；-e 与辅音结尾只变单复数：azul/azules, difícil/difíciles；-or → -ora, -ores。', ['buen piloto（阳性单数名词前）']),
  PT('混合性别用阳性复数', '18', 'mi hermano y yo → enganchados。'),
  PT('tener que + 原形', '23–26', 'Tiene que ser amable：表示职业要求。')],
 [['la azafata / el azafato', 'n.', '空乘', 'Es azafata.'], ['el / la piloto', 'n.', '飞行员', 'Quiere ser piloto.'], ['el sueño', 'n.m.', '梦想', 'Su sueño es volar.'], ['la compañía aérea', 'n.f.', '航空公司', 'Trabaja en una compañía aérea.'], ['frío, -a', 'adj.', '冷淡的', 'Es un poco frío.'], ['la escuela de vuelo', 'n.f.', '飞行学校', 'Estudia en una escuela de vuelo.'], ['la nota', 'n.f.', '分数', 'Tiene la nota más alta.'], ['el pasajero', 'n.m.', '乘客', 'Ayuda a los pasajeros.'], ['responsable', 'adj.', '负责任的', 'Tiene que ser responsable.'], ['paciente', 'adj.', '有耐心的', 'Es paciente.'], ['volar', 'v.', '飞', 'Vuela a París.'], ['el cielo', 'n.m.', '天空', 'Escenas en el cielo.']])

# ---------- A1-12 国剧：藏海传 ----------
A1('a1-12', 12, '《藏海传》特辑', '国剧', '人称代词与 ser', ['a1-04', 'a1-02', 'a1-03'], [
  mc('Xiao Zhan ___ el protagonista de la serie.', ['es', 'está', 'son', 'eres'], 'A', 'él → es。'),
  mc('—¿___ eres tú? —Soy Cang Hai.', ['Quién', 'Qué', 'Cuál', 'Cómo'], 'A', '问人：quién。'),
  mc('___ somos fans de la serie.', ['Nosotros', 'Ellos', 'Yo', 'Tú'], 'A', 'somos 对应 nosotros。'),
  mc('Xiao Zhan y Zhang Jingyi ___ actores chinos.', ['son', 'es', 'somos', 'sois'], 'A', '两人 = ellos → son。'),
  mc('¿Vosotros ___ de Pekín?', ['sois', 'son', 'somos', 'es'], 'A', 'vosotros → sois。'),
  mc('—¿Usted es el director? —Sí, ___ soy.', ['yo', 'él', 'usted', 'me'], 'A', '回答 Sí, yo soy。'),
  mc('Cang Hai es muy ___.', ['inteligente', 'inteligentes', 'inteligenta', 'listos'], 'A', '形容男主，单数。'),
  mc('Ella ___ Zhang Jingyi.', ['es', 'eres', 'soy', 'son'], 'A', 'ella → es。'),
  mc('Yo ___ estudiante de español.', ['soy', 'es', 'eres', 'estoy'], 'A', 'yo → soy（身份）。'),
  mc('¿___ es usted? —Soy de Shanghái.', ['De dónde', 'Dónde', 'Quién', 'Qué'], 'A', '问来源：¿De dónde es?'),
 ], ([
  '«The Legend of Zang Hai» (《藏海传》) {0} una serie china de 2025. La serie {1} en el canal CCTV-8 y en la plataforma Youku.',
  'El protagonista {2} Cang Hai. Él es hijo de un experto en arquitectura. Cuando {3} niño, su familia sufre una gran tragedia. Diez años después, él vuelve a la capital con otro nombre.',
  'Cang Hai es una persona muy inteligente y {4} mucho de construcción. Los actores principales {5} Xiao Zhan y Zhang Jingyi.',
  'Mi madre y yo {6} grandes fans de la serie. Ella dice: «Xiao Zhan {7} un actor fantástico».',
 ], [
  cq(['es', 'está', 'son', 'hay'], 'A', '身份：es una serie。'),
  cq(['está', 'es', 'hay', 'son'], 'A', '在哪个平台：está en。'),
  cq(['se llama', 'es llama', 'llama', 'se llamas'], 'A', '名字：se llama。'),
  cq(['es', 'está', 'hay', 'son'], 'A', 'cuando es niño（一般现在时讲故事）。'),
  cq(['sabe', 'sabes', 'sé', 'saben'], 'A', 'saber de = 懂；él → sabe。'),
  cq(['son', 'es', 'somos', 'sois'], 'A', 'los actores → son。'),
  cq(['somos', 'son', 'soy', 'sois'], 'A', 'mi madre y yo = nosotras → somos。'),
  cq(['es', 'está', 'eres', 'soy'], 'A', 'Xiao Zhan（él）→ es。'),
 ]), [
  PASS('A', '古风建筑', 'ancient chinese palace architecture', [
   '«The Legend of Zang Hai» (《藏海传》) se estrena el 18 de mayo de 2025 en CCTV-8 y en Youku. Los protagonistas son Xiao Zhan y Zhang Jingyi.',
   'Es una historia original: no está basada en una novela. Pasa en un país imaginario. El protagonista es inteligente, tranquilo y sabe mucho de construcción.',
   'La serie es un gran éxito. Tiene muchos espectadores en la televisión y en internet.'], [
   rq('¿Cuándo se estrena la serie?', ['El 18 de mayo de 2025.', 'En enero de 2026.', 'En octubre de 2025.', 'En agosto de 2024.'], 'A', 'se estrena el 18 de mayo de 2025。', 'se estrena el 18 de mayo de 2025'),
   rq('¿Dónde se puede ver?', ['En Netflix.', 'En CCTV-8 y Youku.', 'En Mango TV.', 'En iQiyi.'], 'B', 'en CCTV-8 y en Youku。', 'en CCTV-8 y en Youku'),
   rq('¿La serie está basada en una novela?', ['Sí.', 'No, es una historia original.', 'Sí, en un cómic.', 'No se dice.'], 'B', 'no está basada en una novela。', 'no está basada en una novela'),
   rq('¿Cómo es el protagonista?', ['Inteligente y tranquilo.', 'Perezoso.', 'Muy nervioso.', 'Divertido y ruidoso.'], 'A', 'es inteligente, tranquilo…', 'es inteligente, tranquilo'),
  ]),
  PASS('B', '学生自我介绍', 'students introduce themselves', [
   'Hola, somos Li Na y Wang Lei. Somos hermanos y somos de Hangzhou, en China. Ahora vivimos en Sevilla porque nuestros padres trabajan aquí.',
   'Li Na tiene quince años. Es alta, simpática y muy habladora. Wang Lei tiene doce años. Es tímido, pero es muy bueno en matemáticas.',
   'Los dos somos fans de las series chinas. ¡Nuestra favorita es «The Legend of Zang Hai»!',
   '<span style="float:right">（虚构人物）</span>'], [
   rq('¿Qué relación hay entre Li Na y Wang Lei?', ['Son amigos.', 'Son hermanos.', 'Son primos.', 'Son compañeros.'], 'B', 'Somos hermanos。', 'Somos hermanos'),
   rq('¿Por qué viven en Sevilla?', ['Porque estudian allí.', 'Porque sus padres trabajan allí.', 'Por vacaciones.', 'Porque les gusta el sol.'], 'B', 'porque nuestros padres trabajan aquí。', 'porque nuestros padres trabajan aquí'),
   rq('¿Cómo es Wang Lei?', ['Hablador.', 'Tímido y bueno en matemáticas.', 'Alto y simpático.', 'Perezoso.'], 'B', 'Es tímido, pero es muy bueno en matemáticas。', 'Es tímido, pero es muy bueno en matemáticas'),
   rq('¿Cuál es su serie favorita?', ['«The Legend of Zang Hai».', '«Squid Game».', '«Love Next Door».', 'No se dice.'], 'A', 'Nuestra favorita es «The Legend of Zang Hai»。', 'Nuestra favorita es «The Legend of Zang Hai»'),
  ]),
 ], ([
  '¡Hola! {0} llamo Pablo y {1} de Valencia. Tengo dieciséis años.',
  'Mi mejor amigo {2} Leo. Él es chino, pero vive en España. {3} compañeros de clase. Leo es muy {4} y siempre me ayuda con los deberes. Nosotros {5} muy diferentes, pero somos buenos amigos.',
 ], ['Me', 'soy', 'se llama', 'Somos', 'amable', 'somos']),
 E('请写一篇短文,介绍你和你最好的朋友,内容包括:<br>(1) 你们叫什么、多大、来自哪里;<br>(2) 你们的性格;<br>(3) 你们都喜欢的一部剧或一个明星。<br>请正确使用人称代词和动词 ser。', 'Mi mejor amigo/a y yo', '(tu nombre)'),
 [PT('动词 ser 的变位', '1、3、4、5、8、9、11、16、17、18', 'soy, eres, es, somos, sois, son：身份、职业、国籍、性格。'),
  PT('人称代词', '3、6、17', 'yo, tú, él/ella/usted, nosotros/as, vosotros/as, ellos/ellas/ustedes；“我妈妈和我” = nosotras。'),
  PT('ser de / estar en', '10、12、20', '来源用 ser de；在哪里播出用 estar en。'),
  PT('llamarse', '13、27', 'me llamo, se llama。')],
 [['la plataforma', 'n.f.', '平台', 'Está en la plataforma Youku.'], ['el canal', 'n.m.', '频道', 'Se emite en el canal CCTV-8.'], ['el experto', 'n.m.', '专家', 'Es experto en arquitectura.'], ['la arquitectura', 'n.f.', '建筑学', 'Sabe de arquitectura.'], ['la capital', 'n.f.', '首都', 'Vuelve a la capital.'], ['el nombre', 'n.m.', '名字', 'Tiene otro nombre.'], ['la construcción', 'n.f.', '建造', 'Sabe mucho de construcción.'], ['original', 'adj.', '原创的', 'Es una historia original.'], ['imaginario, -a', 'adj.', '虚构的', 'Un país imaginario.'], ['el éxito', 'n.m.', '成功', 'Es un gran éxito.'], ['hablador, -a', 'adj.', '健谈的', 'Es muy habladora.'], ['tímido, -a', 'adj.', '害羞的', 'Es tímido.']])

# ---------- A1-13 女团：Jisoo ----------
A1('a1-13', 13, 'Jisoo 与《AMORTAGE》特辑', '女团', 'gustar 类动词', ['a1-09', 'a1-07', 'a1-03'], [
  mc('A Jisoo le ___ actuar.', ['gusta', 'gustan', 'gusto', 'gustas'], 'A', '原形作主语 → gusta。'),
  mc('A mí me ___ las canciones de «AMORTAGE».', ['gustan', 'gusta', 'gusto', 'gustamos'], 'A', 'las canciones 复数 → gustan。'),
  mc('¿A ti ___ gusta el K-pop?', ['te', 'me', 'le', 'tu'], 'A', 'a ti → te。'),
  mc('A nosotros nos ___ mucho los dramas coreanos.', ['encantan', 'encanta', 'encantamos', 'encanto'], 'A', 'los dramas 复数 → encantan。'),
  mc('A mis padres no ___ gusta la música alta.', ['les', 'le', 'los', 'se'], 'A', 'a mis padres → les。'),
  mc('—Me gusta «earthquake». —A mí ___.', ['también', 'tampoco', 'sí', 'no'], 'A', '肯定附和：también。'),
  mc('—No me gustan las películas de zombis. —A mí ___.', ['tampoco', 'también', 'sí', 'no'], 'A', '否定附和：tampoco。'),
  mc('A Rosé y a Jisoo les ___ bailar juntas.', ['gusta', 'gustan', 'gustas', 'gustamos'], 'A', '原形 bailar 作主语 → gusta。'),
  mc('¿Qué te ___ más, cantar o bailar?', ['gusta', 'gustan', 'gustas', 'gusto'], 'A', '原形作主语 → gusta。'),
  mc('A vosotros ___ encanta el chocolate, ¿no?', ['os', 'nos', 'les', 'vos'], 'A', 'a vosotros → os。'),
 ], ([
  'Jisoo es la miembro mayor de BLACKPINK. A ella le {0} cantar, pero también le gusta mucho actuar.',
  'En febrero de 2025 saca su mini álbum «AMORTAGE». La canción principal se llama «earthquake». A muchos fans les {1} el vídeo musical porque es divertido y colorido.',
  'En la misma época, Jisoo es protagonista de la serie «Newtopia», una historia de amor con zombis. A mí no me {2} las películas de miedo, pero esta serie es diferente: ¡me {3} mucho!',
  'A mi amiga Lucía {4} encanta Jisoo. Su canción favorita es «Hugs & Kisses». A mí {5} gusta más «earthquake». A las dos nos {6} hacer el baile de la canción. ¿Y a ti? ¿Qué canción te gusta {7}?',
 ], [
  cq(['encanta', 'encantan', 'encanto', 'encantas'], 'A', '原形 cantar 作主语 → encanta。'),
  cq(['gusta', 'gustan', 'gustas', 'gustamos'], 'A', 'el vídeo 单数 → gusta。'),
  cq(['gustan', 'gusta', 'gusto', 'gustas'], 'A', 'las películas 复数。'),
  cq(['gusta', 'gustan', 'gusto', 'gustamos'], 'A', 'esta serie 单数（主语省略）。'),
  cq(['le', 'la', 'les', 'se'], 'A', 'a Lucía → le。'),
  cq(['me', 'mí', 'yo', 'mi'], 'A', 'a mí me gusta。'),
  cq(['encanta', 'encantan', 'encantamos', 'encanto'], 'A', '原形 hacer 作主语 → encanta。'),
  cq(['más', 'mucho', 'mejor', 'muy'], 'A', '“更喜欢”：te gusta más。'),
 ]), [
  PASS('A', '迷你专辑风格插画', 'mini album purple vinyl', [
   'Jisoo, de BLACKPINK, saca su mini álbum «AMORTAGE» el 14 de febrero de 2025, el día de San Valentín. El álbum tiene cuatro canciones: «Your Love», «earthquake», «Hugs & Kisses» y «TEARS».',
   'Es su primer proyecto con su propia agencia, BLISSOO. El vídeo de «earthquake» tiene más de siete millones de visitas en solo doce horas.',
   'Una semana antes, el 7 de febrero, empieza su serie «Newtopia», con el actor Park Jeong-min.'], [
   rq('¿Qué día sale «AMORTAGE»?', ['El 7 de febrero.', 'El 14 de febrero.', 'El 14 de marzo.', 'El 1 de enero.'], 'B', 'el 14 de febrero de 2025。', 'el 14 de febrero de 2025'),
   rq('¿Cuántas canciones tiene el álbum?', ['Dos.', 'Cuatro.', 'Seis.', 'Diez.'], 'B', 'tiene cuatro canciones。', 'El álbum tiene cuatro canciones'),
   rq('¿Cómo se llama su agencia?', ['YG.', 'BLISSOO.', 'HYBE.', 'THEBLACKLABEL.'], 'B', 'su propia agencia, BLISSOO。', 'su propia agencia, BLISSOO'),
   rq('¿Con quién actúa en «Newtopia»?', ['Con Park Jeong-min.', 'Con Rosé.', 'Con Kim Seon-ho.', 'Con Lisa.'], 'A', 'con el actor Park Jeong-min。', 'con el actor Park Jeong-min'),
  ]),
  PASS('B', '问卷调查', 'survey results students music', [
   'Encuesta en el Instituto Goya: ¿Qué os gusta hacer los fines de semana?',
   'A 12 estudiantes les gusta escuchar música. A 9 les gusta ver series. A 6 les encanta hacer deporte. A solo 3 estudiantes les gusta leer.',
   'Además, a muchos chicos y chicas les gusta el K-pop: a 15 de los 30 estudiantes de la clase.',
   '<span style="float:right">（虚构调查）</span>'], [
   rq('¿Qué es lo más popular?', ['Ver series.', 'Escuchar música.', 'Hacer deporte.', 'Leer.'], 'B', '12 人喜欢听音乐，最多。', 'A 12 estudiantes les gusta escuchar música'),
   rq('¿A cuántos estudiantes les encanta hacer deporte?', ['A 3.', 'A 6.', 'A 9.', 'A 12.'], 'B', 'A 6 les encanta hacer deporte。', 'A 6 les encanta hacer deporte'),
   rq('¿Cuántos estudiantes hay en la clase?', ['15.', '20.', '30.', '33.'], 'C', 'de los 30 estudiantes de la clase。', 'de los 30 estudiantes de la clase'),
   rq('¿A qué parte de la clase le gusta el K-pop?', ['A todos.', 'A la mitad.', 'A un tercio.', 'A nadie.'], 'B', '30 人中 15 人 = 一半。', 'a 15 de los 30 estudiantes'),
  ]),
 ], ([
  'Me llamo Ana y me {0} la música. Mi grupo favorito es BLACKPINK. A mi hermano no le gusta el K-pop; a él le {1} el fútbol.',
  'A mis padres les gustan las películas {2}. A mí no me gustan {3}: prefiero las series coreanas. Los fines de semana me encanta {4} con mis amigas. ¿Y a ti, qué te gusta {5}?',
 ], ['encanta', 'gusta', 'antiguas', 'nada', 'bailar', 'hacer']),
 E('请写一篇短文,介绍你和你的家人或朋友的爱好,内容包括:<br>(1) 你喜欢和不喜欢的东西;<br>(2) 一位家人或朋友喜欢什么;<br>(3) 你们都喜欢做的事。<br>请使用 gustar、encantar、también、tampoco。', 'Nuestros gustos', '(tu nombre)'),
 [PT('gustar 的结构', '1–5、8–10、11–17、27–32', '被喜欢的东西作主语：me gusta + 单数/原形；me gustan + 复数。间接宾语代词 me, te, le, nos, os, les。', ['a mí, a ti, a él… 用于强调']),
  PT('también / tampoco', '6、7', '肯定附和 también；否定附和 tampoco。'),
  PT('gustar más', '9、18', '“更喜欢”：¿Qué te gusta más?')],
 [['mayor', 'adj.', '年长的', 'Es la miembro mayor.'], ['actuar', 'v.', '表演，演戏', 'Le gusta actuar.'], ['principal', 'adj.', '主要的', 'La canción principal.'], ['colorido, -a', 'adj.', '色彩丰富的', 'El vídeo es colorido.'], ['el miedo', 'n.m.', '害怕', 'Películas de miedo.'], ['el zombi', 'n.m.', '丧尸', 'Una historia con zombis.'], ['el proyecto', 'n.m.', '项目', 'Su primer proyecto.'], ['la visita', 'n.f.', '浏览量；访问', 'Siete millones de visitas.'], ['la encuesta', 'n.f.', '问卷调查', 'Una encuesta en el instituto.'], ['además', 'adv.', '此外', 'Además, les gusta el K-pop.'], ['la mitad', 'n.f.', '一半', 'A la mitad de la clase.'], ['preferir', 'v.', '更喜欢', 'Prefiero las series.']])

# ---------- A1-14 明星：侯明昊 ----------
A1('a1-14', 14, '侯明昊与《入青云》', '明星', 'ser vs estar 入门', ['a1-06', 'a1-05', 'a1-04'], [
  mc('Hou Minghao ___ un actor chino.', ['es', 'está', 'hay', 'son'], 'A', '职业/身份：ser。'),
  mc('Hoy los fans ___ muy contentos.', ['están', 'son', 'es', 'hay'], 'A', '情绪状态：estar。'),
  mc('El rodaje ___ en Hengdian.', ['está', 'es', 'son', 'hay'], 'A', '位置：estar。'),
  mc('La serie ___ muy larga: tiene 36 episodios.', ['es', 'está', 'hay', 'son'], 'A', '固有特点：ser。'),
  mc('Lo siento, ahora ___ ocupada.', ['estoy', 'soy', 'es', 'hay'], 'A', '暂时状态：estoy ocupada。'),
  mc('La protagonista ___ inteligente y valiente.', ['es', 'está', 'son', 'estás'], 'A', '性格：ser。'),
  mc('¡Qué guapo ___ hoy con ese traje!', ['está', 'es', 'son', 'hay'], 'A', '“今天看起来”：estar guapo。'),
  mc('Mi madre ___ enferma y no puede ver la serie.', ['está', 'es', 'son', 'hay'], 'A', '状态：estar enfermo/a。'),
  mc('Lu Yuxiao y Hou Minghao ___ los protagonistas.', ['son', 'están', 'es', 'hay'], 'A', '身份：ser，复数。'),
  mc('La ventana ___ abierta.', ['está', 'es', 'son', 'hay'], 'A', '结果状态：estar abierta。'),
 ], ([
  'Hou Minghao {0} un actor chino muy popular. En octubre de 2025 {1} protagonista de la serie «Love in the Clouds» (《入青云》), con Lu Yuxiao.',
  'La serie {2} una historia de fantasía y amor. Tiene 36 episodios y {3} en la plataforma Youku.',
  'Mi prima Lin {4} una gran fan de Hou Minghao. Cuando sale un episodio nuevo, ella {5} muy emocionada. Hoy no puede verlo porque {6} en el instituto hasta las cinco. Por eso {7} un poco nerviosa. ¡No quiere spoilers!',
 ], [
  cq(['es', 'está', 'hay', 'son'], 'A', '职业：ser。'),
  cq(['es', 'está', 'hay', 'son'], 'A', '身份：es protagonista。'),
  cq(['es', 'está', 'hay', 'son'], 'A', '定义：es una historia。'),
  cq(['está', 'es', 'hay', 'son'], 'A', '在平台上：está en。'),
  cq(['es', 'está', 'son', 'hay'], 'A', '身份：es una fan。'),
  cq(['está', 'es', 'son', 'hay'], 'A', '情绪：está emocionada。'),
  cq(['está', 'es', 'hay', 'son'], 'A', '位置：está en el instituto。'),
  cq(['está', 'es', 'son', 'hay'], 'A', '暂时情绪：está nerviosa。'),
 ]), [
  PASS('A', '仙侠风云海', 'fantasy clouds mountains', [
   'Hou Minghao es un actor chino. En 2025 es el protagonista de «Love in the Clouds» (《入青云》), una serie de fantasía con Lu Yuxiao.',
   'La serie se estrena el 8 de octubre de 2025 en Youku y tiene 36 episodios. Es una historia romántica con un mundo mágico, trajes antiguos y paisajes preciosos.',
   'Muchos fans dicen que los dos actores están muy bien juntos en la serie.'], [
   rq('¿Qué tipo de serie es «Love in the Clouds»?', ['De fantasía y amor.', 'De policías.', 'De deportes.', 'De médicos.'], 'A', 'una serie de fantasía … historia romántica。', 'una serie de fantasía'),
   rq('¿Cuándo se estrena?', ['El 8 de octubre de 2025.', 'El 18 de mayo de 2025.', 'En marzo de 2026.', 'En diciembre de 2024.'], 'A', 'se estrena el 8 de octubre de 2025。', 'se estrena el 8 de octubre de 2025'),
   rq('¿Quién es la protagonista?', ['Zhang Jingyi.', 'Lu Yuxiao.', 'Tian Xiwei.', 'Yang Zi.'], 'B', 'con Lu Yuxiao。', 'con Lu Yuxiao'),
   rq('¿Qué dicen muchos fans?', ['Que la serie es aburrida.', 'Que los actores están muy bien juntos.', 'Que es muy corta.', 'Que no tiene música.'], 'B', 'los dos actores están muy bien juntos。', 'los dos actores están muy bien juntos'),
  ]),
  PASS('B', '手机聊天', 'phone chat messages', [
   'Lin: ¡Hola, Mei! ¿Dónde estás?',
   'Mei: Estoy en casa. Estoy un poco cansada porque hoy tengo mucho trabajo. ¿Y tú?',
   'Lin: Yo estoy en el autobús. ¡Estoy muy contenta: hoy sale un episodio nuevo de «Love in the Clouds»!',
   'Mei: ¡Es verdad! Pero mi ordenador está roto. ¿Puedo verlo en tu casa?',
   'Lin: ¡Claro! Mi casa está cerca de la tuya. Te espero a las ocho.',
   '<span style="float:right">（虚构人物）</span>'], [
   rq('¿Dónde está Mei?', ['En el autobús.', 'En casa.', 'En el instituto.', 'En el cine.'], 'B', 'Estoy en casa。', 'Estoy en casa'),
   rq('¿Cómo está Lin?', ['Cansada.', 'Triste.', 'Muy contenta.', 'Enferma.'], 'C', 'Estoy muy contenta。', 'Estoy muy contenta'),
   rq('¿Por qué Mei no puede ver el episodio en su casa?', ['Porque su ordenador está roto.', 'Porque no tiene tiempo.', 'Porque no le gusta.', 'Porque está enferma.'], 'A', 'mi ordenador está roto。', 'mi ordenador está roto'),
   rq('¿A qué hora quedan?', ['A las seis.', 'A las siete.', 'A las ocho.', 'A las nueve.'], 'C', 'Te espero a las ocho。', 'Te espero a las ocho'),
  ]),
 ], ([
  'Mi profesora de español {0} de Granada. Es alta, simpática y muy {1}. Sus clases son divertidas.',
  'Pero hoy no {2} contenta: está un poco {3} porque está enferma. La clase {4} en el aula 12, en el segundo piso. La puerta está {5} y entran los estudiantes.',
 ], ['es', 'paciente', 'está', 'triste', 'está', 'abierta']),
 E('请写一篇短文,介绍一位你喜欢的演员或歌手,内容包括:<br>(1) 他/她是谁、来自哪里、是什么样的人(用 ser);<br>(2) 他/她最近的作品;<br>(3) 你看他/她的作品时的心情(用 estar)。', 'Mi actor / actriz favorito/a', '(tu nombre)'),
 [PT('ser vs estar', '1–10、11–18、27–32', 'ser：身份、职业、来源、性格、固有特点；estar：位置、情绪、身体状态、暂时状态。', ['es guapo（长得帅）vs está guapo（今天看起来帅）']),
  PT('estar en（位置/平台）', '3、14、17', 'Está en Youku；Está en el instituto。'),
  PT('estar + 过去分词', '10、25、32', 'Está roto / abierta：表示结果状态。')],
 [['el rodaje', 'n.m.', '拍摄', 'El rodaje está en Hengdian.'], ['la fantasía', 'n.f.', '奇幻', 'Una serie de fantasía.'], ['mágico, -a', 'adj.', '魔法的', 'Un mundo mágico.'], ['el paisaje', 'n.m.', '风景', 'Paisajes preciosos.'], ['emocionado, -a', 'adj.', '激动的', 'Está muy emocionada.'], ['nervioso, -a', 'adj.', '紧张的', 'Está nerviosa.'], ['ocupado, -a', 'adj.', '忙的', 'Estoy ocupada.'], ['cansado, -a', 'adj.', '累的', 'Estoy cansada.'], ['enfermo, -a', 'adj.', '生病的', 'Está enferma.'], ['roto, -a', 'adj.', '坏了的', 'Mi ordenador está roto.'], ['abierto, -a', 'adj.', '开着的', 'La puerta está abierta.'], ['esperar', 'v.', '等待', 'Te espero a las ocho.']])

# ---------- A1-15 女团：LE SSERAFIM ----------
A1('a1-15', 15, 'LE SSERAFIM 的名字', '女团', '名词的性数与冠词', ['a1-02', 'a1-03', 'a1-04'], [
  mc('LE SSERAFIM es ___ grupo de chicas.', ['un', 'una', 'unos', 'el'], 'A', 'grupo 阳性单数，首次提到用不定冠词。'),
  mc('___ nombre del grupo es especial.', ['El', 'La', 'Los', 'Un'], 'A', 'nombre 阳性。'),
  mc('Kazuha es ___ bailarina muy buena.', ['una', 'un', 'la', 'unas'], 'A', '职业名词带形容词时加不定冠词：una bailarina muy buena。'),
  mc('Tienen muchos ___.', ['álbumes', 'álbums', 'álbum', 'álbunes'], 'A', 'álbum → álbumes。'),
  mc('___ canción «ANTIFRAGILE» es muy famosa.', ['La', 'El', 'Las', 'Una'], 'A', 'canción 阴性。'),
  mc('Me gustan ___ fotos del concierto.', ['las', 'los', 'la', 'el'], 'A', 'fotos 阴性复数（la foto）。'),
  mc('Escribo ___ mensaje a mi amiga.', ['un', 'una', 'el', 'unos'], 'A', 'mensaje 阳性。'),
  mc('En el escenario hay cinco ___.', ['luces', 'luzes', 'luz', 'luzs'], 'A', 'luz → luces（z 变 c）。'),
  mc('___ agua está fría.', ['El', 'La', 'Los', 'Un'], 'A', 'agua 是阴性，但重读 a 开头单数前用 el。'),
  mc('___ días de la semana son siete.', ['Los', 'Las', 'El', 'Unos'], 'A', 'día 以 -a 结尾却是阳性：el día → los días。'),
 ], ([
  'LE SSERAFIM es {0} grupo de cinco chicas de Corea. Debutan en 2022 con {1} agencia Source Music, de HYBE.',
  '{2} nombre del grupo es un anagrama de «I\'m fearless», que significa «no tengo miedo». Las miembros son Kim Chaewon, Sakura, Huh Yunjin, Kazuha y Hong Eunchae.',
  'Sakura es de Japón y tiene mucha experiencia: es {3} veterana del K-pop. Kazuha también es japonesa y antes es bailarina de ballet. Yunjin vive {4} años en Estados Unidos.',
  'Mi hermana tiene todos {5} álbumes del grupo. En su habitación hay pósteres, fotos y {6} luces de colores. ¡Su habitación es {7} pequeño museo de LE SSERAFIM!',
 ], [
  cq(['un', 'una', 'el', 'la'], 'A', 'grupo 阳性，首次提到。'),
  cq(['la', 'el', 'una', 'un'], 'A', 'agencia 阴性，特指。'),
  cq(['El', 'La', 'Un', 'Una'], 'A', 'nombre 阳性，特指。'),
  cq(['una', 'un', 'la', 'el'], 'A', 'veterana 阴性单数。'),
  cq(['unos', 'unas', 'un', 'una'], 'A', 'unos años = 几年。'),
  cq(['los', 'las', 'el', 'unos'], 'A', 'todos los álbumes。'),
  cq(['unas', 'unos', 'una', 'las'], 'A', 'luces 阴性复数，泛指 → unas。'),
  cq(['un', 'una', 'el', 'la'], 'A', 'museo 阳性单数。'),
 ]), [
  PASS('A', '舞台灯光', 'concert stage lights', [
   'LE SSERAFIM debuta en mayo de 2022. Es un grupo de la agencia Source Music, que forma parte de HYBE.',
   'El nombre es un anagrama de «I\'m fearless». Las chicas quieren decir que no tienen miedo y que no les importan las opiniones negativas.',
   'Tienen cinco miembros: dos coreanas, dos japonesas y una coreana-estadounidense. Sus canciones son enérgicas y sus bailes son muy fuertes.'], [
   rq('¿Cuándo debuta el grupo?', ['En 2020.', 'En mayo de 2022.', 'En 2024.', 'En 2025.'], 'B', 'debuta en mayo de 2022。', 'debuta en mayo de 2022'),
   rq('¿Qué significa el nombre?', ['«Somos amigas».', '«No tengo miedo».', '«Me gusta bailar».', '«Cinco estrellas».'], 'B', '«I\'m fearless» = 不害怕。', 'un anagrama de «I\'m fearless»'),
   rq('¿Cuántas miembros son japonesas?', ['Una.', 'Dos.', 'Tres.', 'Ninguna.'], 'B', 'dos japonesas。', 'dos japonesas'),
   rq('¿Cómo son sus canciones?', ['Tristes.', 'Enérgicas.', 'Lentas.', 'Antiguas.'], 'B', 'Sus canciones son enérgicas。', 'Sus canciones son enérgicas'),
  ]),
  PASS('B', '卧室布置', 'teen bedroom posters', [
   'Mi habitación es pequeña pero me encanta. Hay una cama, un escritorio, una silla y un armario. En las paredes hay muchos pósteres de mis grupos favoritos.',
   'En el escritorio tengo un ordenador, unos libros y una lámpara. Debajo de la cama hay unas cajas con álbumes y lightsticks.',
   'La ventana es grande y por la mañana entra mucha luz. ¡Es mi lugar favorito de la casa!',
   '<span style="float:right">（虚构人物）</span>'], [
   rq('¿Cómo es la habitación?', ['Grande y oscura.', 'Pequeña pero le encanta.', 'Muy fea.', 'Nueva.'], 'B', 'es pequeña pero me encanta。', 'Mi habitación es pequeña pero me encanta'),
   rq('¿Qué hay en las paredes?', ['Fotos de familia.', 'Pósteres de grupos.', 'Mapas.', 'Nada.'], 'B', 'hay muchos pósteres。', 'hay muchos pósteres de mis grupos favoritos'),
   rq('¿Dónde están las cajas?', ['En el escritorio.', 'Debajo de la cama.', 'En el armario.', 'En la ventana.'], 'B', 'Debajo de la cama hay unas cajas。', 'Debajo de la cama hay unas cajas'),
   rq('¿Por qué entra mucha luz?', ['Porque la ventana es grande.', 'Porque hay una lámpara.', 'Porque es de noche.', 'Porque no hay paredes.'], 'A', 'La ventana es grande y … entra mucha luz。', 'La ventana es grande'),
  ]),
 ], ([
  'En mi mochila hay {0} libro de español, dos cuadernos y un estuche. En {1} estuche tengo tres lápices y {2} goma.',
  'También llevo {3} botella de {4} y unas galletas para el recreo. ¡Ah! Y siempre llevo {5} llavero de mi grupo favorito.',
 ], ['un', 'el', 'una', 'una', 'agua', 'un']),
 E('请写一篇短文,介绍你的房间,内容包括:<br>(1) 房间是什么样的;<br>(2) 房间里有什么(至少六样东西);<br>(3) 你最喜欢房间里的哪样东西、为什么。<br>请正确使用冠词和名词复数。', 'Mi habitación', '(tu nombre)'),
 [PT('定冠词与不定冠词', '1、2、3、5、6、7、9、11–18、27–32', '首次提到用 un/una/unos/unas；特指或已知用 el/la/los/las。', ['el agua（重读 a 开头的阴性单数名词前用 el）']),
  PT('名词的性', '2、5、6、7', '-o 多为阳性，-a 多为阴性；例外：el día, el mapa, la mano, la foto；-ción 阴性，-aje 阳性（el mensaje）。'),
  PT('名词复数', '4、8、10', '元音 +s，辅音 +es：álbum → álbumes, luz → luces；el día → los días。')],
 [['el anagrama', 'n.m.', '字母重组词', 'Es un anagrama.'], ['significar', 'v.', '意思是', '¿Qué significa?'], ['el miedo', 'n.m.', '害怕', 'No tengo miedo.'], ['la veterana', 'n.f.', '老将，资深者', 'Es una veterana del K-pop.'], ['el ballet', 'n.m.', '芭蕾', 'Es bailarina de ballet.'], ['el museo', 'n.m.', '博物馆', 'Su habitación es un museo.'], ['enérgico, -a', 'adj.', '充满活力的', 'Canciones enérgicas.'], ['el escritorio', 'n.m.', '书桌', 'Hay un escritorio.'], ['el armario', 'n.m.', '衣柜', 'Hay un armario.'], ['la pared', 'n.f.', '墙', 'En las paredes hay pósteres.'], ['debajo de', 'prep.', '在……下面', 'Debajo de la cama.'], ['el estuche', 'n.m.', '笔袋', 'En el estuche tengo lápices.']])
