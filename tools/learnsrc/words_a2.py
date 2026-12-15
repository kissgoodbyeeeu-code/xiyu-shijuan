import json
U = []
def unit(title, zh, *texts): U.append({'n': len(U) + 1, 'title': title, 'zh': zh, 'texts': list(texts)})
def T(t, zh, paras, words): return {'t': t, 'zh': zh, 'p': paras, 'w': words}

unit('El fin de semana pasado', '上个周末',
 T('Texto A · Un sábado en el Retiro', '课文 A · 丽池公园的一个周六', [
  ['El sábado pasado Mei y Lucía fueron al parque del Retiro. Quedaron a las once en la puerta de Alcalá y caminaron hasta el lago.', '上周六，梅和露西亚去了丽池公园。她们约好十一点在阿尔卡拉门见面，然后一直走到湖边。'],
  ['Allí alquilaron una barca durante media hora. Lucía remó muy mal y las dos se rieron muchísimo. Después comieron unos bocadillos en el césped y escucharon música.', '她们在那儿租了一条小船，划了半个小时。露西亚划得很糟糕，两个人笑得不行。之后她们在草坪上吃了三明治，听了音乐。'],
  ['Por la tarde vieron a un grupo de jóvenes que bailaba K-pop cerca del Palacio de Cristal. Mei se animó y bailó con ellos. ¡Fue un día perfecto!', '下午，她们在水晶宫附近看到一群年轻人在跳 K-pop。梅一时兴起，和他们一起跳了起来。真是完美的一天！'],
 ], [
  ['pasado, -a', 'adj.', '上一个的；过去的'], ['quedar', 'v.', '约定见面'], ['caminar', 'v.', '走路'], ['el lago', 'n.m.', '湖'],
  ['alquilar', 'v.', '租'], ['la barca', 'n.f.', '小船'], ['remar', 'v.', '划船'], ['reírse', 'v.', '笑'],
  ['el césped', 'n.m.', '草坪'], ['el palacio', 'n.m.', '宫殿'], ['el cristal', 'n.m.', '玻璃'], ['animarse', 'v.', '来了兴致，鼓起劲'],
 ]),
 T('Texto B · ¿Qué hiciste?', '课文 B · 你做了什么？', [
  ['Leo: ¡Hola, Mei! ¿Qué tal el fin de semana?', '莱奥：嗨，梅！周末过得怎么样？'],
  ['Mei: Genial. El sábado fui al Retiro con tu hermana. ¿Y tú?', '梅：特别好。周六我和你妹妹去了丽池公园。你呢？'],
  ['Leo: Yo me quedé en casa. Tuve que estudiar para el examen de Física.', '莱奥：我待在家里。我得准备物理考试。'],
  ['Mei: ¡Qué rollo! ¿Y el domingo?', '梅：真没劲！那周日呢？'],
  ['Leo: El domingo por fin descansé. Vi tres episodios de una serie china. ¡Me enganchó!', '莱奥：周日我终于休息了。我看了三集一部中国剧。我上瘾了！'],
  ['Mei: ¿Ves? Ya te lo dije: las series chinas son adictivas.', '梅：看吧？我早就跟你说过：中国剧会让人上瘾的。'],
 ], [
  ['¿qué tal?', '短语', '……怎么样？'], ['genial', 'adj.', '极好的'], ['quedarse', 'v.', '留下，待着'], ['tener que', '短语', '不得不'],
  ['la física', 'n.f.', '物理'], ['¡qué rollo!', '短语', '真无聊！真烦！'], ['por fin', '短语', '终于'], ['descansar', 'v.', '休息'],
  ['enganchar', 'v.', '使上瘾，吸引住'], ['adictivo, -a', 'adj.', '令人上瘾的'], ['ya', 'adv.', '已经'],
 ]))

unit('De compras', '购物',
 T('Texto A · Ropa para el concierto', '课文 A · 为演唱会准备的衣服', [
  ['El mes que viene un grupo coreano da un concierto en Madrid y Lucía quiere ir muy guapa. Por eso, el sábado fue de compras con Mei al centro comercial.', '下个月有个韩国组合在马德里开演唱会，露西亚想打扮得漂漂亮亮去。所以周六她和梅去商场购物了。'],
  ['Primero miraron camisetas en varias tiendas, pero eran demasiado caras. Al final encontraron una tienda con rebajas. Lucía se probó una falda negra y una chaqueta vaquera.', '她们先在几家店里看了 T 恤，但都太贵了。最后找到一家在打折的店。露西亚试了一条黑色短裙和一件牛仔外套。'],
  ['La falda le quedaba un poco grande, así que pidió una talla más pequeña. Pagó cuarenta euros por todo. «¡Qué ganga!», dijo contenta.', '短裙她穿有点大，所以她要了小一号的。全部一共付了四十欧。“太划算了！”她高兴地说。'],
 ], [
  ['ir de compras', '短语', '去购物'], ['el centro comercial', 'n.m.', '商场'], ['la camiseta', 'n.f.', 'T 恤'], ['caro, -a', 'adj.', '贵的'],
  ['las rebajas', 'n.f.pl.', '打折季，降价'], ['probarse', 'v.', '试穿'], ['la falda', 'n.f.', '裙子'], ['la chaqueta vaquera', 'n.f.', '牛仔外套'],
  ['quedar grande / pequeño', '短语', '（衣服）偏大/偏小'], ['la talla', 'n.f.', '尺码'], ['pagar', 'v.', '付款'], ['la ganga', 'n.f.', '便宜货，划算的东西'],
 ]),
 T('Texto B · En la tienda', '课文 B · 在店里', [
  ['Dependienta: Hola, ¿te puedo ayudar?', '店员：你好，需要帮忙吗？'],
  ['Mei: Sí, busco unas zapatillas blancas, de la talla treinta y siete.', '梅：是的，我在找一双白色运动鞋，37 码的。'],
  ['Dependienta: Tenemos estas. Están rebajadas un treinta por ciento.', '店员：我们有这双。打七折。'],
  ['Mei: ¿Me las puedo probar?', '梅：我能试一下吗？'],
  ['Dependienta: Claro. ¿Qué tal te quedan?', '店员：当然。穿着怎么样？'],
  ['Mei: Muy bien, son muy cómodas. ¿Puedo pagar con tarjeta?', '梅：很好，非常舒服。可以刷卡吗？'],
  ['Dependienta: Sí, por supuesto. ¿Quieres una bolsa?', '店员：当然可以。要袋子吗？'],
  ['Mei: No, gracias, traigo la mía.', '梅：不用了，谢谢，我自己带了。'],
 ], [
  ['la dependienta', 'n.f.', '女店员'], ['buscar', 'v.', '寻找'], ['las zapatillas', 'n.f.pl.', '运动鞋'], ['rebajado, -a', 'adj.', '降价的'],
  ['por ciento', '短语', '百分之'], ['cómodo, -a', 'adj.', '舒适的'], ['la tarjeta', 'n.f.', '银行卡；卡片'], ['por supuesto', '短语', '当然'],
  ['la bolsa', 'n.f.', '袋子'], ['traer', 'v.', '带来'],
 ]))

unit('La salud', '健康',
 T('Texto A · Me encuentro mal', '课文 A · 我不舒服', [
  ['Ayer Mei se despertó con un fuerte dolor de cabeza. También le dolía la garganta y tenía un poco de fiebre: treinta y ocho grados.', '昨天梅醒来时头疼得厉害。喉咙也疼，还有点发烧：三十八度。'],
  ['Su madre llamó al instituto para avisar de que Mei no iba a clase. Después la llevó al centro de salud. La médica le dijo que tenía gripe.', '她妈妈给学校打电话请假，说梅不去上课了。然后带她去了社区医疗中心。医生说她得了流感。'],
  ['Le recetó unas pastillas y le recomendó beber mucha agua y descansar. Mei pasó todo el día en la cama. Por la tarde Lucía le mandó los apuntes de clase y un mensaje: «¡Ponte buena pronto!».', '医生给她开了药，建议她多喝水、多休息。梅一整天都躺在床上。下午，露西亚给她发来了课堂笔记和一条消息：“快点好起来！”'],
 ], [
  ['encontrarse mal', '短语', '感觉不舒服'], ['el dolor de cabeza', 'n.m.', '头疼'], ['doler', 'v.', '疼'], ['la garganta', 'n.f.', '喉咙'],
  ['la fiebre', 'n.f.', '发烧'], ['el grado', 'n.m.', '度'], ['avisar', 'v.', '通知'], ['el centro de salud', 'n.m.', '社区医疗中心'],
  ['la gripe', 'n.f.', '流感'], ['recetar', 'v.', '开药方'], ['la pastilla', 'n.f.', '药片'], ['los apuntes', 'n.m.pl.', '笔记'], ['ponerse bueno, -a', '短语', '康复'],
 ]),
 T('Texto B · En la consulta', '课文 B · 在诊室', [
  ['Médico: Buenos días. ¿Qué te pasa?', '医生：早上好。你怎么了？'],
  ['Leo: Me duele mucho el tobillo. Ayer me caí jugando al baloncesto.', '莱奥：我脚踝很疼。昨天打篮球摔了一跤。'],
  ['Médico: A ver… Está un poco hinchado. ¿Puedes mover el pie?', '医生：我看看……有点肿。你的脚能动吗？'],
  ['Leo: Sí, pero me duele.', '莱奥：能，但是疼。'],
  ['Médico: No es grave, es solo un esguince. Tienes que ponerte hielo y no hacer deporte durante dos semanas.', '医生：不严重，只是扭伤。你需要冰敷，两周内不能运动。'],
  ['Leo: ¿Dos semanas? ¡El sábado tenemos un partido!', '莱奥：两周？我们周六有比赛啊！'],
  ['Médico: Lo siento. Primero, la salud.', '医生：很遗憾。健康第一。'],
 ], [
  ['¿qué te pasa?', '短语', '你怎么了？'], ['el tobillo', 'n.m.', '脚踝'], ['caerse', 'v.', '摔倒'], ['a ver', '短语', '让我看看'],
  ['hinchado, -a', 'adj.', '肿的'], ['mover', 'v.', '移动'], ['el pie', 'n.m.', '脚'], ['grave', 'adj.', '严重的'],
  ['el esguince', 'n.m.', '扭伤'], ['el hielo', 'n.m.', '冰'], ['el partido', 'n.m.', '比赛'], ['lo siento', '短语', '很遗憾；对不起'],
 ]))

unit('De viaje', '旅行',
 T('Texto A · Una excursión a Toledo', '课文 A · 托莱多一日游', [
  ['En noviembre la clase de Mei hizo una excursión a Toledo, una ciudad histórica a unos setenta kilómetros de Madrid. Salieron temprano en autobús y llegaron en una hora.', '十一月，梅的班级去托莱多远足。托莱多是一座历史名城，离马德里大约七十公里。她们一早坐大巴出发，一小时就到了。'],
  ['Un guía les enseñó la catedral, las calles estrechas del centro y un puente muy antiguo sobre el río Tajo. Mei hizo cientos de fotos.', '导游带他们参观了大教堂、老城狭窄的街道和塔霍河上一座非常古老的桥。梅拍了好几百张照片。'],
  ['A mediodía probaron el mazapán, un dulce típico de la ciudad. A Mei le recordó a algunos dulces chinos de almendra. Volvieron a Madrid cansados pero muy contentos.', '中午他们尝了杏仁糖，这是当地的特色甜点。梅觉得它有点像中国的杏仁点心。他们回到马德里时很累，但非常开心。'],
 ], [
  ['la excursión', 'n.f.', '远足，郊游'], ['histórico, -a', 'adj.', '历史的'], ['el kilómetro', 'n.m.', '公里'], ['temprano', 'adv.', '早'],
  ['el guía', 'n.m.', '导游'], ['la catedral', 'n.f.', '大教堂'], ['estrecho, -a', 'adj.', '狭窄的'], ['el puente', 'n.m.', '桥'],
  ['el río', 'n.m.', '河'], ['probar', 'v.', '品尝；尝试'], ['típico, -a', 'adj.', '典型的，特色的'], ['recordar', 'v.', '使想起；记得'], ['la almendra', 'n.f.', '杏仁'],
 ]),
 T('Texto B · En la estación', '课文 B · 在火车站', [
  ['Mei: Buenos días. Quería un billete de ida y vuelta a Barcelona para el viernes.', '梅：早上好。我想买一张周五去巴塞罗那的往返票。'],
  ['Empleado: ¿A qué hora quiere salir?', '工作人员：您想几点出发？'],
  ['Mei: Por la mañana, lo antes posible.', '梅：上午，越早越好。'],
  ['Empleado: Hay un tren a las siete y cuarto. Tarda dos horas y media. ¿Y la vuelta?', '工作人员：七点一刻有一班车，要两个半小时。回程呢？'],
  ['Mei: El domingo por la tarde.', '梅：周日下午。'],
  ['Empleado: Son ochenta y cinco euros. El tren sale del andén número seis.', '工作人员：八十五欧。火车从六号站台出发。'],
  ['Mei: Perfecto. Muchas gracias.', '梅：好的。非常感谢。'],
 ], [
  ['la estación', 'n.f.', '车站'], ['el billete', 'n.m.', '票'], ['de ida y vuelta', '短语', '往返的'], ['el empleado', 'n.m.', '职员'],
  ['lo antes posible', '短语', '尽早'], ['el tren', 'n.m.', '火车'], ['tardar', 'v.', '花（时间）'], ['la vuelta', 'n.f.', '返程'],
  ['salir', 'v.', '出发'], ['el andén', 'n.m.', '站台'], ['perfecto, -a', 'adj.', '完美的；好的'],
 ]))

unit('Cuando era pequeña', '我小时候',
 T('Texto A · Mi infancia en Shanghái', '课文 A · 我在上海的童年', [
  ['Cuando era pequeña, vivía con mis padres y mis abuelos en un piso cerca del río Huangpu. Mi abuela me llevaba al colegio todas las mañanas.', '我小时候和爸爸妈妈、爷爷奶奶住在黄浦江附近的一套公寓里。奶奶每天早上送我上学。'],
  ['Por las tardes jugaba con los niños del barrio en el patio. Me encantaba saltar a la cuerda. Los domingos íbamos a casa de mis tíos y comíamos todos juntos.', '下午我和街坊的孩子们在院子里玩。我特别喜欢跳绳。每个星期天我们都去叔叔阿姨家，大家一起吃饭。'],
  ['Era una niña muy tímida y no hablaba mucho en clase. Ahora, en Madrid, soy más abierta. A veces echo de menos aquellos años, pero también me gusta mi vida nueva.', '那时候我是个很害羞的小女孩，在课堂上不怎么说话。现在在马德里，我变得开朗多了。有时我会怀念那些年，但我也喜欢我的新生活。'],
 ], [
  ['la infancia', 'n.f.', '童年'], ['el piso', 'n.m.', '公寓；楼层'], ['llevar', 'v.', '带，送'], ['el colegio', 'n.m.', '小学，学校'],
  ['saltar a la cuerda', '短语', '跳绳'], ['los tíos', 'n.m.pl.', '叔叔阿姨；伯伯舅舅等'], ['juntos, -as', 'adj.', '一起的'], ['tímido, -a', 'adj.', '害羞的'],
  ['abierto, -a', 'adj.', '开朗的；开着的'], ['a veces', '短语', '有时'], ['aquel, aquella', 'adj.', '那个（远指）'], ['la vida', 'n.f.', '生活；生命'],
 ]),
 T('Texto B · La abuela de Lucía', '课文 B · 露西亚的奶奶', [
  ['Mei: Lucía, ¿cómo era tu abuela de joven?', '梅：露西亚，你奶奶年轻时是什么样的？'],
  ['Lucía: Pues era muy moderna para su época. Trabajaba en una tienda de discos en la Gran Vía.', '露西亚：她在那个年代可是很时髦的。她在格兰大道的一家唱片店工作。'],
  ['Mei: ¡Qué guay! ¿Y qué música escuchaba?', '梅：好酷！那她听什么音乐？'],
  ['Lucía: Le gustaban mucho los grupos de los años ochenta. Dice que iba a conciertos casi todos los fines de semana.', '露西亚：她很喜欢八十年代的乐队。她说她几乎每个周末都去听演唱会。'],
  ['Mei: ¡Entonces era como tú!', '梅：那她就跟你一样嘛！'],
  ['Lucía: Exacto. Por eso no se enfada cuando pongo K-pop a todo volumen.', '露西亚：没错。所以我把 K-pop 开到最大声的时候，她也不生气。'],
 ], [
  ['de joven', '短语', '年轻时'], ['moderno, -a', 'adj.', '时髦的，现代的'], ['la época', 'n.f.', '时代'], ['el disco', 'n.m.', '唱片'],
  ['¡qué guay!', '短语', '真酷！'], ['los años ochenta', 'n.m.pl.', '八十年代'], ['casi', 'adv.', '几乎'], ['entonces', 'adv.', '那么；那时'],
  ['exacto', 'interj.', '没错'], ['enfadarse', 'v.', '生气'], ['a todo volumen', '短语', '开到最大音量'],
 ]))

unit('Fiestas', '节日',
 T('Texto A · La Navidad en España', '课文 A · 西班牙的圣诞节', [
  ['En España las fiestas de Navidad duran casi tres semanas. El 22 de diciembre se celebra el sorteo de la lotería, y mucha gente lo ve en la tele con mucha ilusión.', '在西班牙，圣诞节假期持续将近三周。12 月 22 日有彩票开奖，很多人满怀期待地在电视上看。'],
  ['El 24 por la noche, la Nochebuena, las familias cenan juntas. En Nochevieja, a las doce, se comen doce uvas, una con cada campanada, para tener suerte en el año nuevo.', '24 号晚上是平安夜，家人们一起吃晚饭。跨年夜零点时，人们会随着每一声钟响吃一颗葡萄，一共十二颗，以求新年好运。'],
  ['Pero para los niños el día más esperado es el 6 de enero, cuando los Reyes Magos traen los regalos. Mei probó las uvas el año pasado y casi se atragantó de la risa.', '但对孩子们来说，最期待的是 1 月 6 日，三王会来送礼物。梅去年试着吃了葡萄，笑得差点噎住。'],
 ], [
  ['la Navidad', 'n.f.', '圣诞节'], ['durar', 'v.', '持续'], ['celebrarse', 'v.', '举行'], ['el sorteo', 'n.m.', '抽奖，开奖'],
  ['la lotería', 'n.f.', '彩票'], ['la ilusión', 'n.f.', '期待，憧憬'], ['la Nochebuena', 'n.f.', '平安夜'], ['la Nochevieja', 'n.f.', '跨年夜'],
  ['la uva', 'n.f.', '葡萄'], ['la campanada', 'n.f.', '钟声'], ['la suerte', 'n.f.', '运气'], ['los Reyes Magos', 'n.m.pl.', '东方三王'],
  ['el regalo', 'n.m.', '礼物'], ['atragantarse', 'v.', '噎住'],
 ]),
 T('Texto B · El Año Nuevo chino en Madrid', '课文 B · 马德里的中国新年', [
  ['Cada año, Madrid celebra el Año Nuevo chino con un desfile por el barrio de Usera, donde viven muchas familias chinas. Hay dragones, leones, música y puestos de comida.', '每年，马德里都会在乌塞拉区举行游行庆祝中国新年，那里住着很多华人家庭。有舞龙、舞狮、音乐和小吃摊。'],
  ['Este año Mei invitó a Lucía y a Leo. Primero vieron el desfile y luego fueron a casa de Mei. Su madre preparó dumplings y le explicó a Lucía que su forma recuerda a las antiguas monedas chinas y que por eso traen buena suerte.', '今年梅邀请了露西亚和莱奥。他们先看了游行，然后去了梅家。梅的妈妈包了饺子，并向露西亚解释说饺子的形状像中国古代的钱币，所以能带来好运。'],
  ['Al final, el padre de Mei les regaló sobres rojos. «¿Hay dinero dentro?», preguntó Leo sorprendido. «Un poco. ¡Feliz Año Nuevo!», contestó Mei.', '最后，梅的爸爸送给他们红包。“里面有钱吗？”莱奥惊讶地问。“有一点。新年快乐！”梅回答。'],
 ], [
  ['el desfile', 'n.m.', '游行'], ['el dragón', 'n.m.', '龙'], ['el león', 'n.m.', '狮子'], ['el puesto', 'n.m.', '摊位'],
  ['invitar', 'v.', '邀请'], ['preparar', 'v.', '准备，做（饭）'], ['explicar', 'v.', '解释'], ['la forma', 'n.f.', '形状'],
  ['la moneda', 'n.f.', '硬币，钱币'], ['regalar', 'v.', '赠送'], ['el sobre rojo', 'n.m.', '红包'], ['sorprendido, -a', 'adj.', '惊讶的'],
 ]))

json.dump({'level': 'A2', 'intro': '梅在马德里的第二个学期：周末、购物、看病、旅行，还有童年回忆和节日。', 'units': U}, open('/home/claude/examen/www/words/a2.json', 'w'), ensure_ascii=False)
print(len(U), sum(len(t['w']) for u in U for t in u['texts']))
