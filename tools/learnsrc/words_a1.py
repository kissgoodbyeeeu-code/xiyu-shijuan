import json
U = []
def unit(title, zh, *texts): U.append({'n': len(U) + 1, 'title': title, 'zh': zh, 'texts': list(texts)})
def T(t, zh, paras, words): return {'t': t, 'zh': zh, 'p': paras, 'w': words}

unit('Hola, soy Mei', '你好，我是梅',
 T('Texto A · Me presento', '课文 A · 自我介绍', [
  ['¡Hola! Me llamo Mei. Soy china, de Shanghái, pero ahora vivo en Madrid con mi familia.', '你好！我叫梅。我是中国人，来自上海，但现在和家人住在马德里。'],
  ['Tengo quince años y soy estudiante. Hablo chino, inglés y un poco de español. Mi español no es muy bueno, pero estudio mucho todos los días.', '我十五岁，是学生。我会说中文、英语和一点西班牙语。我的西班牙语不太好，但我每天都很努力学习。'],
  ['Me gusta mucho la música y el baile. ¡Encantada!', '我非常喜欢音乐和舞蹈。很高兴认识你！'],
 ], [
  ['hola', 'interj.', '你好'], ['llamarse', 'v.', '名叫'], ['chino, -a', 'adj./n.', '中国的；中国人；中文'], ['ahora', 'adv.', '现在'],
  ['vivir', 'v.', '居住，生活'], ['la familia', 'n.f.', '家庭；家人'], ['tener … años', '短语', '……岁'], ['el / la estudiante', 'n.', '学生'],
  ['hablar', 'v.', '说（语言）'], ['un poco de', '短语', '一点儿'], ['todos los días', '短语', '每天'], ['encantado, -a', 'adj.', '很高兴认识你'],
 ]),
 T('Texto B · Una nueva amiga', '课文 B · 一个新朋友', [
  ['Lucía: Hola, ¿eres nueva? Yo soy Lucía. ¿Cómo te llamas?', '露西亚：你好，你是新来的吗？我是露西亚。你叫什么名字？'],
  ['Mei: Me llamo Mei. Mucho gusto.', '梅：我叫梅。很高兴认识你。'],
  ['Lucía: ¿De dónde eres, Mei?', '露西亚：梅，你是哪里人？'],
  ['Mei: Soy de China. ¿Y tú?', '梅：我来自中国。你呢？'],
  ['Lucía: Soy de aquí, de Madrid. Oye, ¿te gusta el K-pop? Tu mochila tiene una foto de un grupo.', '露西亚：我是这里人，马德里的。哎，你喜欢 K-pop 吗？你的书包上有一个组合的照片。'],
  ['Mei: ¡Sí! Me encanta. ¿Y a ti?', '梅：是的！我超爱。你呢？'],
  ['Lucía: ¡A mí también! Somos amigas, ¿vale?', '露西亚：我也是！那我们是朋友了，好吗？'],
 ], [
  ['nuevo, -a', 'adj.', '新的'], ['¿cómo te llamas?', '短语', '你叫什么名字？'], ['mucho gusto', '短语', '很高兴认识你'], ['¿de dónde eres?', '短语', '你是哪里人？'],
  ['aquí', 'adv.', '这里'], ['oye', 'interj.', '喂，哎（引起注意）'], ['gustar', 'v.', '使喜欢'], ['la mochila', 'n.f.', '书包，双肩包'],
  ['la foto', 'n.f.', '照片'], ['el grupo', 'n.m.', '组合；小组'], ['encantar', 'v.', '使非常喜欢'], ['también', 'adv.', '也'], ['¿vale?', '短语', '好吗？行吗？'],
 ]))

unit('Mi familia', '我的家庭',
 T('Texto A · La familia de Mei', '课文 A · 梅的家庭', [
  ['En mi familia somos cuatro: mi padre, mi madre, mi hermano pequeño y yo.', '我家有四口人：爸爸、妈妈、弟弟和我。'],
  ['Mi padre se llama Wei. Es ingeniero y trabaja en una empresa en Madrid. Es alto y muy simpático. Mi madre se llama Lin. Es profesora de chino. Tiene el pelo largo y negro.', '我爸爸叫伟。他是工程师，在马德里的一家公司工作。他个子高，人很和善。我妈妈叫琳。她是中文老师。她留着黑色长发。'],
  ['Mi hermano se llama Tao y tiene ocho años. Es muy divertido, pero un poco travieso. Mis abuelos viven en Shanghái. Los echo mucho de menos.', '我弟弟叫涛，八岁。他很有趣，但有点调皮。我的爷爷奶奶住在上海。我很想念他们。'],
 ], [
  ['el padre', 'n.m.', '父亲'], ['la madre', 'n.f.', '母亲'], ['el hermano pequeño', 'n.m.', '弟弟'], ['el ingeniero', 'n.m.', '工程师'],
  ['trabajar', 'v.', '工作'], ['la empresa', 'n.f.', '公司'], ['alto, -a', 'adj.', '高的'], ['simpático, -a', 'adj.', '和善的，讨人喜欢的'],
  ['la profesora', 'n.f.', '女老师'], ['el pelo', 'n.m.', '头发'], ['largo, -a', 'adj.', '长的'], ['divertido, -a', 'adj.', '有趣的'],
  ['travieso, -a', 'adj.', '调皮的'], ['los abuelos', 'n.m.pl.', '祖父母'], ['echar de menos', '短语', '想念'],
 ]),
 T('Texto B · Fotos en el móvil', '课文 B · 手机里的照片', [
  ['Lucía: ¿Quién es este chico de la foto?', '露西亚：照片上这个男孩是谁？'],
  ['Mei: Es mi primo Jun. Vive en Pekín. Tiene diecisiete años y es muy guapo, ¿verdad?', '梅：是我表哥俊。他住在北京。他十七岁，很帅，对吧？'],
  ['Lucía: ¡Sí! ¿Y esta señora mayor?', '露西亚：是啊！那这位老太太呢？'],
  ['Mei: Es mi abuela. Cocina muy bien. Su plato favorito son los dumplings.', '梅：是我奶奶。她做饭很好吃。她最喜欢的菜是饺子。'],
  ['Lucía: ¡Qué bonita familia! Yo tengo una hermana mayor y un perro. Se llama Coco.', '露西亚：多好的一家人！我有一个姐姐和一只狗。它叫可可。'],
 ], [
  ['¿quién?', 'pron.', '谁'], ['el chico', 'n.m.', '男孩'], ['el primo', 'n.m.', '堂/表兄弟'], ['guapo, -a', 'adj.', '好看的，帅的'],
  ['¿verdad?', '短语', '对吧？'], ['la señora', 'n.f.', '女士，太太'], ['mayor', 'adj.', '年长的；年纪大的'], ['la abuela', 'n.f.', '祖母'],
  ['cocinar', 'v.', '做饭'], ['el plato', 'n.m.', '菜；盘子'], ['favorito, -a', 'adj.', '最喜欢的'], ['la hermana mayor', 'n.f.', '姐姐'], ['el perro', 'n.m.', '狗'],
 ]))

unit('Mi día', '我的一天',
 T('Texto A · Un día normal', '课文 A · 普通的一天', [
  ['Me levanto a las siete. Me ducho, me visto y desayuno con mi familia. Normalmente tomo leche y pan con tomate.', '我七点起床。我洗澡、穿衣服，然后和家人一起吃早饭。我通常喝牛奶，吃番茄面包。'],
  ['Voy al instituto en metro. Las clases empiezan a las ocho y media y terminan a las tres.', '我坐地铁去学校。课八点半开始，三点结束。'],
  ['Por la tarde hago los deberes y practico baile. Ceno a las nueve, como muchos españoles. Después veo un episodio de una serie y me acuesto a las once.', '下午我写作业、练舞。我九点吃晚饭，和很多西班牙人一样。之后我看一集剧，十一点上床睡觉。'],
 ], [
  ['levantarse', 'v.', '起床'], ['ducharse', 'v.', '洗澡，淋浴'], ['vestirse', 'v.', '穿衣服'], ['desayunar', 'v.', '吃早饭'],
  ['normalmente', 'adv.', '通常'], ['la leche', 'n.f.', '牛奶'], ['el pan', 'n.m.', '面包'], ['el metro', 'n.m.', '地铁'],
  ['empezar', 'v.', '开始'], ['terminar', 'v.', '结束'], ['los deberes', 'n.m.pl.', '作业'], ['practicar', 'v.', '练习'],
  ['cenar', 'v.', '吃晚饭'], ['el episodio', 'n.m.', '（剧的）一集'], ['acostarse', 'v.', '上床睡觉'],
 ]),
 T('Texto B · ¿Qué hora es?', '课文 B · 几点了？', [
  ['Tao: Mamá, ¿qué hora es?', '涛：妈妈，几点了？'],
  ['Madre: Son las ocho menos cuarto. ¡Date prisa, Tao!', '妈妈：七点四十五了。快点，涛！'],
  ['Tao: Pero tengo sueño…', '涛：可是我好困……'],
  ['Madre: Claro, ayer te acostaste muy tarde. Venga, tu hermana ya está lista.', '妈妈：当然了，你昨天睡得太晚了。快点，你姐姐已经准备好了。'],
  ['Mei: Tao, te espero en la puerta. ¡Dos minutos!', '梅：涛，我在门口等你。两分钟！'],
 ], [
  ['¿qué hora es?', '短语', '几点了？'], ['menos cuarto', '短语', '差一刻'], ['darse prisa', '短语', '赶快'], ['tener sueño', '短语', '困'],
  ['claro', 'interj.', '当然'], ['tarde', 'adv.', '晚'], ['venga', 'interj.', '来吧，快点'], ['listo, -a', 'adj.', '准备好的'],
  ['esperar', 'v.', '等待'], ['la puerta', 'n.f.', '门'], ['el minuto', 'n.m.', '分钟'],
 ]))

unit('En el instituto', '在学校',
 T('Texto A · Mi clase', '课文 A · 我的班级', [
  ['Mi instituto es grande y moderno. Tiene una biblioteca, un gimnasio y un patio con árboles.', '我的学校又大又现代。有图书馆、体育馆和种着树的操场。'],
  ['En mi clase hay veinticinco alumnos. Mi tutora se llama Carmen y enseña Lengua. Es muy paciente conmigo porque soy extranjera.', '我们班有二十五个学生。我的班主任叫卡门，教语文。因为我是外国人，她对我很有耐心。'],
  ['Mi asignatura favorita es Matemáticas, porque es fácil para mí. La más difícil es Historia: ¡hay muchas palabras nuevas!', '我最喜欢的科目是数学，因为对我来说很简单。最难的是历史：有好多生词！'],
 ], [
  ['el instituto', 'n.m.', '中学'], ['moderno, -a', 'adj.', '现代的'], ['la biblioteca', 'n.f.', '图书馆'], ['el gimnasio', 'n.m.', '体育馆，健身房'],
  ['el patio', 'n.m.', '院子，操场'], ['el árbol', 'n.m.', '树'], ['el alumno', 'n.m.', '学生'], ['la tutora', 'n.f.', '女班主任'],
  ['enseñar', 'v.', '教'], ['paciente', 'adj.', '有耐心的'], ['extranjero, -a', 'adj./n.', '外国的；外国人'], ['la asignatura', 'n.f.', '科目'],
  ['fácil', 'adj.', '容易的'], ['difícil', 'adj.', '难的'], ['la palabra', 'n.f.', '单词，词'],
 ]),
 T('Texto B · En el recreo', '课文 B · 课间休息', [
  ['Lucía: Mei, ¿tienes hambre? Yo tengo un bocadillo de queso. ¿Quieres la mitad?', '露西亚：梅，你饿吗？我有一个奶酪三明治。你要一半吗？'],
  ['Mei: ¡Gracias! Yo tengo galletas chinas. Toma, son de té verde.', '梅：谢谢！我有中国饼干。给你，是绿茶味的。'],
  ['Lucía: Mmm, ¡están riquísimas! Oye, ¿vienes esta tarde a la biblioteca? Tenemos examen de inglés el jueves.', '露西亚：嗯，太好吃了！对了，你今天下午来图书馆吗？我们周四有英语考试。'],
  ['Mei: Vale. Yo te ayudo con el inglés y tú me ayudas con la Historia.', '梅：好啊。我帮你学英语，你帮我学历史。'],
 ], [
  ['el recreo', 'n.m.', '课间休息'], ['tener hambre', '短语', '饿'], ['el bocadillo', 'n.m.', '西班牙式三明治'], ['el queso', 'n.m.', '奶酪'],
  ['la mitad', 'n.f.', '一半'], ['la galleta', 'n.f.', '饼干'], ['toma', 'interj.', '给你'], ['el té verde', 'n.m.', '绿茶'],
  ['riquísimo, -a', 'adj.', '非常好吃的'], ['el examen', 'n.m.', '考试'], ['el jueves', 'n.m.', '星期四'], ['ayudar', 'v.', '帮助'],
 ]))

unit('Música y series', '音乐和剧',
 T('Texto A · Lucía y el K-pop', '课文 A · 露西亚和 K-pop', [
  ['Lucía escucha K-pop todos los días: en el autobús, en casa y antes de dormir. Su grupo favorito es de chicas y tiene muchas canciones famosas.', '露西亚每天都听 K-pop：在公交车上、在家里、睡觉前。她最喜欢的是一个女团，有很多有名的歌。'],
  ['Los sábados, Lucía y Mei van a una academia de baile. Aprenden coreografías y graban vídeos para sus amigos.', '每周六，露西亚和梅去一家舞蹈学校。她们学编舞，录视频给朋友们看。'],
  ['El sueño de Lucía es ir a un concierto en Seúl. Por eso estudia un poco de coreano en una aplicación.', '露西亚的梦想是去首尔看演唱会。所以她在一个应用上学一点韩语。'],
 ], [
  ['escuchar', 'v.', '听'], ['el autobús', 'n.m.', '公交车'], ['antes de', 'prep.', '在……之前'], ['dormir', 'v.', '睡觉'],
  ['la canción', 'n.f.', '歌曲'], ['famoso, -a', 'adj.', '有名的'], ['la academia', 'n.f.', '培训学校'], ['aprender', 'v.', '学习，学会'],
  ['la coreografía', 'n.f.', '编舞，舞蹈动作'], ['grabar', 'v.', '录制'], ['el sueño', 'n.m.', '梦想；睡意'], ['el concierto', 'n.m.', '演唱会'],
  ['por eso', '短语', '所以'], ['la aplicación', 'n.f.', '应用程序'],
 ]),
 T('Texto B · Una serie china', '课文 B · 一部中国剧', [
  ['Mei: Lucía, ¿quieres ver una serie china conmigo? Tiene subtítulos en español.', '梅：露西亚，你想和我一起看一部中国剧吗？有西班牙语字幕。'],
  ['Lucía: ¿De qué trata?', '露西亚：讲的是什么？'],
  ['Mei: Es una historia de amor en la antigua China. Los trajes son preciosos y la música es muy bonita.', '梅：是一个发生在古代中国的爱情故事。服装很漂亮，音乐也很好听。'],
  ['Lucía: ¿Cuántos episodios tiene?', '露西亚：一共多少集？'],
  ['Mei: Cuarenta.', '梅：四十集。'],
  ['Lucía: ¡¿Cuarenta?! Bueno… vale, pero solo uno hoy.', '露西亚：四十集？！好吧……行，但今天只看一集。'],
 ], [
  ['conmigo', 'pron.', '和我一起'], ['los subtítulos', 'n.m.pl.', '字幕'], ['tratar de', 'v.', '关于，讲的是'], ['la historia de amor', 'n.f.', '爱情故事'],
  ['antiguo, -a', 'adj.', '古代的；古老的'], ['el traje', 'n.m.', '服装'], ['precioso, -a', 'adj.', '漂亮的'], ['bonito, -a', 'adj.', '好看的，好听的'],
  ['¿cuántos?', 'adj.', '多少'], ['bueno', 'interj.', '好吧'], ['solo', 'adv.', '只'], ['hoy', 'adv.', '今天'],
 ]))

unit('La ciudad y la comida', '城市和美食',
 T('Texto A · Mi barrio', '课文 A · 我的街区', [
  ['Vivo en un barrio tranquilo cerca del centro de Madrid. En mi calle hay una panadería, una farmacia y un supermercado.', '我住在马德里市中心附近一个安静的街区。我住的街上有一家面包店、一家药店和一家超市。'],
  ['Al lado de mi casa hay un parque muy grande. Los domingos mucha gente pasea allí con sus perros.', '我家旁边有一个很大的公园。每到周日，很多人带着狗在那里散步。'],
  ['Lo que más me gusta de mi barrio es la plaza: por la tarde los niños juegan y los mayores toman café en las terrazas.', '我最喜欢街区里的广场：下午孩子们在那儿玩，老人们在露天座位喝咖啡。'],
 ], [
  ['el barrio', 'n.m.', '街区'], ['tranquilo, -a', 'adj.', '安静的'], ['cerca de', 'prep.', '在……附近'], ['el centro', 'n.m.', '市中心；中心'],
  ['la calle', 'n.f.', '街道'], ['la panadería', 'n.f.', '面包店'], ['la farmacia', 'n.f.', '药店'], ['el supermercado', 'n.m.', '超市'],
  ['al lado de', 'prep.', '在……旁边'], ['el parque', 'n.m.', '公园'], ['pasear', 'v.', '散步'], ['la plaza', 'n.f.', '广场'],
  ['jugar', 'v.', '玩'], ['la terraza', 'n.f.', '露天座位；露台'],
 ]),
 T('Texto B · En la cafetería', '课文 B · 在咖啡馆', [
  ['Camarero: Buenas tardes, chicas. ¿Qué queréis tomar?', '服务员：下午好，姑娘们。你们想点什么？'],
  ['Lucía: Para mí, un chocolate con churros, por favor.', '露西亚：我要一份热巧克力配油条，谢谢。'],
  ['Mei: Yo quiero un zumo de naranja y una tostada.', '梅：我要一杯橙汁和一片烤面包。'],
  ['Camarero: Muy bien. ¿Algo más?', '服务员：好的。还要别的吗？'],
  ['Mei: No, gracias. ¿Cuánto es?', '梅：不用了，谢谢。一共多少钱？'],
  ['Camarero: Son siete euros con cincuenta.', '服务员：七欧五十。'],
  ['Lucía: Hoy pago yo, Mei. ¡Bienvenida a Madrid!', '露西亚：今天我请，梅。欢迎来到马德里！'],
 ], [
  ['el camarero', 'n.m.', '服务员'], ['buenas tardes', '短语', '下午好'], ['tomar', 'v.', '吃，喝；拿'], ['el chocolate', 'n.m.', '热巧克力；巧克力'],
  ['los churros', 'n.m.pl.', '西班牙油条'], ['por favor', '短语', '请'], ['el zumo de naranja', 'n.m.', '橙汁'], ['la tostada', 'n.f.', '烤面包片'],
  ['¿algo más?', '短语', '还要别的吗？'], ['¿cuánto es?', '短语', '多少钱？'], ['el euro', 'n.m.', '欧元'], ['pagar', 'v.', '付钱'], ['bienvenido, -a', 'adj.', '欢迎'],
 ]))

json.dump({'level': 'A1', 'intro': '跟着来马德里上学的中国女孩梅，一起认识新朋友、家人、学校和城市。', 'units': U}, open('/home/claude/examen/www/words/a1.json', 'w'), ensure_ascii=False)
print(len(U), sum(len(t['w']) for u in U for t in u['texts']))
