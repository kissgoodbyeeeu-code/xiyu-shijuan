U = []
def unit(id, title, es, cat, sum, body, q):
    U.append(dict(id=id, title=title, es=es, cat=cat, sum=sum, body=body, q=q))

unit('a1-01', '发音与重音', 'Pronunciación y acento', '基础',
 '西语基本“怎么写就怎么读”。重音看结尾：元音、n、s 结尾重读倒数第二音节，其他辅音结尾重读最后一个音节，例外写重音符号。',
 [{'h': '几个和中文/英语不同的字母'},
  {'t': [['字母', '读法', '例子'], ['h', '不发音', 'hola, hermano'], ['j / ge, gi', '喉音，像“喝”', 'Jennie, gente'], ['ll / y', '像“衣”', 'llamar, yo'], ['ñ', '“尼”+元音', 'España, mañana'], ['r / rr', '单击 / 大舌颤音', 'pero / perro'], ['c + e,i / z', '西班牙读 th，拉美读 s', 'cena, zapato'], ['qu + e,i', '读 k，u 不发音', 'que, quiero']]},
  {'h': '重音规则'},
  {'t': [['结尾', '重读位置', '例子'], ['元音、n、s', '倒数第二音节', 'CA-sa, VI-ven, LU-nes'], ['其他辅音', '最后一个音节', 'ha-BLAR, ciu-DAD'], ['不符合规则', '写重音符号', 'can-ción, Jo-sé, ár-bol']]},
  {'tip': '重音符号能区分意思：si（如果）/ sí（是）、tu（你的）/ tú（你）、el（冠词）/ él（他）。'}],
 [{'s': '下面哪个词的重音在最后一个音节？', 'o': ['casa', 'hablar', 'joven', 'lunes'], 'a': 1, 'e': 'hablar 以辅音 r 结尾，按规则重读最后一个音节。'},
  {'s': '“h” 在 hola 里怎么读？', 'o': ['像“喝”', '不发音', '像英语 h', '像“衣”'], 'a': 1, 'e': '西语 h 永远不发音。'},
  {'s': '“你”的正确写法是？', 'o': ['tu', 'tú', 'tù', 'tuu'], 'a': 1, 'e': 'tú 是主格代词“你”，tu 是“你的”。'}])

unit('a1-02', '名词的性数与冠词', 'Género, número y artículos', '语法',
 '西语名词分阴阳性：-o 多为阳性，-a 多为阴性。冠词要和名词性数一致：el/la/los/las（定冠词），un/una/unos/unas（不定冠词）。',
 [{'t': [['', '阳性单数', '阴性单数', '阳性复数', '阴性复数'], ['定冠词', 'el', 'la', 'los', 'las'], ['不定冠词', 'un', 'una', 'unos', 'unas']]},
  {'h': '变复数'},
  {'p': '元音结尾 + s（foto → fotos）；辅音结尾 + es（ciudad → ciudades）；-z 变 -ces（vez → veces）。'},
  {'h': '常见例外'},
  {'ex': [['el día, el mapa, el idioma', '阳性却以 -a 结尾'], ['la mano, la foto, la radio', '阴性却以 -o 结尾'], ['el problema, el tema, el programa', '-ma 结尾多为阳性'], ['la canción, la ciudad, la gente', '-ción、-dad 结尾为阴性']]},
  {'tip': 'a + el = al，de + el = del：Voy al concierto. / Es la foto del grupo.'}],
 [{'s': '___ canciones de IVE son muy bonitas.', 'o': ['Los', 'Las', 'El', 'Unos'], 'a': 1, 'e': 'canción 是阴性，复数用 las。'},
  {'s': '___ día', 'o': ['la', 'el', 'las', 'una'], 'a': 1, 'e': 'día 是阳性，例外。'},
  {'s': 'ciudad 的复数是？', 'o': ['ciudads', 'ciudades', 'ciudadas', 'ciudadoes'], 'a': 1, 'e': '辅音结尾加 -es。'}])

unit('a1-03', '形容词的性数一致', 'Concordancia del adjetivo', '语法',
 '形容词一般放在名词后面，并和名词保持性数一致：un chico alto / una chica alta / unos chicos altos。',
 [{'t': [['类型', '阳性', '阴性', '复数'], ['-o 结尾', 'guapo', 'guapa', 'guapos / guapas'], ['-e 结尾', 'grande', 'grande', 'grandes'], ['辅音结尾', 'joven', 'joven', 'jóvenes'], ['国籍', 'español', 'española', 'españoles / españolas']]},
  {'ex': [['Karina es una chica muy elegante.', 'Karina 是个很优雅的女孩。'], ['Las coreografías de NMIXX son difíciles.', 'NMIXX 的编舞很难。'], ['Tengo un amigo coreano y una amiga china.', '我有个韩国男性朋友和一个中国女性朋友。']]},
  {'tip': 'bueno、malo 放在阳性单数名词前要去掉 -o：un buen día, un mal momento。grande 放名词前变 gran，意思变成“伟大的”：un gran artista。'}],
 [{'s': 'Las chicas de ITZY son muy ___.', 'o': ['alto', 'altas', 'altos', 'alta'], 'a': 1, 'e': '主语 las chicas 阴性复数。'},
  {'s': 'Es un ___ día.', 'o': ['bueno', 'buen', 'buena', 'buenos'], 'a': 1, 'e': 'bueno 在阳性单数名词前变 buen。'},
  {'s': '“韩国的女歌手”：una cantante ___', 'o': ['coreano', 'coreana', 'coreanos', 'Corea'], 'a': 1, 'e': '国籍形容词随名词变阴性。'}])

unit('a1-04', '人称代词与 ser', 'Pronombres personales y el verbo ser', '动词',
 'ser 表示身份、职业、国籍、性格、外貌这些“本质”的东西，是最不规则的动词之一，必须背熟。',
 [{'t': [['人称', '代词', 'ser'], ['我', 'yo', 'soy'], ['你', 'tú', 'eres'], ['他/她/您', 'él / ella / usted', 'es'], ['我们', 'nosotros/as', 'somos'], ['你们', 'vosotros/as', 'sois'], ['他们/您们', 'ellos / ellas / ustedes', 'son']]},
  {'h': 'ser 的主要用法'},
  {'ex': [['Soy estudiante.', '职业'], ['Wonyoung es de Corea.', '来源 ser de'], ['Somos amigas.', '身份关系'], ['Lisa es simpática y divertida.', '性格'], ['Son las tres.', '时间']]},
  {'tip': '西语动词变位已经说明了人称，主语代词常常省略：Soy de China. 不必说 Yo soy de China。'}],
 [{'s': 'Nosotras ___ fans de aespa.', 'o': ['son', 'somos', 'sois', 'es'], 'a': 1, 'e': 'nosotras 对应 somos。'},
  {'s': '¿De dónde ___ tú?', 'o': ['es', 'eres', 'soy', 'son'], 'a': 1, 'e': 'tú 对应 eres。'},
  {'s': '“现在是一点钟。”', 'o': ['Son la una.', 'Es la una.', 'Está la una.', 'Hay la una.'], 'a': 1, 'e': '一点用单数 es la una，其他钟点用 son las…'}])

unit('a1-05', 'estar 与 hay', 'Estar y hay', '动词',
 'estar 表示位置和暂时的状态（心情、身体）。hay 表示“某处有某物”，后面接不带定冠词的名词。',
 [{'t': [['yo', 'tú', 'él/ella', 'nosotros', 'vosotros', 'ellos'], ['estoy', 'estás', 'está', 'estamos', 'estáis', 'están']]},
  {'ex': [['El estadio está en Seúl.', '位置'], ['Estoy cansada después del ensayo.', '暂时状态'], ['Hay mucha gente en el concierto.', '有很多人'], ['En el álbum hay cinco canciones.', '专辑里有五首歌']]},
  {'h': 'hay 和 estar 的区别'},
  {'t': [['hay', 'estar'], ['引出“新”东西：Hay un café cerca.', '说已知东西在哪：El café está cerca.'], ['un / una / 数字 / mucho + 名词', 'el / la / mi + 名词']]},
  {'tip': 'hay 只有这一种形式，单复数都用 hay：Hay un chico / Hay tres chicos。'}],
 [{'s': '¿Dónde ___ el baño?', 'o': ['hay', 'está', 'es', 'están'], 'a': 1, 'e': '定冠词 el baño 是已知事物，用 está。'},
  {'s': 'En mi ciudad ___ dos estadios.', 'o': ['están', 'hay', 'son', 'estar'], 'a': 1, 'e': '引出新事物用 hay。'},
  {'s': 'Hoy (yo) ___ muy contenta.', 'o': ['soy', 'estoy', 'hay', 'es'], 'a': 1, 'e': '暂时的心情用 estar。'}])

unit('a1-06', 'ser vs estar 入门', 'Ser o estar (I)', '动词',
 'ser 说“是什么、什么样的本质”，estar 说“在哪里、现在怎么样”。同一个形容词配 ser / estar 意思可能不同。',
 [{'t': [['ser', 'estar'], ['身份职业：Es cantante.', '位置：Está en Japón.'], ['国籍来源：Es de Tailandia.', '心情：Está nerviosa.'], ['性格外貌：Es alto y tímido.', '身体状态：Está enfermo.'], ['时间日期：Es lunes.', '进行时：Está bailando.']]},
  {'h': '意思会变的形容词'},
  {'ex': [['Es aburrido. / Está aburrido.', '他很无聊（让人烦） / 他觉得无聊'], ['Es listo. / Está listo.', '他很聪明 / 他准备好了'], ['Es guapa. / Está guapa.', '她长得漂亮 / 她今天（打扮得）很漂亮']]},
  {'tip': 'muerto 虽然是永久状态，也用 estar：Está muerto。'}],
 [{'s': 'Mi hermana ___ muy tímida.（性格）', 'o': ['está', 'es', 'hay', 'son'], 'a': 1, 'e': '性格用 ser。'},
  {'s': 'Los chicos ___ en el escenario.', 'o': ['son', 'están', 'hay', 'es'], 'a': 1, 'e': '位置用 estar。'},
  {'s': '“我准备好了！”', 'o': ['¡Soy listo!', '¡Estoy listo!', '¡Hay listo!', '¡Es listo!'], 'a': 1, 'e': 'estar listo = 准备好了。'}])

unit('a1-07', '现在时：规则动词', 'Presente regular', '时态',
 '去掉 -ar/-er/-ir，按人称加词尾。-er 和 -ir 只在 nosotros、vosotros 两个人称不同。',
 [{'t': [['', 'hablar', 'comer', 'vivir'], ['yo', 'hablo', 'como', 'vivo'], ['tú', 'hablas', 'comes', 'vives'], ['él/ella', 'habla', 'come', 'vive'], ['nosotros', 'hablamos', 'comemos', 'vivimos'], ['vosotros', 'habláis', 'coméis', 'vivís'], ['ellos', 'hablan', 'comen', 'viven']]},
  {'h': '用法'},
  {'ex': [['Escucho K-pop todos los días.', '习惯'], ['Mi hermano vive en Madrid.', '现状'], ['El concierto empieza a las ocho.', '时刻表上的将来']]},
  {'tip': '现在时也能表示马上要做的事：Mañana estudio con Ana.'}],
 [{'s': 'Nosotros ___ (vivir) en Barcelona.', 'o': ['vivemos', 'vivimos', 'vivís', 'viven'], 'a': 1, 'e': '-ir 动词 nosotros 词尾 -imos。'},
  {'s': '¿Tú ___ (bailar) bien?', 'o': ['bailo', 'bailas', 'baila', 'bailan'], 'a': 1, 'e': 'tú 词尾 -as。'},
  {'s': 'Ellas ___ (comer) en casa.', 'o': ['comen', 'coman', 'comemos', 'comes'], 'a': 0, 'e': 'ellas 词尾 -en。'}])

unit('a1-08', '现在时：不规则与词根变化', 'Presente irregular', '时态',
 '三类不规则：第一人称特殊（hago, tengo）、词根变化（e→ie, o→ue, e→i，nosotros/vosotros 不变）、完全不规则（ir, ser）。',
 [{'h': '词根变化（“靴子型”）'},
  {'t': [['', 'querer e→ie', 'poder o→ue', 'pedir e→i'], ['yo', 'quiero', 'puedo', 'pido'], ['tú', 'quieres', 'puedes', 'pides'], ['él', 'quiere', 'puede', 'pide'], ['nosotros', 'queremos', 'podemos', 'pedimos'], ['vosotros', 'queréis', 'podéis', 'pedís'], ['ellos', 'quieren', 'pueden', 'piden']]},
  {'h': '常用不规则'},
  {'t': [['动词', 'yo', 'tú', 'él', 'ellos'], ['tener', 'tengo', 'tienes', 'tiene', 'tienen'], ['ir', 'voy', 'vas', 'va', 'van'], ['hacer', 'hago', 'haces', 'hace', 'hacen'], ['salir', 'salgo', 'sales', 'sale', 'salen'], ['venir', 'vengo', 'vienes', 'viene', 'vienen']]},
  {'tip': '同类词根变化：empezar, pensar, preferir (ie)；dormir, volver, jugar(u→ue) (ue)；repetir, vestirse (i)。'}],
 [{'s': 'Yo ___ (tener) dos entradas.', 'o': ['tieno', 'tengo', 'tiene', 'teno'], 'a': 1, 'e': 'tener 第一人称 tengo。'},
  {'s': 'Nosotros ___ (poder) ir mañana.', 'o': ['puedemos', 'podemos', 'pueden', 'podimos'], 'a': 1, 'e': 'nosotros 不发生词根变化。'},
  {'s': '¿A qué hora ___ (empezar) el programa?', 'o': ['empeza', 'empieza', 'empiece', 'empezamos'], 'a': 1, 'e': 'empezar e→ie。'}])

unit('a1-09', 'gustar 类动词', 'Gustar y verbos similares', '语法',
 '“喜欢的东西”是主语，人用 me/te/le/nos/os/les 表示。东西单数或动词原形用 gusta，复数用 gustan。',
 [{'t': [['(强调)', '代词', '动词', '被喜欢的东西'], ['(a mí)', 'me', 'gusta', 'el K-pop / bailar'], ['(a ti)', 'te', 'gustan', 'los dramas'], ['(a él/ella)', 'le', '', ''], ['(a nosotros)', 'nos', '', ''], ['(a vosotros)', 'os', '', ''], ['(a ellos)', 'les', '', '']]},
  {'h': '同类动词'},
  {'ex': [['Me encanta esta canción.', 'encantar 超级喜欢'], ['Me interesan los idiomas.', 'interesar 感兴趣'], ['Me duele la cabeza.', 'doler 疼'], ['¿Te importa si me siento aquí?', 'importar 在意']]},
  {'tip': '表示“也/也不”：A mí también. / A mí tampoco. 不能说 Yo también（因为句子主语不是“我”）。'}],
 [{'s': 'A Ana le ___ los dramas coreanos.', 'o': ['gusta', 'gustan', 'gusto', 'gustas'], 'a': 1, 'e': '主语 los dramas 复数。'},
  {'s': 'A nosotros ___ gusta cantar.', 'o': ['nos', 'les', 'os', 'me'], 'a': 0, 'e': 'a nosotros 对应 nos。'},
  {'s': '—Me encanta IVE. —A mí ___.', 'o': ['también', 'tampoco', 'yo también', 'sí'], 'a': 0, 'e': 'gustar 类句子用 a mí también。'}])

unit('a1-10', '疑问词', 'Interrogativos', '语法',
 '疑问词都带重音符号，问句前后有 ¿…?。介词要放在疑问词前面。',
 [{'t': [['疑问词', '意思', '例句'], ['qué', '什么', '¿Qué haces?'], ['quién / quiénes', '谁', '¿Quién es tu bias?'], ['dónde', '哪里', '¿Dónde vives?'], ['cuándo', '什么时候', '¿Cuándo es el concierto?'], ['cómo', '怎么样', '¿Cómo estás?'], ['cuánto/a/os/as', '多少', '¿Cuántas canciones hay?'], ['cuál / cuáles', '哪个', '¿Cuál es tu canción favorita?'], ['por qué', '为什么', '¿Por qué estudias español?']]},
  {'h': '介词前置'},
  {'ex': [['¿Con quién vas?', '你和谁去？'], ['¿De dónde eres?', '你是哪里人？'], ['¿Para qué sirve?', '有什么用？']]},
  {'tip': 'por qué（为什么）分开写带重音；porque（因为）连写不带重音。'}],
 [{'s': '¿___ años tienes?', 'o': ['Cuánto', 'Cuántos', 'Cuántas', 'Qué'], 'a': 1, 'e': 'años 阳性复数，用 cuántos。'},
  {'s': '¿___ es tu canción favorita?', 'o': ['Qué', 'Cuál', 'Quién', 'Cómo'], 'a': 1, 'e': '在几个之中选“哪个”，ser 前用 cuál。'},
  {'s': '—¿___ vives? —En Valencia.', 'o': ['Cuándo', 'Dónde', 'Cómo', 'Qué'], 'a': 1, 'e': '问地点用 dónde。'}])

unit('a1-11', '近将来与情态表达', 'Ir a + infinitivo', '时态',
 'ir a + 动词原形 = 打算 / 将要；tener que + 原形 = 必须；querer / poder + 原形 = 想 / 能。',
 [{'t': [['结构', '意思', '例句'], ['ir a + inf.', '将要、打算', 'Voy a ver el concierto online.'], ['tener que + inf.', '必须', 'Tengo que estudiar.'], ['hay que + inf.', '（大家）应该', 'Hay que llegar temprano.'], ['querer + inf.', '想', 'Quiero aprender coreano.'], ['poder + inf.', '能、可以', '¿Puedo pasar?']]},
  {'ex': [['Este verano vamos a ir a Seúl.', '今年夏天我们要去首尔。'], ['¿Qué vas a hacer el sábado?', '你周六要做什么？']]},
  {'tip': '别漏掉 a：Voy a comer，不是 Voy comer。'}],
 [{'s': 'Mañana ___ a comprar el álbum.', 'o': ['voy', 'tengo', 'quiero', 'hay'], 'a': 0, 'e': 'ir a + 原形。'},
  {'s': 'Para el examen ___ que estudiar mucho.', 'o': ['voy', 'tengo', 'puedo', 'quiero'], 'a': 1, 'e': 'tener que = 必须。'},
  {'s': '哪句正确？', 'o': ['Voy ver la serie.', 'Voy a ver la serie.', 'Voy de ver la serie.', 'Voy en ver la serie.'], 'a': 1, 'e': 'ir a + 原形。'}])

unit('a1-12', '反身动词与日常作息', 'Verbos reflexivos', '动词',
 '动作作用在自己身上时，动词带反身代词 me/te/se/nos/os/se，放在变位动词前面。',
 [{'t': [['', 'levantarse', 'ducharse', 'acostarse (o→ue)'], ['yo', 'me levanto', 'me ducho', 'me acuesto'], ['tú', 'te levantas', 'te duchas', 'te acuestas'], ['él', 'se levanta', 'se ducha', 'se acuesta'], ['nosotros', 'nos levantamos', 'nos duchamos', 'nos acostamos'], ['ellos', 'se levantan', 'se duchan', 'se acuestan']]},
  {'ex': [['Me levanto a las siete.', '我七点起床。'], ['Los idols se acuestan muy tarde.', '偶像们睡得很晚。'], ['Voy a ducharme. / Me voy a duchar.', '原形后可连写，也可前置']]},
  {'tip': 'llamarse 也是反身动词：Me llamo Ana. 意思是“我叫 Ana”。'}],
 [{'s': 'Nosotros ___ a las ocho.', 'o': ['levantamos', 'nos levantamos', 'se levantan', 'me levanto'], 'a': 1, 'e': 'nosotros 对应 nos levantamos。'},
  {'s': '¿Cómo ___ llamas?', 'o': ['se', 'te', 'me', 'tu'], 'a': 1, 'e': 'tú → te llamas。'},
  {'s': 'Ella ___ a las doce. (acostarse)', 'o': ['se acosta', 'se acuesta', 'acuesta', 'se acuestan'], 'a': 1, 'e': 'o→ue，第三人称单数。'}])

unit('a1-13', '数字、日期与时间', 'Números, fechas y la hora', '基础',
 '数字 0–100 有固定规律：16–29 连写（dieciséis, veintiuno），31 起用 y 连接（treinta y uno）。问时间用 ¿Qué hora es?，一点用 Es la una，其余用 Son las…；日期用“el + 数字 + de + 月份”。',
 [{'h': '数字'},
  {'t': [['数字', '写法', '规律'], ['0–15', 'cero, uno, dos … diez, once, doce, trece, catorce, quince', '要单独记'], ['16–29', 'dieciséis, diecisiete … veintiuno, veintidós', '连写成一个词'], ['30–99', 'treinta y uno, cuarenta y cinco, noventa y nueve', '十位 + y + 个位'], ['100', 'cien', '正好一百用 cien']]},
  {'p': 'uno 在阳性名词前变成 un，在阴性名词前变成 una：un euro, una canción, veintiún años。'},
  {'h': '几点了？'},
  {'ex': [['¿Qué hora es? — Es la una.', '一点（单数 es la）'], ['Son las dos y diez.', '两点十分'], ['Son las cuatro y media.', '四点半'], ['Son las ocho menos cuarto.', '差一刻八点（7:45）'], ['La clase es a las nueve.', '“在几点”用 a las']]},
  {'h': '星期、月份与日期'},
  {'p': '星期：lunes, martes, miércoles, jueves, viernes, sábado, domingo（小写）。el lunes = 这周一；los lunes = 每周一。月份：enero, febrero, marzo, abril, mayo, junio, julio, agosto, septiembre, octubre, noviembre, diciembre。'},
  {'ex': [['Hoy es el quince de mayo.', '今天是五月十五日'], ['Mi cumpleaños es el uno de octubre.', '我的生日是十月一日'], ['Los sábados hay clase de baile.', '每周六有舞蹈课']]},
  {'tip': '日期用基数词：el dos de enero（不是 segundo）。年龄是固定说法：Tengo quince años.（tener 的变位到第四单元再系统学）'}],
 [{'s': '45 的西语是？', 'o': ['cuarenta cinco', 'cuarenta y cinco', 'cuarentaicinco', 'cuatro y cinco'], 'a': 1, 'e': '31 以后：十位 + y + 个位。'},
  {'s': '1:00 怎么说？', 'o': ['Son las una.', 'Es la una.', 'Es las una.', 'Son la una.'], 'a': 1, 'e': '一点是单数：Es la una。'},
  {'s': '“每周二”是？', 'o': ['el martes', 'los martes', 'la martes', 'martes los'], 'a': 1, 'e': 'los + 星期 = 每周的那一天。'}])

V = [
 {'th': '自我介绍与国家', 'w': [['llamarse', 'v.', '名叫', 'Me llamo Ana.'], ['el país', 'n.m.', '国家', 'Corea es un país pequeño.'], ['la nacionalidad', 'n.f.', '国籍', '¿Cuál es tu nacionalidad?'], ['coreano, -a', 'adj.', '韩国的', 'Me gusta la comida coreana.'], ['chino, -a', 'adj.', '中国的', 'Soy china.'], ['tailandés, -a', 'adj.', '泰国的', 'Lisa es tailandesa.'], ['japonés, -a', 'adj.', '日本的', 'Tengo un amigo japonés.'], ['la edad', 'n.f.', '年龄', '¿Qué edad tienes?'], ['el / la estudiante', 'n.', '学生', 'Soy estudiante de español.'], ['encantado, -a', 'adj.', '幸会', '¡Encantada!']]},
 {'th': '家庭与朋友', 'w': [['los padres', 'n.m.pl.', '父母', 'Mis padres viven en Pekín.'], ['el hermano / la hermana', 'n.', '兄弟 / 姐妹', 'Tengo una hermana mayor.'], ['mayor', 'adj.', '年长的', 'Mi hermano mayor tiene 25 años.'], ['menor', 'adj.', '年幼的', 'Jungkook es el menor del grupo.'], ['el primo / la prima', 'n.', '表/堂兄弟姐妹', 'Voy con mi prima.'], ['el / la amigo, -a', 'n.', '朋友', 'Es mi mejor amiga.'], ['el / la novio, -a', 'n.', '男/女朋友', '¿Tienes novio?'], ['el miembro', 'n.m.', '成员', 'El grupo tiene cuatro miembros.'], ['juntos, -as', 'adj.', '一起', 'Vivimos juntos.'], ['la familia', 'n.f.', '家庭', 'Mi familia es grande.']]},
 {'th': '数字、时间与日期', 'w': [['la hora', 'n.f.', '钟点', '¿Qué hora es?'], ['el minuto', 'n.m.', '分钟', 'Faltan diez minutos.'], ['y media / y cuarto', '短语', '半 / 一刻', 'Son las ocho y media.'], ['la semana', 'n.f.', '星期，周', 'Estudio tres días a la semana.'], ['el fin de semana', 'n.m.', '周末', 'El fin de semana veo dramas.'], ['el mes', 'n.m.', '月', 'El concierto es el mes que viene.'], ['el cumpleaños', 'n.m.', '生日', '¡Feliz cumpleaños!'], ['hoy / mañana', 'adv.', '今天 / 明天', 'Hoy es lunes.'], ['temprano', 'adv.', '早', 'Me levanto temprano.'], ['tarde', 'adv.', '晚', 'Llego tarde.']]},
 {'th': '日常作息', 'w': [['despertarse', 'v.', '醒来', 'Me despierto a las siete.'], ['levantarse', 'v.', '起床', 'Se levanta tarde.'], ['ducharse', 'v.', '洗澡', 'Me ducho por la noche.'], ['desayunar', 'v.', '吃早饭', 'Desayuno café con leche.'], ['comer', 'v.', '吃（午饭）', 'Comemos a las dos.'], ['cenar', 'v.', '吃晚饭', 'Cenamos juntos.'], ['acostarse', 'v.', '上床睡觉', 'Me acuesto a medianoche.'], ['el ensayo', 'n.m.', '排练', 'El ensayo dura cuatro horas.'], ['siempre', 'adv.', '总是', 'Siempre escucho música.'], ['a veces', 'adv.', '有时', 'A veces bailo en casa.']]},
 {'th': '食物与点餐', 'w': [['la comida', 'n.f.', '食物；午饭', 'La comida coreana es picante.'], ['picante', 'adj.', '辣的', 'No me gusta lo picante.'], ['el arroz', 'n.m.', '米饭', 'Quiero arroz con pollo.'], ['la carne', 'n.f.', '肉', 'No como carne.'], ['la bebida', 'n.f.', '饮料', '¿Qué bebida quieres?'], ['el agua', 'n.f.', '水', 'Un agua, por favor.'], ['la cuenta', 'n.f.', '账单', 'La cuenta, por favor.'], ['rico, -a', 'adj.', '好吃的', '¡Qué rico!'], ['pedir', 'v.', '点（餐）', 'Voy a pedir ramen.'], ['tener hambre', '短语', '饿', 'Tengo mucha hambre.']]},
 {'th': '爱好与娱乐', 'w': [['escuchar', 'v.', '听', 'Escucho K-pop.'], ['bailar', 'v.', '跳舞', 'Me encanta bailar.'], ['cantar', 'v.', '唱歌', 'Canta muy bien.'], ['la canción', 'n.f.', '歌曲', 'Es mi canción favorita.'], ['el grupo', 'n.m.', '组合，团', '¿Cuál es tu grupo favorito?'], ['la serie', 'n.f.', '电视剧', 'Veo una serie coreana.'], ['favorito, -a', 'adj.', '最喜欢的', 'Mi color favorito es el rosa.'], ['el tiempo libre', 'n.m.', '空闲时间', 'En mi tiempo libre leo.'], ['la entrada', 'n.f.', '门票', 'Tengo dos entradas.'], ['el / la fan', 'n.', '粉丝', 'Soy fan de LE SSERAFIM.']]},
]
