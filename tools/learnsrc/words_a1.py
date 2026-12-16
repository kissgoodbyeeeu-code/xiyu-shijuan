import json
# A1 课文：每单元只用到本单元为止学过的语法（见 gen/course.json）
U = []
def unit(title, zh, *texts): U.append({'n': len(U) + 1, 'title': title, 'zh': zh, 'texts': list(texts)})
def T(t, zh, paras, words): return {'t': t, 'zh': zh, 'p': paras, 'w': words}

# 第一单元：名词与冠词、人称代词与 ser（me llamo 作为固定说法）
unit('Hola, soy Mei', '你好，我是梅',
 T('Texto A · Me presento', '课文 A · 自我介绍', [
  ['¡Hola! Me llamo Mei. Soy china, de Shanghái. Soy estudiante de secundaria.', '你好！我叫梅。我是中国人，来自上海。我是一名中学生。'],
  ['Él es Tao, mi hermano. Es un chico simpático. Nosotros somos de China, y Madrid es nuestra nueva ciudad.', '他是涛，我的弟弟。他是个可爱的男孩。我们来自中国，马德里是我们的新城市。'],
  ['Mi canción favorita es «Love Dive», de IVE. ¿Y tú? ¿Quién eres?', '我最喜欢的歌是 IVE 的《Love Dive》。你呢？你是谁？'],
 ], [
  ['hola', 'interj.', '你好'], ['me llamo …', '短语', '我叫……'], ['chino, -a', 'adj./n.', '中国的；中国人'], ['el / la estudiante', 'n.', '学生'],
  ['la secundaria', 'n.f.', '中学'], ['el hermano', 'n.m.', '兄弟'], ['el chico', 'n.m.', '男孩'], ['simpático, -a', 'adj.', '亲切的，讨人喜欢的'],
  ['nuestro, -a', 'adj.', '我们的'], ['la ciudad', 'n.f.', '城市'], ['nuevo, -a', 'adj.', '新的'], ['la canción', 'n.f.', '歌曲'],
  ['favorito, -a', 'adj.', '最喜欢的'], ['¿quién?', 'pron.', '谁'],
 ]),
 T('Texto B · Una nueva amiga', '课文 B · 一个新朋友', [
  ['Lucía: Hola, ¿eres nueva?', '露西亚：你好，你是新来的吗？'],
  ['Mei: Sí, soy Mei. Soy de China.', '梅：是的，我是梅。我来自中国。'],
  ['Lucía: Yo soy Lucía, y él es Leo. Somos compañeros de clase.', '露西亚：我是露西亚，他是莱奥。我们是同班同学。'],
  ['Leo: ¡Hola, Mei! ¿Eres de Pekín?', '莱奥：你好，梅！你是北京人吗？'],
  ['Mei: No, soy de Shanghái. ¡Encantada!', '梅：不，我是上海人。很高兴认识你们！'],
  ['Lucía: ¡Encantada! Mira, ella es la profesora Ruiz. Es la profesora de Español.', '露西亚：很高兴认识你！看，她是鲁伊斯老师，是西班牙语老师。'],
 ], [
  ['nuevo, -a', 'adj.', '新来的'], ['sí', 'adv.', '是的'], ['no', 'adv.', '不，不是'], ['el compañero / la compañera', 'n.', '同学，同伴'],
  ['la clase', 'n.f.', '班级；课'], ['ser de …', '短语', '来自……'], ['encantado, -a', 'adj.', '很高兴认识你'], ['mira', 'interj.', '你看'],
  ['el profesor / la profesora', 'n.', '老师'], ['el español', 'n.m.', '西班牙语'],
 ]))

# 第二单元：形容词一致、estar 与 hay、ser vs estar
unit('Mi familia y mi casa', '我的家人和我的家',
 T('Texto A · Mi familia', '课文 A · 我的家人', [
  ['Mi familia es pequeña: somos cuatro. Mi padre es alto y simpático. Es ingeniero.', '我家人不多：我们一共四个人。我爸爸个子高，人很好。他是工程师。'],
  ['Mi madre es profesora de chino. Es muy divertida y un poco seria en clase.', '我妈妈是中文老师。她非常有趣，上课时有一点严肃。'],
  ['Tao es mi hermano pequeño. Es un chico listo, pero hoy está enfermo y está en la cama.', '涛是我弟弟。他是个聪明的男孩，但今天他生病了，躺在床上。'],
  ['Mis abuelos están en Shanghái. Son mayores, pero están muy bien.', '我的爷爷奶奶在上海。他们年纪大了，但身体很好。'],
 ], [
  ['pequeño, -a', 'adj.', '小的'], ['el padre', 'n.m.', '父亲'], ['alto, -a', 'adj.', '高的'], ['el ingeniero / la ingeniera', 'n.', '工程师'],
  ['la madre', 'n.f.', '母亲'], ['divertido, -a', 'adj.', '有趣的'], ['serio, -a', 'adj.', '严肃的'], ['listo, -a', 'adj.', '（ser）聪明的'],
  ['enfermo, -a', 'adj.', '生病的'], ['la cama', 'n.f.', '床'], ['los abuelos', 'n.m.pl.', '祖父母'], ['mayor', 'adj.', '年纪大的'],
  ['bien', 'adv.', '好'], ['hoy', 'adv.', '今天'],
 ]),
 T('Texto B · Mi casa en Madrid', '课文 B · 我在马德里的家', [
  ['Nuestra casa está en el centro de Madrid, cerca de un parque. Es un piso moderno y luminoso.', '我们家在马德里市中心，离一个公园很近。是一套现代又明亮的公寓。'],
  ['En el piso hay tres habitaciones, un salón grande, una cocina y un baño.', '公寓里有三个房间、一个大客厅、一个厨房和一个卫生间。'],
  ['Mi habitación es pequeña, pero es muy bonita. Hay una cama, una mesa y muchas fotos de IVE.', '我的房间很小，但很漂亮。里面有一张床、一张桌子，还有很多 IVE 的照片。'],
  ['¡Mi ordenador está en la mesa y mis libros están en el suelo!', '我的电脑在桌子上，我的书在地上！'],
 ], [
  ['el centro', 'n.m.', '市中心'], ['cerca de', '短语', '在……附近'], ['el parque', 'n.m.', '公园'], ['el piso', 'n.m.', '公寓'],
  ['moderno, -a', 'adj.', '现代的'], ['luminoso, -a', 'adj.', '明亮的'], ['la habitación', 'n.f.', '房间'], ['el salón', 'n.m.', '客厅'],
  ['la cocina', 'n.f.', '厨房'], ['el baño', 'n.m.', '卫生间'], ['bonito, -a', 'adj.', '漂亮的'], ['la mesa', 'n.f.', '桌子'],
  ['la foto', 'n.f.', '照片'], ['el ordenador', 'n.m.', '电脑'], ['el libro', 'n.m.', '书'], ['el suelo', 'n.m.', '地面'],
 ]))

# 第三单元：数字与时间、规则动词现在时
unit('En el instituto', '在学校',
 T('Texto A · Mi horario', '课文 A · 我的课表', [
  ['Mi instituto se llama IES Cervantes. Las clases son de lunes a viernes, de las ocho y media a las tres.', '我的中学叫塞万提斯中学。周一到周五上课，从八点半到三点。'],
  ['Los lunes estudio Matemáticas, Historia y Español. Mi clase favorita es Música: cantamos y practicamos con la guitarra.', '每周一我学数学、历史和西班牙语。我最喜欢音乐课：我们唱歌，还练吉他。'],
  ['A las once y cuarto hay un descanso de treinta minutos. Lucía y yo comemos un bocadillo en el patio y hablamos de series.', '十一点一刻有三十分钟的课间休息。我和露西亚在操场上吃三明治，聊电视剧。'],
  ['Por la tarde, en casa, escribo los deberes y leo un poco.', '下午在家里，我写作业，再读一会儿书。'],
 ], [
  ['el instituto', 'n.m.', '中学'], ['de lunes a viernes', '短语', '从周一到周五'], ['estudiar', 'v.', '学习'], ['las Matemáticas', 'n.f.pl.', '数学'],
  ['la Historia', 'n.f.', '历史'], ['cantar', 'v.', '唱歌'], ['practicar', 'v.', '练习'], ['la guitarra', 'n.f.', '吉他'],
  ['el descanso', 'n.m.', '休息'], ['el minuto', 'n.m.', '分钟'], ['comer', 'v.', '吃'], ['el bocadillo', 'n.m.', '三明治'],
  ['el patio', 'n.m.', '操场，院子'], ['hablar', 'v.', '说，聊'], ['escribir', 'v.', '写'], ['los deberes', 'n.m.pl.', '作业'], ['leer', 'v.', '读'],
 ]),
 T('Texto B · ¿Qué hora es?', '课文 B · 几点了？', [
  ['Mei: Leo, ¿qué hora es?', '梅：莱奥，几点了？'],
  ['Leo: Son las nueve menos diez.', '莱奥：差十分九点。'],
  ['Mei: ¡Uf! El examen de Inglés es a las nueve.', '梅：哎呀！英语考试九点开始。'],
  ['Leo: Tranquila. Tú estudias mucho.', '莱奥：别紧张。你学得很认真。'],
  ['Mei: Sí, pero necesito repasar los números. Treinta, cuarenta, cincuenta…', '梅：是啊，可是我得复习一下数字。三十、四十、五十……'],
  ['Leo: ¡Mei, el examen es de Inglés, no de Matemáticas!', '莱奥：梅，考的是英语，不是数学！'],
  ['Mei: ¡Es verdad!', '梅：真的哎！'],
 ], [
  ['¿qué hora es?', '短语', '几点了？'], ['menos', 'adv.', '差（几分）'], ['el examen', 'n.m.', '考试'], ['el Inglés', 'n.m.', '英语（课）'],
  ['tranquilo, -a', 'adj.', '平静的；别着急'], ['necesitar', 'v.', '需要'], ['repasar', 'v.', '复习'], ['el número', 'n.m.', '数字'],
  ['treinta', 'num.', '三十'], ['cuarenta', 'num.', '四十'], ['cincuenta', 'num.', '五十'], ['la verdad', 'n.f.', '真相；真的'],
 ]))

# 第四单元：不规则与词根变化动词、疑问词
unit('Mi barrio', '我住的街区',
 T('Texto A · Lavapiés', '课文 A · 拉瓦皮耶斯', [
  ['Vivo en Lavapiés, un barrio muy internacional. Aquí hay gente de muchos países.', '我住在拉瓦皮耶斯，一个非常国际化的街区。这里有来自很多国家的人。'],
  ['Cerca de mi casa hay un mercado, una biblioteca y una tienda de K-pop. Los sábados voy al mercado con mi madre. Ella quiere comprar fruta fresca y yo quiero ver los álbumes nuevos.', '我家附近有一个市场、一个图书馆和一家 K-pop 小店。每周六我和妈妈去市场。她想买新鲜水果，我想去看新出的专辑。'],
  ['Mi hermano Tao juega al fútbol en el parque. Tiene muchos amigos en el barrio.', '我弟弟涛在公园踢足球。他在街区里有很多朋友。'],
  ['Por la noche salgo con Lucía. Vamos a una heladería pequeña. ¡Siempre pido helado de chocolate!', '晚上我和露西亚出去。我们去一家小冰淇淋店。我总是点巧克力冰淇淋！'],
 ], [
  ['el barrio', 'n.m.', '街区'], ['internacional', 'adj.', '国际的'], ['la gente', 'n.f.', '人们'], ['el país', 'n.m.', '国家'],
  ['el mercado', 'n.m.', '市场'], ['la biblioteca', 'n.f.', '图书馆'], ['la tienda', 'n.f.', '商店'], ['ir', 'v.', '去（voy, vas, va…）'],
  ['querer', 'v.', '想要（e→ie）'], ['comprar', 'v.', '买'], ['la fruta', 'n.f.', '水果'], ['fresco, -a', 'adj.', '新鲜的'],
  ['jugar al fútbol', '短语', '踢足球（u→ue）'], ['tener', 'v.', '有（tengo, tienes…）'], ['salir', 'v.', '出去（salgo）'], ['la heladería', 'n.f.', '冰淇淋店'],
  ['pedir', 'v.', '点（餐）（e→i）'], ['el helado', 'n.m.', '冰淇淋'],
 ]),
 T('Texto B · ¿Dónde está la biblioteca?', '课文 B · 图书馆在哪儿？', [
  ['Turista: Perdona, ¿dónde está la biblioteca?', '游客：打扰一下，图书馆在哪儿？'],
  ['Mei: Está en la calle Argumosa. ¿Quiere ir ahora?', '梅：在阿尔古莫萨街。您现在要去吗？'],
  ['Turista: Sí. ¿Está lejos? ¿Cómo voy?', '游客：是的。远吗？我怎么走？'],
  ['Mei: No, está cerca. Usted sigue todo recto y gira a la derecha. Son cinco minutos.', '梅：不远，很近。您一直往前走，然后右转。五分钟就到。'],
  ['Turista: ¿Y a qué hora cierra?', '游客：那它几点关门？'],
  ['Mei: Cierra a las nueve.', '梅：九点关门。'],
  ['Turista: ¡Muchas gracias!', '游客：非常感谢！'],
  ['Mei: ¡De nada!', '梅：不客气！'],
 ], [
  ['perdona', 'interj.', '打扰一下'], ['¿dónde?', 'adv.', '在哪里'], ['la calle', 'n.f.', '街道'], ['¿cómo?', 'adv.', '怎么'],
  ['lejos', 'adv.', '远'], ['seguir todo recto', '短语', '一直往前走（e→i）'], ['girar', 'v.', '转弯'], ['a la derecha', '短语', '向右'],
  ['¿a qué hora?', '短语', '几点'], ['cerrar', 'v.', '关门（e→ie）'], ['muchas gracias', '短语', '非常感谢'], ['de nada', '短语', '不客气'],
 ]))

# 第五单元：gustar 类动词、近将来与情态（ir a / tener que / poder / querer）
unit('Música y planes', '音乐和计划',
 T('Texto A · Me encanta el K-pop', '课文 A · 我超爱 K-pop', [
  ['Me encanta el K-pop. Mi grupo favorito es IVE y me gustan mucho sus coreografías. A Lucía le gusta más LE SSERAFIM.', '我超爱 K-pop。我最喜欢的组合是 IVE，我很喜欢她们的编舞。露西亚更喜欢 LE SSERAFIM。'],
  ['A mis padres no les gusta mucho el K-pop: prefieren la música clásica. A Tao tampoco le gusta: ¡él prefiere los videojuegos!', '我爸妈不太喜欢 K-pop：他们更喜欢古典音乐。涛也不喜欢：他更喜欢电子游戏！'],
  ['A Leo y a mí nos interesan las series coreanas. Nos encanta ver un episodio juntos después de clase.', '莱奥和我都对韩剧感兴趣。我们很喜欢放学后一起看一集。'],
 ], [
  ['encantar', 'v.', '非常喜欢'], ['el grupo', 'n.m.', '组合'], ['gustar', 'v.', '喜欢'], ['la coreografía', 'n.f.', '编舞'],
  ['más', 'adv.', '更'], ['preferir', 'v.', '更喜欢（e→ie）'], ['la música clásica', 'n.f.', '古典音乐'], ['tampoco', 'adv.', '也不'],
  ['el videojuego', 'n.m.', '电子游戏'], ['interesar', 'v.', '使感兴趣'], ['la serie', 'n.f.', '电视剧'], ['el episodio', 'n.m.', '一集'],
  ['juntos, -as', 'adj.', '一起'], ['después de', '短语', '在……之后'],
 ]),
 T('Texto B · El plan del sábado', '课文 B · 周六的计划', [
  ['Lucía: Mei, ¿qué vas a hacer el sábado?', '露西亚：梅，你周六打算做什么？'],
  ['Mei: Voy a ir al concierto de NMIXX con Leo. ¿Quieres venir?', '梅：我要和莱奥去看 NMIXX 的演唱会。你想一起来吗？'],
  ['Lucía: ¡Sí! Pero primero tengo que estudiar para el examen.', '露西亚：想！不过我得先准备考试。'],
  ['Mei: Podemos estudiar juntas el viernes.', '梅：我们可以周五一起学习。'],
  ['Lucía: ¡Buena idea! ¿Dónde quedamos?', '露西亚：好主意！我们在哪儿碰头？'],
  ['Mei: A las seis, en la puerta del metro. Leo va a llevar las entradas.', '梅：六点，在地铁站门口。莱奥会带票。'],
  ['Lucía: ¡Va a ser genial!', '露西亚：一定会超棒的！'],
 ], [
  ['ir a + infinitivo', '短语', '打算做……'], ['el concierto', 'n.m.', '演唱会'], ['venir', 'v.', '来'], ['primero', 'adv.', '首先'],
  ['tener que + infinitivo', '短语', '必须做……'], ['poder', 'v.', '能，可以（o→ue）'], ['la idea', 'n.f.', '主意'], ['quedar', 'v.', '约见面'],
  ['la puerta', 'n.f.', '门'], ['el metro', 'n.m.', '地铁'], ['llevar', 'v.', '带'], ['la entrada', 'n.f.', '门票'], ['genial', 'adj.', '棒极了'],
 ]))

# 第六单元：反身动词与日常作息、A1 复习
unit('Mi día', '我的一天',
 T('Texto A · Un día normal', '课文 A · 普通的一天', [
  ['Me despierto a las siete, pero me levanto a las siete y cuarto. Me ducho, me visto y desayuno con mi familia.', '我七点醒，但七点一刻才起床。我洗澡、穿衣服，然后和家人一起吃早饭。'],
  ['Voy al instituto en metro. Las clases terminan a las tres. Por la tarde hago los deberes y practico baile.', '我坐地铁去学校。三点放学。下午我写作业、练舞。'],
  ['Ceno a las nueve, como muchos españoles. Después me lavo los dientes, leo un poco y me acuesto a las once.', '我九点吃晚饭，和很多西班牙人一样。然后刷牙，看一会儿书，十一点上床睡觉。'],
 ], [
  ['despertarse', 'v.', '醒来（e→ie）'], ['levantarse', 'v.', '起床'], ['ducharse', 'v.', '洗澡，淋浴'], ['vestirse', 'v.', '穿衣服（e→i）'],
  ['desayunar', 'v.', '吃早饭'], ['en metro', '短语', '坐地铁'], ['terminar', 'v.', '结束'], ['hacer los deberes', '短语', '做作业'],
  ['el baile', 'n.m.', '舞蹈'], ['cenar', 'v.', '吃晚饭'], ['como', 'conj.', '像……一样'], ['lavarse los dientes', '短语', '刷牙'],
  ['acostarse', 'v.', '上床睡觉（o→ue）'],
 ]),
 T('Texto B · ¡Date prisa, Tao!', '课文 B · 快点，涛！', [
  ['Tao: Mamá, ¿qué hora es?', '涛：妈妈，几点了？'],
  ['Madre: Son las ocho menos cuarto. ¡Date prisa, Tao!', '妈妈：差一刻八点。快点，涛！'],
  ['Tao: Pero tengo sueño…', '涛：可是我好困……'],
  ['Madre: Claro, siempre te acuestas muy tarde. Venga, tu hermana ya está lista.', '妈妈：当然了，你总是睡得太晚。快点，你姐姐已经准备好了。'],
  ['Mei: Tao, te espero en la puerta. ¡Dos minutos!', '梅：涛，我在门口等你。两分钟！'],
  ['Tao: ¡Ya voy! Me peino y me pongo los zapatos.', '涛：来了！我梳一下头，穿上鞋。'],
 ], [
  ['darse prisa', '短语', '赶快'], ['tener sueño', '短语', '困'], ['claro', 'interj.', '当然'], ['tarde', 'adv.', '晚'],
  ['venga', 'interj.', '来吧，快点'], ['listo, -a', 'adj.', '（estar）准备好的'], ['esperar', 'v.', '等待'], ['ya voy', '短语', '马上来'],
  ['peinarse', 'v.', '梳头'], ['ponerse', 'v.', '穿上（me pongo）'], ['los zapatos', 'n.m.pl.', '鞋子'],
 ]))

json.dump({'level': 'A1', 'ver': 2, 'intro': '跟着来马德里上学的中国女孩梅，从自我介绍开始，一课一课学完 A1：每课先读课文、记单词、学语法，再做三张单元试卷。', 'units': U}, open('/home/claude/examen/www/words/a1.json', 'w'), ensure_ascii=False)
print('A1 words', sum(len(t['w']) for u in U for t in u['texts']))
