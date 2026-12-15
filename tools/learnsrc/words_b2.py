import json
U = []
def unit(title, zh, *texts): U.append({'n': len(U) + 1, 'title': title, 'zh': zh, 'texts': list(texts)})
def T(t, zh, paras, words): return {'t': t, 'zh': zh, 'p': paras, 'w': words}

unit('Identidad', '身份认同',
 T('Texto A · ¿De dónde soy?', '课文 A · 我来自哪里？', [
  ['Cada vez que alguien me pregunta de dónde soy, dudo antes de responder. Nací en Shanghái, pero llevo casi cinco años en Madrid. Sueño en dos idiomas y, cuando estoy en China, me echan de menos mis amigos españoles; cuando estoy aquí, añoro el olor de las calles de mi infancia.', '每次有人问我来自哪里，我回答前都会犹豫。我出生在上海，但在马德里已经快五年了。我用两种语言做梦；在中国时，西班牙的朋友们想念我；在这里时，我又怀念童年街道的气味。'],
  ['Durante un tiempo sentí que no pertenecía a ningún sitio, como si tuviera que elegir entre dos versiones de mí misma. Sin embargo, con los años he comprendido que la identidad no es una caja cerrada, sino algo que se construye.', '有一段时间，我觉得自己哪里都不属于，好像必须在两个版本的自己之间做选择。然而，随着时间推移，我明白了身份不是一个封闭的盒子，而是一种不断构建的东西。'],
  ['Hoy, si me preguntan, contesto con una sonrisa: «Soy de los dos sitios». Y lo digo sin pedir perdón.', '如今，如果有人问我，我会笑着回答：“我两个地方都是。”而且我说得理直气壮。'],
 ], [
  ['dudar', 'v.', '犹豫'], ['llevar + tiempo + en', '短语', '在某地已经……'], ['añorar', 'v.', '怀念'], ['el olor', 'n.m.', '气味'],
  ['pertenecer a', 'v.', '属于'], ['como si', '短语', '好像（+ 虚拟式过去时）'], ['elegir', 'v.', '选择'], ['comprender', 'v.', '明白，理解'],
  ['la identidad', 'n.f.', '身份，认同'], ['construirse', 'v.', '被构建'], ['la sonrisa', 'n.f.', '微笑'], ['pedir perdón', '短语', '道歉'],
 ]),
 T('Texto B · En la radio', '课文 B · 电台访谈', [
  ['Locutor: Hoy hablamos con jóvenes que han crecido entre dos culturas. Mei, ¿te has sentido alguna vez discriminada?', '主持人：今天我们和在两种文化之间成长的年轻人聊聊。梅，你曾经感到被歧视吗？'],
  ['Mei: Discriminada, no tanto. Lo que me molesta más son los estereotipos, aunque sean «positivos». Que den por hecho que soy buena en matemáticas solo por ser china, por ejemplo.', '梅：被歧视倒不算太多。更让我烦的是刻板印象，哪怕是“正面”的。比如，仅仅因为我是中国人，就理所当然地认为我数学好。'],
  ['Locutor: ¿Y cómo reaccionas?', '主持人：那你怎么回应？'],
  ['Mei: Depende. Si es una broma sin mala intención, me lo tomo con humor. Si no, intento explicar por qué ese comentario puede hacer daño. Creo que la mayoría de la gente no lo hace a propósito.', '梅：看情况。如果是没有恶意的玩笑，我就一笑了之。如果不是，我会试着解释为什么那种话会伤人。我觉得大多数人并不是故意的。'],
 ], [
  ['el locutor', 'n.m.', '播音员，主持人'], ['crecer', 'v.', '成长'], ['discriminado, -a', 'adj.', '受歧视的'], ['el estereotipo', 'n.m.', '刻板印象'],
  ['dar por hecho', '短语', '想当然地认为'], ['reaccionar', 'v.', '反应'], ['depender', 'v.', '取决于，看情况'], ['la intención', 'n.f.', '意图'],
  ['tomarse con humor', '短语', '一笑置之'], ['el comentario', 'n.m.', '评论，言论'], ['hacer daño', '短语', '伤害'], ['a propósito', '短语', '故意地'],
 ]))

unit('Tecnología y creatividad', '科技与创造力',
 T('Texto A · ¿Puede crear una máquina?', '课文 A · 机器能创作吗？', [
  ['En los últimos años, los programas de inteligencia artificial han aprendido a escribir poemas, componer canciones e incluso imitar la voz de cantantes famosos. Para algunos, se trata de una herramienta fascinante; para otros, de una amenaza para los artistas.', '近几年，人工智能程序学会了写诗、作曲，甚至模仿知名歌手的声音。对一些人来说，这是一种令人着迷的工具；对另一些人来说，这是对艺术家的威胁。'],
  ['El debate no es solo técnico, sino también ético: ¿a quién pertenece una obra creada con ayuda de una máquina? ¿Es justo que se entrene a estos programas con trabajos de artistas que no han dado su permiso?', '这场争论不仅是技术层面的，也是伦理层面的：借助机器创作的作品归谁所有？用未经艺术家许可的作品来训练这些程序，公平吗？'],
  ['Muchos expertos coinciden en que la tecnología puede ampliar la creatividad humana, siempre que se use con transparencia y respeto. Lo que difícilmente podrá reemplazar es la experiencia vital que hay detrás de cada obra.', '许多专家一致认为，只要使用时透明、尊重他人，科技可以拓展人类的创造力。但它很难取代的，是每件作品背后的人生经历。'],
 ], [
  ['la inteligencia artificial', 'n.f.', '人工智能'], ['componer', 'v.', '作曲；组成'], ['imitar', 'v.', '模仿'], ['la herramienta', 'n.f.', '工具'],
  ['fascinante', 'adj.', '令人着迷的'], ['la amenaza', 'n.f.', '威胁'], ['ético, -a', 'adj.', '伦理的'], ['la obra', 'n.f.', '作品'],
  ['entrenar', 'v.', '训练'], ['el permiso', 'n.m.', '许可'], ['coincidir en', 'v.', '一致认为'], ['ampliar', 'v.', '扩大'],
  ['siempre que', '连词', '只要（+ 虚拟式）'], ['la transparencia', 'n.f.', '透明'], ['reemplazar', 'v.', '取代'],
 ]),
 T('Texto B · Una reclamación formal', '课文 B · 正式投诉信', [
  ['Estimados señores:', '尊敬的先生们/女士们：'],
  ['Me dirijo a ustedes para presentar una reclamación sobre las entradas que adquirí en su página web el pasado 3 de marzo para un concierto en Madrid. A pesar de haber realizado el pago correctamente, no he recibido ningún correo de confirmación ni las entradas.', '我写信是为了就我于 3 月 3 日在贵网站购买的马德里演唱会门票提出投诉。尽管我已经成功付款，但至今没有收到任何确认邮件，也没有收到门票。'],
  ['He intentado contactar con su servicio de atención al cliente en varias ocasiones, sin obtener respuesta. Por ello, les solicito que me envíen las entradas o, en su defecto, que me devuelvan el importe íntegro en un plazo de siete días.', '我曾多次尝试联系贵公司客服，均未得到回复。因此，我请求贵方将门票寄给我；如无法做到，请在七天内全额退款。'],
  ['Quedo a la espera de su respuesta. Atentamente, Lucía Gómez.', '静候回复。此致，露西亚·戈麦斯。'],
 ], [
  ['estimado, -a', 'adj.', '尊敬的'], ['dirigirse a', 'v.', '致函，对……说话'], ['la reclamación', 'n.f.', '投诉，索赔'], ['adquirir', 'v.', '购买，获得'],
  ['realizar', 'v.', '进行，完成'], ['la confirmación', 'n.f.', '确认'], ['la atención al cliente', 'n.f.', '客服'], ['la ocasión', 'n.f.', '次，场合'],
  ['solicitar', 'v.', '请求，申请'], ['en su defecto', '短语', '如若不能'], ['el importe', 'n.m.', '金额'], ['íntegro, -a', 'adj.', '全部的'],
  ['el plazo', 'n.m.', '期限'], ['atentamente', 'adv.', '此致（信件结尾）'],
 ]))

unit('Detrás de la pantalla', '屏幕背后',
 T('Texto A · El precio de la fama', '课文 A · 成名的代价', [
  ['Desde fuera, la vida de los ídolos parece perfecta: conciertos multitudinarios, ropa de diseño y millones de seguidores. Sin embargo, detrás de esa imagen hay años de formación exigente, horarios agotadores y una presión constante por no cometer errores.', '从外面看，偶像的生活似乎很完美：万人演唱会、名牌服装、数百万粉丝。然而，在这种形象背后，是多年严苛的训练、令人筋疲力尽的日程，以及不能犯错的持续压力。'],
  ['En los últimos años, varios artistas han hablado abiertamente de la ansiedad y del agotamiento. Gracias a ello, cada vez más agencias ofrecen apoyo psicológico y periodos de descanso.', '近年来，一些艺人公开谈论焦虑和倦怠。正因如此，越来越多的经纪公司开始提供心理支持和休息期。'],
  ['Los fans también tienen un papel importante. Respetar la vida privada de los artistas y no difundir rumores es, según los especialistas, una forma de cuidarlos.', '粉丝也扮演着重要角色。专家认为，尊重艺人的私生活、不传播谣言，就是关心他们的一种方式。'],
 ], [
  ['la fama', 'n.f.', '名气'], ['multitudinario, -a', 'adj.', '人山人海的'], ['de diseño', '短语', '名牌的，设计款的'], ['la formación', 'n.f.', '培训'],
  ['exigente', 'adj.', '严格的'], ['agotador, -a', 'adj.', '令人筋疲力尽的'], ['la presión', 'n.f.', '压力'], ['abiertamente', 'adv.', '公开地'],
  ['la ansiedad', 'n.f.', '焦虑'], ['el agotamiento', 'n.m.', '倦怠，疲惫'], ['el papel', 'n.m.', '角色，作用'], ['la vida privada', 'n.f.', '私生活'],
  ['difundir', 'v.', '传播'], ['el rumor', 'n.m.', '谣言'],
 ]),
 T('Texto B · Traducir series', '课文 B · 翻译剧集', [
  ['Revista: Usted traduce subtítulos de series chinas al español. ¿Cuál es la mayor dificultad?', '杂志：您把中国剧的字幕翻译成西班牙语。最大的难点是什么？'],
  ['Traductora: Sin duda, el espacio. Un subtítulo no puede tener más de dos líneas y debe leerse en pocos segundos, así que a menudo hay que resumir sin traicionar el sentido.', '译者：毫无疑问是篇幅。一条字幕不能超过两行，而且要在几秒内读完，所以常常要在不背离原意的前提下压缩。'],
  ['Revista: ¿Y los juegos de palabras o las expresiones antiguas?', '杂志：那双关语或古代用语呢？'],
  ['Traductora: Ahí está la parte creativa. Si traduzco literalmente un proverbio chino, el espectador español no lo entendería. Busco un equivalente que produzca el mismo efecto, aunque las palabras sean distintas.', '译者：这正是有创造性的部分。如果我把一句中国谚语直译，西班牙观众是看不懂的。我会找一个能产生同样效果的对应说法，哪怕用词不同。'],
 ], [
  ['el subtítulo', 'n.m.', '字幕'], ['sin duda', '短语', '毫无疑问'], ['la línea', 'n.f.', '行'], ['a menudo', '短语', '经常'],
  ['resumir', 'v.', '概括，压缩'], ['traicionar', 'v.', '背叛；歪曲'], ['el sentido', 'n.m.', '意思'], ['el juego de palabras', 'n.m.', '文字游戏，双关'],
  ['literalmente', 'adv.', '字面上地'], ['el proverbio', 'n.m.', '谚语'], ['el espectador', 'n.m.', '观众'], ['el equivalente', 'n.m.', '对等物'], ['el efecto', 'n.m.', '效果'],
 ]))

unit('Educación', '教育',
 T('Texto A · ¿Deberes, sí o no?', '课文 A · 要不要留作业？', [
  ['Pocos temas generan tanta polémica entre familias y profesores como los deberes. Quienes los defienden sostienen que fomentan la responsabilidad y ayudan a consolidar lo aprendido en clase.', '很少有话题能像家庭作业一样，在家长和老师之间引发如此多的争论。支持者认为，作业能培养责任感，有助于巩固课堂所学。'],
  ['Sus detractores, en cambio, advierten de que un exceso de tareas reduce el tiempo de descanso, de juego y de convivencia familiar, y que aumenta las desigualdades, ya que no todos los alumnos cuentan con ayuda en casa.', '而反对者则警告说，作业过多会挤占休息、玩耍和家庭相处的时间，并加剧不平等，因为并不是所有学生在家都能得到帮助。'],
  ['Entre ambas posturas, cada vez más centros apuestan por una solución intermedia: menos deberes, pero más útiles, como leer por placer o realizar pequeños proyectos que conecten la escuela con la vida real.', '在这两种立场之间，越来越多的学校选择折中方案：作业少一些，但更有用，比如为兴趣而阅读，或做一些把学校和现实生活联系起来的小项目。'],
 ], [
  ['generar', 'v.', '产生，引起'], ['la polémica', 'n.f.', '争论'], ['defender', 'v.', '支持，捍卫'], ['sostener', 'v.', '主张'],
  ['fomentar', 'v.', '促进，培养'], ['consolidar', 'v.', '巩固'], ['el detractor', 'n.m.', '反对者'], ['advertir', 'v.', '警告'],
  ['el exceso', 'n.m.', '过量'], ['la convivencia', 'n.f.', '共同生活'], ['la desigualdad', 'n.f.', '不平等'], ['contar con', 'v.', '拥有，依靠'],
  ['la postura', 'n.f.', '立场'], ['apostar por', 'v.', '选择，押注于'], ['intermedio, -a', 'adj.', '中间的，折中的'],
 ]),
 T('Texto B · Carta a la directora', '课文 B · 致校长的信', [
  ['Estimada directora:', '尊敬的校长：'],
  ['Le escribo en nombre del consejo de estudiantes para proponerle una iniciativa. Nos gustaría que el instituto creara un club de idiomas en el que los alumnos de origen extranjero pudieran enseñar su lengua materna a sus compañeros.', '我代表学生会写信，向您提出一项倡议。我们希望学校成立一个语言俱乐部，让外国背景的学生能把自己的母语教给同学们。'],
  ['Creemos que esta actividad favorecería la integración y permitiría que todos valoráramos la diversidad del centro. Además, no supondría ningún coste, ya que los propios estudiantes se encargarían de organizarlo.', '我们相信这项活动会促进融合，让大家都更珍视学校的多元性。此外，它不会产生任何费用，因为将由学生自己负责组织。'],
  ['Le agradeceríamos que nos concediera una reunión para presentarle el proyecto con más detalle. Un cordial saludo, Mei Chen.', '如果您能安排一次会面，让我们更详细地介绍这个项目，我们将不胜感激。致以诚挚的问候，陈梅。'],
 ], [
  ['en nombre de', '短语', '代表'], ['el consejo de estudiantes', 'n.m.', '学生会'], ['la iniciativa', 'n.f.', '倡议'], ['de origen', '短语', '……出身的'],
  ['la lengua materna', 'n.f.', '母语'], ['favorecer', 'v.', '有利于'], ['la integración', 'n.f.', '融合'], ['la diversidad', 'n.f.', '多样性'],
  ['suponer', 'v.', '意味着，带来'], ['el coste', 'n.m.', '费用'], ['encargarse de', 'v.', '负责'], ['agradecer', 'v.', '感谢'],
  ['conceder', 'v.', '给予，同意'], ['cordial', 'adj.', '诚挚的'],
 ]))

unit('La ciudad que cambia', '变化中的城市',
 T('Texto A · Turismo y vivienda', '课文 A · 旅游与住房', [
  ['El barrio de Lucía, en el centro de Madrid, ha cambiado mucho en la última década. Donde antes había tiendas de toda la vida, ahora abundan los cafés de moda y los pisos turísticos.', '露西亚住在马德里市中心的街区，在过去十年里变化很大。从前那些老字号小店的地方，如今到处是网红咖啡馆和旅游短租公寓。'],
  ['Para algunos vecinos, el turismo ha traído dinero y vida a la zona. Para otros, ha provocado una subida de los alquileres tan fuerte que muchas familias se han visto obligadas a mudarse a las afueras.', '对一些居民来说，旅游给这一带带来了钱和活力。对另一些人来说，它导致房租大幅上涨，以至于很多家庭被迫搬到郊区。'],
  ['Las autoridades estudian medidas para limitar los pisos turísticos sin perjudicar a la economía local. El reto es encontrar un equilibrio entre recibir visitantes y que los barrios sigan siendo lugares donde se pueda vivir.', '政府正在研究限制旅游短租公寓的措施，同时不损害当地经济。挑战在于找到平衡：既能接待游客，又能让街区依然是适合居住的地方。'],
 ], [
  ['la vivienda', 'n.f.', '住房'], ['la década', 'n.f.', '十年'], ['de toda la vida', '短语', '老字号的，一直以来的'], ['abundar', 'v.', '大量存在'],
  ['de moda', '短语', '流行的'], ['el piso turístico', 'n.m.', '旅游短租公寓'], ['provocar', 'v.', '引起'], ['la subida', 'n.f.', '上涨'],
  ['el alquiler', 'n.m.', '房租'], ['verse obligado, -a a', '短语', '被迫'], ['las afueras', 'n.f.pl.', '郊区'], ['la medida', 'n.f.', '措施'],
  ['perjudicar', 'v.', '损害'], ['el reto', 'n.m.', '挑战'], ['el equilibrio', 'n.m.', '平衡'],
 ]),
 T('Texto B · Reunión de vecinos', '课文 B · 邻居会议', [
  ['Presidente: Bueno, el siguiente punto: la propuesta de convertir el bajo vacío en un espacio para el barrio.', '主席：好，下一项：把空置的底层改造成街区活动空间的提议。'],
  ['Vecina: A mí me parece una idea estupenda, siempre que no haya ruido por la noche.', '女邻居：我觉得这个主意很棒，只要晚上不吵就行。'],
  ['Leo: Podríamos organizar talleres para niños y mayores, y un intercambio de libros.', '莱奥：我们可以给孩子和老人办工作坊，再搞一个换书活动。'],
  ['Vecino: ¿Y quién lo va a pagar? No quiero que suba la cuota de la comunidad.', '男邻居：那谁来出钱？我不想让物业费上涨。'],
  ['Presidente: Podemos pedir una subvención al ayuntamiento. Propongo que lo votemos: ¿quién está a favor?', '主席：我们可以向市政府申请补贴。我提议投票：谁赞成？'],
 ], [
  ['la propuesta', 'n.f.', '提议'], ['el bajo', 'n.m.', '底层（临街铺面）'], ['vacío, -a', 'adj.', '空的'], ['estupendo, -a', 'adj.', '极好的'],
  ['el taller', 'n.m.', '工作坊；车间'], ['el intercambio', 'n.m.', '交换'], ['la cuota', 'n.f.', '份额费用'], ['la comunidad (de vecinos)', 'n.f.', '业主委员会，小区'],
  ['la subvención', 'n.f.', '补贴'], ['el ayuntamiento', 'n.m.', '市政府'], ['votar', 'v.', '投票'],
 ]))

unit('Mirar al futuro', '展望未来',
 T('Texto A · Discurso de graduación', '课文 A · 毕业致辞', [
  ['Queridos compañeros, profesores y familias: hace seis años, cuando llegué a este instituto, apenas sabía decir «hola» en español. Si alguien me hubiera dicho entonces que hoy daría este discurso, no me lo habría creído.', '亲爱的同学们、老师们和家长们：六年前我刚来到这所学校时，几乎只会用西班牙语说“你好”。如果当时有人告诉我今天我会站在这里致辞，我是不会相信的。'],
  ['Aquí he aprendido mucho más que asignaturas. He aprendido que pedir ayuda no es un signo de debilidad, que equivocarse forma parte del camino y que las amistades más sólidas a veces empiezan con una simple pregunta en el recreo.', '在这里，我学到的远不止课本知识。我学到了：求助不是软弱的表现；犯错是成长之路的一部分；最牢固的友谊，有时始于课间一个简单的问题。'],
  ['Ahora cada uno seguirá su propio camino. Ojalá nunca perdamos la curiosidad ni la valentía de empezar de nuevo. ¡Mucha suerte a todos!', '现在，每个人都将走上自己的路。愿我们永远不失去好奇心，也不失去重新开始的勇气。祝大家好运！'],
 ], [
  ['el discurso', 'n.m.', '演讲，致辞'], ['la graduación', 'n.f.', '毕业'], ['apenas', 'adv.', '几乎不，仅仅'], ['si … hubiera …, habría …', '句型', '与过去事实相反的假设'],
  ['el signo', 'n.m.', '标志，迹象'], ['la debilidad', 'n.f.', '软弱，弱点'], ['formar parte de', '短语', '是……的一部分'], ['el camino', 'n.m.', '道路'],
  ['sólido, -a', 'adj.', '牢固的'], ['simple', 'adj.', '简单的'], ['la curiosidad', 'n.f.', '好奇心'], ['la valentía', 'n.f.', '勇气'], ['de nuevo', '短语', '重新'],
 ]),
 T('Texto B · Carta a mí misma', '课文 B · 写给自己的信', [
  ['Querida Mei de dentro de diez años: no sé dónde estarás cuando leas esto. Quizá trabajes como traductora, como siempre has soñado, o quizá hayas descubierto otra pasión que ahora ni imagino.', '亲爱的十年后的梅：我不知道你读到这封信时会在哪里。也许你正如一直梦想的那样当了译者，也许你发现了另一份我现在想都想不到的热爱。'],
  ['Solo te pido tres cosas: que sigas llamando a la abuela aunque estés ocupada, que no dejes de bailar aunque nadie te vea, y que, cuando dudes de ti misma, recuerdes todo lo que ya has superado.', '我只求你三件事：哪怕再忙，也要继续给奶奶打电话；哪怕没人看，也别停止跳舞；当你怀疑自己的时候，记得你已经克服过的一切。'],
  ['Y si algún día te sientes perdida, vuelve a leer esta carta. Te prometo que la chica que la escribió creía en ti. Con cariño, la Mei de dieciocho años.', '如果有一天你感到迷茫，就再读一遍这封信。我保证，写这封信的女孩是相信你的。爱你的，十八岁的梅。'],
 ], [
  ['dentro de', 'prep.', '……之后'], ['la traductora', 'n.f.', '女译者'], ['soñar con', 'v.', '梦想'], ['la pasión', 'n.f.', '热爱'],
  ['ocupado, -a', 'adj.', '忙的'], ['dejar de', '短语', '停止'], ['dudar de', 'v.', '怀疑'], ['superar', 'v.', '克服；超过'],
  ['perdido, -a', 'adj.', '迷茫的；迷路的'], ['prometer', 'v.', '承诺'], ['creer en', 'v.', '相信（某人）'], ['el cariño', 'n.m.', '爱，关爱'],
 ]))

json.dump({'level': 'B2', 'intro': '梅从高中毕业：身份认同、科技伦理、娱乐圈、教育、城市变迁和对未来的思考。', 'units': U}, open('/home/claude/examen/www/words/b2.json', 'w'), ensure_ascii=False)
print(len(U), sum(len(t['w']) for u in U for t in u['texts']))
