import json
U = []
def unit(title, zh, *texts): U.append({'n': len(U) + 1, 'title': title, 'zh': zh, 'texts': list(texts)})
def T(t, zh, paras, words): return {'t': t, 'zh': zh, 'p': paras, 'w': words}

unit('Amistad en la era digital', '数字时代的友谊',
 T('Texto A · ¿Amigos de verdad?', '课文 A · 真正的朋友？', [
  ['Mei tiene más de trescientos seguidores en sus redes sociales, pero si le preguntas cuántos amigos de verdad tiene, se lo piensa un poco y dice: «Cuatro o cinco».', '梅在社交网络上有三百多个关注者，但如果你问她有几个真正的朋友，她会想一想，说：“四五个吧。”'],
  ['Según muchos psicólogos, es normal que los adolescentes tengan cientos de contactos y, al mismo tiempo, se sientan solos. Las redes facilitan la comunicación, pero no sustituyen las conversaciones cara a cara.', '许多心理学家认为，青少年拥有几百个联系人却同时感到孤独，这是很正常的。社交网络让交流更方便，但无法取代面对面的谈话。'],
  ['Mei lo tiene claro: «Una amiga de verdad es la que te llama cuando ve que algo va mal, aunque no hayas publicado nada». Para ella, esa persona es Lucía.', '梅很清楚：“真正的朋友，是即使你什么都没发，她看出你不对劲也会给你打电话的人。”对她来说，这个人就是露西亚。'],
 ], [
  ['el seguidor', 'n.m.', '关注者，粉丝'], ['las redes sociales', 'n.f.pl.', '社交网络'], ['de verdad', '短语', '真正的'], ['pensárselo', 'v.', '考虑一下'],
  ['el adolescente', 'n.m.', '青少年'], ['el contacto', 'n.m.', '联系人；接触'], ['al mismo tiempo', '短语', '同时'], ['sentirse solo, -a', '短语', '感到孤独'],
  ['facilitar', 'v.', '使便利'], ['sustituir', 'v.', '替代'], ['cara a cara', '短语', '面对面'], ['tenerlo claro', '短语', '很清楚'], ['publicar', 'v.', '发布'],
 ]),
 T('Texto B · Un malentendido', '课文 B · 一场误会', [
  ['Lucía: Mei, ¿estás enfadada conmigo? Ayer no contestaste a mis mensajes.', '露西亚：梅，你在生我的气吗？昨天你没回我消息。'],
  ['Mei: No, qué va. Es que vi en el grupo que habías quedado con las demás y no me habías dicho nada.', '梅：没有啦。只是我在群里看到你和其他人约好了，却什么都没跟我说。'],
  ['Lucía: ¡Pero si te escribí por privado! Seguro que no lo viste.', '露西亚：可是我私信你了呀！你肯定没看到。'],
  ['Mei: A ver… ¡Es verdad! Lo tenía silenciado. Perdona, me sentí un poco excluida.', '梅：我看看……真的！我把它设成免打扰了。抱歉，我当时觉得有点被冷落了。'],
  ['Lucía: No pasa nada. La próxima vez, pregúntame directamente, ¿vale? Es mejor que imaginarse cosas.', '露西亚：没关系。下次直接问我，好吗？总比胡思乱想好。'],
 ], [
  ['el malentendido', 'n.m.', '误会'], ['enfadado, -a', 'adj.', '生气的'], ['contestar', 'v.', '回复，回答'], ['¡qué va!', '短语', '哪里的话！才不是！'],
  ['quedar con', '短语', '和……约好'], ['por privado', '短语', '私信'], ['silenciar', 'v.', '设为静音'], ['perdona', 'interj.', '抱歉'],
  ['excluido, -a', 'adj.', '被排除在外的'], ['no pasa nada', '短语', '没关系'], ['directamente', 'adv.', '直接地'], ['imaginarse', 'v.', '想象，胡思乱想'],
 ]))

unit('El medio ambiente', '环境',
 T('Texto A · Un instituto sin plástico', '课文 A · 无塑料学校', [
  ['El año pasado, el instituto de Mei puso en marcha un proyecto llamado «Cero plástico». La idea surgió de un grupo de estudiantes que estaban preocupados por la cantidad de botellas que se tiraban cada día.', '去年，梅的学校启动了一个名为“零塑料”的项目。这个主意来自一群学生，他们担心每天被扔掉的塑料瓶太多了。'],
  ['Primero instalaron fuentes de agua en los pasillos y pidieron a todos que trajeran su propia botella. Después, la cafetería dejó de vender productos envueltos en plástico.', '他们先在走廊里装了饮水机，并请大家自带水瓶。后来，食堂不再出售用塑料包装的商品。'],
  ['Al principio hubo quejas, pero en seis meses los residuos se redujeron casi a la mitad. «Si cada uno hace un pequeño esfuerzo, el resultado es enorme», explica la directora.', '一开始有人抱怨，但六个月里垃圾减少了将近一半。“如果每个人都付出一点小小的努力，结果就会非常可观，”校长解释道。'],
 ], [
  ['poner en marcha', '短语', '启动'], ['el proyecto', 'n.m.', '项目'], ['surgir', 'v.', '产生，出现'], ['preocupado, -a', 'adj.', '担心的'],
  ['la cantidad', 'n.f.', '数量'], ['tirar', 'v.', '扔'], ['instalar', 'v.', '安装'], ['la fuente', 'n.f.', '饮水机；泉；来源'],
  ['el pasillo', 'n.m.', '走廊'], ['dejar de', '短语', '停止做……'], ['envuelto, -a', 'adj.', '包装着的'], ['la queja', 'n.f.', '抱怨'],
  ['los residuos', 'n.m.pl.', '废弃物，垃圾'], ['reducirse', 'v.', '减少'], ['el esfuerzo', 'n.m.', '努力'],
 ]),
 T('Texto B · Debate en clase', '课文 B · 课堂辩论', [
  ['Profesora: Hoy vamos a debatir: ¿deberían prohibirse los coches en el centro de las ciudades?', '老师：今天我们来辩论：城市中心是否应该禁止汽车？'],
  ['Leo: Yo estoy a favor. Habría menos contaminación y menos ruido, y la gente caminaría más.', '莱奥：我赞成。这样污染和噪音会少一些，人们也会多走路。'],
  ['Lucía: No estoy de acuerdo del todo. Hay personas mayores o con discapacidad que necesitan el coche.', '露西亚：我不完全同意。有些老人或残障人士需要开车。'],
  ['Mei: Quizá la solución sea mejorar el transporte público para que nadie dependa del coche.', '梅：也许解决办法是改善公共交通，让大家都不必依赖汽车。'],
  ['Profesora: Muy bien. Fijaos en que Mei no elige un lado, sino que propone una alternativa. Eso también es argumentar.', '老师：很好。注意，梅没有选边站，而是提出了另一种方案。这也是一种论证。'],
 ], [
  ['debatir', 'v.', '辩论'], ['prohibir', 'v.', '禁止'], ['estar a favor', '短语', '赞成'], ['la contaminación', 'n.f.', '污染'],
  ['el ruido', 'n.m.', '噪音'], ['estar de acuerdo', '短语', '同意'], ['del todo', '短语', '完全'], ['la discapacidad', 'n.f.', '残障'],
  ['el transporte público', 'n.m.', '公共交通'], ['depender de', 'v.', '依赖'], ['fijarse en', 'v.', '注意'], ['proponer', 'v.', '提出'],
  ['la alternativa', 'n.f.', '替代方案'], ['argumentar', 'v.', '论证'],
 ]))

unit('El mundo laboral', '职场初体验',
 T('Texto A · Mis primeras prácticas', '课文 A · 我的第一次实习', [
  ['Este verano Leo hizo dos semanas de prácticas en una pequeña empresa de diseño gráfico. Al principio estaba muy nervioso porque nunca había trabajado en una oficina.', '今年夏天，莱奥在一家小型平面设计公司实习了两周。一开始他很紧张，因为他从来没在办公室工作过。'],
  ['Su jefa, Marta, le encargó tareas sencillas: ordenar archivos, preparar presentaciones y asistir a reuniones con clientes. Poco a poco le dejaron colaborar en el diseño de un cartel para un festival.', '他的上司玛尔塔交给他一些简单的任务：整理文件、准备演示文稿、参加和客户的会议。渐渐地，他们让他参与为一个音乐节设计海报。'],
  ['«Lo que más aprendí fue a trabajar en equipo y a aceptar las críticas», cuenta Leo. Ahora tiene claro que quiere estudiar Bellas Artes.', '“我学到最多的是团队合作和接受批评，”莱奥说。现在他很确定，自己想读美术专业。'],
 ], [
  ['las prácticas', 'n.f.pl.', '实习'], ['el diseño gráfico', 'n.m.', '平面设计'], ['nervioso, -a', 'adj.', '紧张的'], ['la jefa', 'n.f.', '女上司'],
  ['encargar', 'v.', '委托，交代'], ['la tarea', 'n.f.', '任务'], ['ordenar', 'v.', '整理'], ['el archivo', 'n.m.', '文件，档案'],
  ['asistir a', 'v.', '出席'], ['el cliente', 'n.m.', '客户'], ['colaborar', 'v.', '合作，参与'], ['el cartel', 'n.m.', '海报'],
  ['trabajar en equipo', '短语', '团队合作'], ['la crítica', 'n.f.', '批评；评论'], ['las Bellas Artes', 'n.f.pl.', '美术'],
 ]),
 T('Texto B · La entrevista', '课文 B · 面试', [
  ['Entrevistadora: Buenos días, Mei. ¿Por qué quieres trabajar en nuestra librería este verano?', '面试官：早上好，梅。你为什么想今年夏天在我们书店工作？'],
  ['Mei: Porque me encanta leer y me gustaría ganar experiencia atendiendo al público.', '梅：因为我很喜欢读书，也想积累一些接待顾客的经验。'],
  ['Entrevistadora: ¿Cuáles son tus puntos fuertes?', '面试官：你的优点是什么？'],
  ['Mei: Soy responsable y organizada. Además, hablo chino, inglés y español, así que podría atender a turistas.', '梅：我很负责，做事有条理。另外，我会说中文、英语和西班牙语，所以可以接待游客。'],
  ['Entrevistadora: ¿Y algún punto débil?', '面试官：那缺点呢？'],
  ['Mei: A veces soy demasiado perfeccionista, pero estoy aprendiendo a gestionar mejor el tiempo.', '梅：有时我太追求完美了，但我正在学着更好地管理时间。'],
  ['Entrevistadora: Muy bien. Te llamaremos la semana que viene.', '面试官：很好。我们下周给你打电话。'],
 ], [
  ['la entrevista', 'n.f.', '面试；采访'], ['la librería', 'n.f.', '书店'], ['ganar experiencia', '短语', '积累经验'], ['atender', 'v.', '接待，照顾'],
  ['el público', 'n.m.', '公众，顾客'], ['el punto fuerte', 'n.m.', '优点'], ['responsable', 'adj.', '负责的'], ['organizado, -a', 'adj.', '有条理的'],
  ['el turista', 'n.m.', '游客'], ['el punto débil', 'n.m.', '缺点'], ['perfeccionista', 'adj.', '完美主义的'], ['gestionar', 'v.', '管理'],
 ]))

unit('Cultura pop', '流行文化',
 T('Texto A · Más allá de las fronteras', '课文 A · 跨越国界', [
  ['Hace veinte años, pocos jóvenes españoles conocían la música coreana o las series chinas. Hoy, en cambio, es habitual ver a adolescentes que aprenden coreano o chino para entender a sus artistas favoritos.', '二十年前，很少有西班牙年轻人知道韩国音乐或中国电视剧。而今天，常常能看到青少年为了听懂自己喜欢的艺人而学习韩语或中文。'],
  ['Los expertos señalan varios motivos: las plataformas de streaming, que ofrecen contenido subtitulado en muchos idiomas; las redes sociales, donde los fans traducen y comparten vídeos; y la calidad de las producciones.', '专家指出了几个原因：流媒体平台提供多种语言字幕的内容；社交网络上粉丝们翻译并分享视频；还有作品本身的质量。'],
  ['Para Lucía hay otra razón: «Cuando te gusta algo de verdad, el idioma deja de ser una barrera y se convierte en una puerta».', '对露西亚来说还有一个原因：“当你真心喜欢一样东西时，语言就不再是障碍，而变成了一扇门。”'],
 ], [
  ['más allá de', '短语', '超越'], ['la frontera', 'n.f.', '边界，国界'], ['en cambio', '短语', '相反，然而'], ['habitual', 'adj.', '常见的'],
  ['señalar', 'v.', '指出'], ['el motivo', 'n.m.', '原因'], ['la plataforma', 'n.f.', '平台'], ['ofrecer', 'v.', '提供'],
  ['subtitulado, -a', 'adj.', '带字幕的'], ['traducir', 'v.', '翻译'], ['compartir', 'v.', '分享'], ['la producción', 'n.f.', '作品；制作'],
  ['la barrera', 'n.f.', '障碍'], ['convertirse en', 'v.', '变成'],
 ]),
 T('Texto B · Mi reseña', '课文 B · 我的剧评', [
  ['Leo ha escrito una reseña para la revista del instituto:', '莱奥为校刊写了一篇剧评：'],
  ['«Acabo de terminar una serie china de época y tengo que admitir que me ha sorprendido. La trama es compleja pero se sigue sin problema, y los personajes secundarios están tan bien construidos como los protagonistas.', '“我刚看完一部中国古装剧，不得不承认它让我很惊喜。情节复杂，但跟起来毫无困难；配角和主角塑造得一样好。'],
  ['Lo único que no me ha convencido es el ritmo de los primeros episodios, que es un poco lento. Aun así, os la recomiendo: si tenéis paciencia, al final no podréis dejar de verla. Mi nota: ocho sobre diez.»', '唯一让我不太满意的是前几集的节奏，有点慢。尽管如此，我还是推荐给大家：只要有耐心，到最后你们会停不下来。我的评分：8 分（满分 10 分）。”'],
 ], [
  ['la reseña', 'n.f.', '评论文章'], ['la revista', 'n.f.', '杂志'], ['acabar de', '短语', '刚刚做完'], ['de época', '短语', '古装的，时代背景的'],
  ['admitir', 'v.', '承认'], ['la trama', 'n.f.', '情节'], ['complejo, -a', 'adj.', '复杂的'], ['el personaje secundario', 'n.m.', '配角'],
  ['construido, -a', 'adj.', '塑造的；建造的'], ['convencer', 'v.', '使信服，使满意'], ['el ritmo', 'n.m.', '节奏'], ['aun así', '短语', '尽管如此'], ['la nota', 'n.f.', '分数'],
 ]))

unit('Entre dos culturas', '在两种文化之间',
 T('Texto A · Choque cultural', '课文 A · 文化冲击', [
  ['Cuando Mei llegó a Madrid, muchas cosas le parecían extrañas. Le sorprendía que la gente se diera dos besos al saludarse, aunque no se conociera, y que se cenara a las diez de la noche.', '梅刚到马德里时，很多事都让她觉得奇怪。她很惊讶人们见面打招呼会互贴两下脸颊，即使彼此不认识；也很惊讶晚上十点才吃晚饭。'],
  ['También le costó acostumbrarse a que sus compañeros interrumpieran al profesor para dar su opinión. En China, en su antiguo colegio, eso no era habitual.', '她也花了不少时间才习惯同学们为了发表意见而打断老师。在中国，在她以前的学校里，这种情况并不常见。'],
  ['Ahora, tres años después, a veces se da cuenta de que piensa como una madrileña. «No he perdido mis raíces», dice, «pero he ganado otra forma de ver el mundo».', '现在，三年过去了，她有时会发现自己像个马德里人一样思考。“我没有丢掉自己的根，”她说，“但我多了一种看世界的方式。”'],
 ], [
  ['el choque cultural', 'n.m.', '文化冲击'], ['extraño, -a', 'adj.', '奇怪的'], ['el beso', 'n.m.', '吻（贴面礼）'], ['saludarse', 'v.', '互相打招呼'],
  ['costar', 'v.', '使费劲'], ['acostumbrarse a', 'v.', '习惯于'], ['interrumpir', 'v.', '打断'], ['la opinión', 'n.f.', '意见'],
  ['antiguo, -a', 'adj.', '以前的；古老的'], ['darse cuenta de', '短语', '意识到'], ['madrileño, -a', 'adj./n.', '马德里的；马德里人'], ['las raíces', 'n.f.pl.', '根'],
 ]),
 T('Texto B · Carta a mi abuela', '课文 B · 给奶奶的信', [
  ['Querida abuela: Hace mucho que no te escribo y lo siento. Este curso ha sido muy intenso: he tenido muchos exámenes y he empezado a dar clases de chino a niños españoles los sábados.', '亲爱的奶奶：好久没给您写信了，对不起。这学期特别忙：我考了很多试，还开始每周六给西班牙小朋友上中文课。'],
  ['Me hace gracia que me pregunten si en China todos sabemos kung-fu, pero me encanta ver cómo se esfuerzan por pronunciar bien los tonos.', '他们问我是不是所有中国人都会功夫，我觉得很好笑；但看到他们努力把声调念准，我特别开心。'],
  ['Te echo mucho de menos. Mamá dice que en verano iremos a Shanghái. Ojalá podamos ir juntas al mercado como cuando era pequeña. Un abrazo muy fuerte, Mei.', '我很想您。妈妈说夏天我们会回上海。真希望我们能像我小时候那样一起去菜市场。紧紧拥抱您，梅。'],
 ], [
  ['hace mucho que', '短语', '已经很久……'], ['intenso, -a', 'adj.', '紧张的，充实的'], ['dar clases', '短语', '上课，教课'], ['hacer gracia', '短语', '使觉得好笑'],
  ['esforzarse', 'v.', '努力'], ['pronunciar', 'v.', '发音'], ['el tono', 'n.m.', '声调；语气'], ['ojalá', 'interj.', '但愿'],
  ['el mercado', 'n.m.', '市场'], ['el abrazo', 'n.m.', '拥抱'],
 ]))

unit('Ayudar a los demás', '帮助他人',
 T('Texto A · Un verano diferente', '课文 A · 不一样的夏天', [
  ['En julio, Lucía decidió hacer un voluntariado en un banco de alimentos de su barrio. Cada mañana clasificaba los productos que donaban los supermercados y preparaba cajas para las familias que lo necesitaban.', '七月，露西亚决定去她街区的食物银行做志愿者。每天早上，她给超市捐赠的物品分类，并为有需要的家庭准备食物箱。'],
  ['Al principio pensaba que sería un trabajo aburrido, pero pronto cambió de opinión. Conoció a voluntarios de todas las edades y escuchó historias que nunca habría imaginado.', '一开始她以为这份工作会很无聊，但很快她就改变了看法。她认识了各个年龄段的志愿者，听到了许多她从未想象过的故事。'],
  ['«Me di cuenta de que cualquiera puede pasar por un mal momento», explica. «Desde entonces valoro mucho más lo que tengo y procuro no desperdiciar comida».', '“我意识到，任何人都可能经历困难时期，”她解释道，“从那以后，我更加珍惜自己拥有的东西，也尽量不浪费食物。”'],
 ], [
  ['el voluntariado', 'n.m.', '志愿服务'], ['el banco de alimentos', 'n.m.', '食物银行'], ['clasificar', 'v.', '分类'], ['donar', 'v.', '捐赠'],
  ['la caja', 'n.f.', '箱子'], ['aburrido, -a', 'adj.', '无聊的'], ['cambiar de opinión', '短语', '改变看法'], ['la edad', 'n.f.', '年龄'],
  ['cualquiera', 'pron.', '任何人'], ['el mal momento', 'n.m.', '困难时期'], ['valorar', 'v.', '珍惜，重视'], ['procurar', 'v.', '尽量'], ['desperdiciar', 'v.', '浪费'],
 ]),
 T('Texto B · Hablamos con una voluntaria', '课文 B · 采访一位志愿者', [
  ['Revista: Carmen, lleva usted quince años como voluntaria. ¿Qué la motivó a empezar?', '杂志：卡门，您做志愿者已经十五年了。是什么促使您开始的？'],
  ['Carmen: Cuando me jubilé, tenía mucho tiempo libre y me sentía inútil. Una vecina me propuso acompañarla un día, y ya no lo dejé.', '卡门：我退休的时候，空闲时间很多，觉得自己没什么用。一位邻居建议我陪她去一天，之后我就再也没离开过。'],
  ['Revista: ¿Qué le diría a un joven que duda si hacerse voluntario?', '杂志：对一个犹豫要不要当志愿者的年轻人，您会说什么？'],
  ['Carmen: Que no espere a tener mucho tiempo. Con dos horas a la semana ya se puede ayudar. Y que no lo haga solo por los demás: a uno mismo también le cambia la vida.', '卡门：不要等到有很多时间再去做。每周两小时就已经能帮上忙了。而且不要只是为了别人去做：它也会改变你自己的生活。'],
 ], [
  ['llevar + tiempo', '短语', '已经持续……（时间）'], ['motivar', 'v.', '激励，促使'], ['jubilarse', 'v.', '退休'], ['el tiempo libre', 'n.m.', '空闲时间'],
  ['inútil', 'adj.', '无用的'], ['la vecina', 'n.f.', '女邻居'], ['acompañar', 'v.', '陪伴'], ['dudar', 'v.', '犹豫；怀疑'],
  ['hacerse', 'v.', '成为'], ['uno mismo', 'pron.', '自己'],
 ]))

json.dump({'level': 'B1', 'intro': '梅和朋友们长大了：友谊、环境、实习、流行文化、文化差异和志愿服务。', 'units': U}, open('/home/claude/examen/www/words/b1.json', 'w'), ensure_ascii=False)
print(len(U), sum(len(t['w']) for u in U for t in u['texts']))
