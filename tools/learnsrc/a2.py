U = []
def unit(id, title, es, cat, sum, body, q):
    U.append(dict(id=id, title=title, es=es, cat=cat, sum=sum, body=body, q=q))

unit('a2-01', '简单过去时：规则变位', 'Pretérito indefinido (regular)', '时态',
 '简单过去时讲“过去某时做完了的一件事”。-er 和 -ir 词尾完全相同。nosotros 形式和现在时一样，看上下文区分。',
 [{'t': [['', 'hablar', 'comer', 'vivir'], ['yo', 'hablé', 'comí', 'viví'], ['tú', 'hablaste', 'comiste', 'viviste'], ['él/ella', 'habló', 'comió', 'vivió'], ['nosotros', 'hablamos', 'comimos', 'vivimos'], ['vosotros', 'hablasteis', 'comisteis', 'vivisteis'], ['ellos', 'hablaron', 'comieron', 'vivieron']]},
  {'h': '常见时间标志'},
  {'p': 'ayer, anoche, anteayer, el lunes pasado, la semana pasada, el año pasado, en 2016, hace dos años, un día…'},
  {'ex': [['BLACKPINK debutó en 2016.', 'BLACKPINK 2016 年出道。'], ['Anoche vi el nuevo MV.', '昨晚我看了新 MV。'], ['Compramos las entradas hace un mes.', '我们一个月前买了票。']]},
  {'h': '拼写变化（只在 yo）'},
  {'t': [['结尾', '变化', '例子'], ['-car', 'c → qu', 'sacar → saqué'], ['-gar', 'g → gu', 'llegar → llegué'], ['-zar', 'z → c', 'empezar → empecé']]},
  {'tip': 'leer, oír, creer 第三人称 i 变 y：leyó, leyeron；oyó, oyeron。'}],
 [{'s': 'Ayer (yo) ___ a casa muy tarde. (llegar)', 'o': ['llegé', 'llegué', 'llegó', 'llegaba'], 'a': 1, 'e': '-gar 结尾 yo 变 -gué。'},
  {'s': 'Ellos ___ el álbum en febrero. (sacar)', 'o': ['sacaron', 'sacieron', 'sacaban', 'saquen'], 'a': 0, 'e': '-ar 动词 ellos 词尾 -aron。'},
  {'s': '¿___ (tú, ver) el concierto anoche?', 'o': ['Veías', 'Viste', 'Vió', 'Viste te'], 'a': 1, 'e': 'ver 的 tú 形式 viste，单音节不加重音。'}])

unit('a2-02', '简单过去时：不规则变位', 'Pretérito indefinido (irregular)', '时态',
 '最常用的动词几乎都不规则。ser 和 ir 变位完全相同；“强变化”动词换词根，词尾统一 -e, -iste, -o, -imos, -isteis, -ieron，且不带重音。',
 [{'t': [['', 'ser / ir', 'estar', 'tener', 'hacer'], ['yo', 'fui', 'estuve', 'tuve', 'hice'], ['tú', 'fuiste', 'estuviste', 'tuviste', 'hiciste'], ['él', 'fue', 'estuvo', 'tuvo', 'hizo'], ['nosotros', 'fuimos', 'estuvimos', 'tuvimos', 'hicimos'], ['vosotros', 'fuisteis', 'estuvisteis', 'tuvisteis', 'hicisteis'], ['ellos', 'fueron', 'estuvieron', 'tuvieron', 'hicieron']]},
  {'h': '更多强变化词根'},
  {'t': [['原形', '词根', 'yo / él'], ['poder', 'pud-', 'pude / pudo'], ['poner', 'pus-', 'puse / puso'], ['saber', 'sup-', 'supe / supo'], ['querer', 'quis-', 'quise / quiso'], ['venir', 'vin-', 'vine / vino'], ['decir', 'dij-', 'dije / dijo（ellos dijeron）'], ['dar', '—', 'di / dio（像 -er 动词）']]},
  {'ex': [['Fue un concierto increíble.', 'ser：那是一场很棒的演唱会。'], ['Fuimos a Londres en julio.', 'ir：我们七月去了伦敦。'], ['No pude conseguir entradas.', '我没能抢到票。']]},
  {'tip': '词根以 j 结尾的（decir, traer），ellos 用 -eron：dijeron, trajeron。'}],
 [{'s': 'El año pasado (nosotros) ___ a Seúl.', 'o': ['fuimos', 'íbamos', 'fueron', 'vamos'], 'a': 0, 'e': 'ir 的简单过去时 nosotros = fuimos。'},
  {'s': 'Ella ___ que sí. (decir)', 'o': ['decía', 'dijo', 'dició', 'dije'], 'a': 1, 'e': 'decir → dijo。'},
  {'s': 'Ayer no ___ tiempo. (yo, tener)', 'o': ['tení', 'tuve', 'tuvo', 'tenía tuve'], 'a': 1, 'e': 'tener → tuve。'}])

unit('a2-03', '未完成过去时', 'Pretérito imperfecto', '时态',
 '描写过去的背景、状态、习惯和正在进行的动作，像电影里的“布景”。只有 ser、ir、ver 三个不规则。',
 [{'t': [['', 'hablar', 'comer / vivir'], ['yo', 'hablaba', 'comía / vivía'], ['tú', 'hablabas', 'comías'], ['él', 'hablaba', 'comía'], ['nosotros', 'hablábamos', 'comíamos'], ['vosotros', 'hablabais', 'comíais'], ['ellos', 'hablaban', 'comían']]},
  {'t': [['', 'ser', 'ir', 'ver'], ['yo', 'era', 'iba', 'veía'], ['él', 'era', 'iba', 'veía'], ['nosotros', 'éramos', 'íbamos', 'veíamos'], ['ellos', 'eran', 'iban', 'veían']]},
  {'h': '用在哪里'},
  {'ex': [['Cuando era pequeña, vivía en Busan.', '小时候的状态'], ['Antes veía dramas todas las noches.', '过去的习惯'], ['Hacía calor y había mucha gente.', '描写场景'], ['Mientras bailaban, el público cantaba.', '同时进行']]},
  {'tip': '标志词：antes, de pequeño, siempre, todos los días, a menudo, mientras, normalmente。'}],
 [{'s': 'De niña, mi hermana ___ muy tímida.', 'o': ['fue', 'era', 'estuvo', 'es'], 'a': 1, 'e': '过去的性格状态，用 era。'},
  {'s': 'Antes nosotros ___ al karaoke cada viernes.', 'o': ['fuimos', 'íbamos', 'vamos', 'irábamos'], 'a': 1, 'e': '过去的习惯；ir 的未完成过去时 íbamos。'},
  {'s': '___ las diez y llovía mucho.', 'o': ['Fueron', 'Eran', 'Estaban', 'Son'], 'a': 1, 'e': '描述过去的时间用 eran。'}])

unit('a2-04', '简单过去时 vs 未完成过去时', 'Indefinido o imperfecto', '时态',
 '简单过去时推进“剧情”：发生了什么。未完成过去时铺“背景”：当时怎么样。同一句里常常一起出现：背景 + 突发事件。',
 [{'t': [['简单过去时 indefinido', '未完成过去时 imperfecto'], ['一次性、已完成', '持续、反复、习惯'], ['有明确时间点：ayer, en 2016', '无明确起止：antes, siempre'], ['有明确时段：durante dos años', '年龄、时间、天气、心情'], ['一连串动作：llegué, vi, grité', '同时进行：mientras…']]},
  {'h': '背景 + 突发事件'},
  {'ex': [['Estaba en casa cuando salió el MV.', '我在家（背景）的时候 MV 出了（事件）。'], ['Hacía mucho frío, pero fuimos al concierto.', '天很冷（背景），但我们去了（事件）。'], ['Mientras dormía, sonó el teléfono.', '我睡觉时电话响了。']]},
  {'h': '意思会变的动词'},
  {'ex': [['Conocía a Lisa. / Conocí a Lisa.', '我（早就）认识 Lisa / 我（那次）结识了 Lisa'], ['Sabía la noticia. / Supe la noticia.', '我知道这消息 / 我得知了这消息'], ['No quería ir. / No quise ir.', '我不想去 / 我拒绝去了']]},
  {'tip': '“durante + 时段”虽然听起来“持续”，但看作一个已结束的整体，用简单过去时：Vivió en Australia durante diez años.'}],
 [{'s': 'Cuando ___ al estadio, había muchísima gente.', 'o': ['llegaba', 'llegué', 'llego', 'llegara'], 'a': 1, 'e': '到达是一次性事件，后半句是背景。'},
  {'s': 'De pequeño, Jin ___ ser actor.', 'o': ['quiso', 'quería', 'quiere', 'quisiera'], 'a': 1, 'e': '小时候的愿望是持续状态。'},
  {'s': 'Estudié español durante tres años. 为什么用简单过去时？', 'o': ['因为有 durante 表示的已结束时段', '因为是习惯', '因为是背景描写', '因为是同时进行'], 'a': 0, 'e': '明确的已结束时段看作整体。'}])

unit('a2-05', '现在完成时', 'Pretérito perfecto', '时态',
 'haber 的现在时 + 过去分词。讲“到现在为止”的经历，或今天、这周等还没结束的时间段里发生的事。',
 [{'t': [['', 'haber', '+ 过去分词'], ['yo', 'he', 'hablado'], ['tú', 'has', 'comido'], ['él', 'ha', 'vivido'], ['nosotros', 'hemos', ''], ['vosotros', 'habéis', ''], ['ellos', 'han', '']]},
  {'h': '不规则过去分词'},
  {'t': [['原形', '分词', '原形', '分词'], ['hacer', 'hecho', 'ver', 'visto'], ['decir', 'dicho', 'escribir', 'escrito'], ['poner', 'puesto', 'volver', 'vuelto'], ['abrir', 'abierto', 'romper', 'roto']]},
  {'ex': [['Hoy he escuchado el álbum tres veces.', '今天我已经听了三遍专辑。'], ['¿Has estado alguna vez en Corea?', '你去过韩国吗？'], ['Todavía no hemos visto el final.', '我们还没看结局。']]},
  {'tip': '标志词：hoy, esta semana, este año, ya, todavía no, alguna vez, nunca。有 ayer、en 2020 就用简单过去时。'}],
 [{'s': 'Esta semana ___ dos dramas.', 'o': ['he visto', 'vi', 'veía', 'he vido'], 'a': 0, 'e': 'esta semana 未结束，用现在完成时；ver 的分词 visto。'},
  {'s': '¿___ alguna vez a un concierto de K-pop?', 'o': ['Fuiste', 'Has ido', 'Ibas', 'Has ir'], 'a': 1, 'e': 'alguna vez 问经历。'},
  {'s': 'hacer 的过去分词是？', 'o': ['hacido', 'hecho', 'hizo', 'haciendo'], 'a': 1, 'e': '不规则分词 hecho。'}])

unit('a2-06', '直接与间接宾语代词', 'Pronombres de objeto', '语法',
 '直接宾语 lo/la/los/las 指“动作的对象”，间接宾语 le/les 指“给谁”。代词放在变位动词前，或连写在原形、副动词后。',
 [{'t': [['人称', '直接宾语', '间接宾语'], ['我', 'me', 'me'], ['你', 'te', 'te'], ['他/她/您', 'lo / la', 'le'], ['我们', 'nos', 'nos'], ['你们', 'os', 'os'], ['他们', 'los / las', 'les']]},
  {'ex': [['—¿Compraste el álbum? —Sí, lo compré.', 'lo = el álbum'], ['Le di un regalo a Ana.', 'le = a Ana（常与 a Ana 同时出现）'], ['Voy a verla mañana. / La voy a ver mañana.', '两种位置都对']]},
  {'h': '两个代词连用'},
  {'p': '间接在前、直接在后；le/les 遇到 lo/la/los/las 变成 se：Se lo di.（我把它给了他）'},
  {'tip': '别把 le 当成“她”的直接宾语：La vi en el concierto.（我在演唱会上看到了她）'}],
 [{'s': '—¿Viste la serie? —Sí, ___ vi ayer.', 'o': ['lo', 'la', 'le', 'las'], 'a': 1, 'e': 'la serie 阴性单数。'},
  {'s': '___ escribí un mensaje a mis amigos.', 'o': ['Les', 'Los', 'Le', 'Se'], 'a': 0, 'e': '给谁（a mis amigos）用间接宾语 les。'},
  {'s': '—¿Le diste las entradas? —Sí, ___ di.', 'o': ['le las', 'se las', 'las le', 'se los'], 'a': 1, 'e': 'le + las → se las。'}])

unit('a2-07', '比较级与最高级', 'Comparativos y superlativos', '语法',
 'más/menos + 形容词 + que 比较；tan + 形容词 + como 表示一样；el/la más… de 最……；-ísimo 表示“非常”。',
 [{'t': [['结构', '例句'], ['más … que', 'Esta canción es más pegadiza que la otra.'], ['menos … que', 'El drama es menos largo que la película.'], ['tan … como', 'Rei es tan alta como Wonyoung.'], ['tanto/a/os/as + 名词 + como', 'Tengo tantos álbumes como tú.'], ['el/la más … de', 'Es la canción más famosa del año.'], ['-ísimo', 'cansadísima, larguísimo, riquísimo']]},
  {'h': '不规则比较级'},
  {'t': [['原词', '比较级'], ['bueno / bien', 'mejor'], ['malo / mal', 'peor'], ['grande（年龄）', 'mayor'], ['pequeño（年龄）', 'menor']]},
  {'tip': '-ísimo 拼写：largo → larguísimo，rico → riquísimo，feliz → felicísimo。'}],
 [{'s': 'Este álbum es ___ que el anterior.', 'o': ['más bueno', 'mejor', 'el mejor', 'tan bueno'], 'a': 1, 'e': 'bueno 的比较级是 mejor。'},
  {'s': 'Yuna es tan simpática ___ Ryujin.', 'o': ['que', 'como', 'de', 'tan'], 'a': 1, 'e': 'tan … como。'},
  {'s': '“超级长的演唱会”', 'o': ['un concierto larguísimo', 'un concierto largísimo', 'un concierto más largo', 'un concierto muy larguísimo'], 'a': 0, 'e': 'largo → larguísimo，不能再加 muy。'}])

unit('a2-08', 'ser vs estar 进阶', 'Ser o estar (II)', '动词',
 '活动、事件“在哪里举行”用 ser；“东西在哪里”用 estar。estar + 过去分词表示状态结果。',
 [{'t': [['用 ser', '用 estar'], ['El concierto es en Wembley.（活动地点）', 'El estadio está en Londres.（物体位置）'], ['La fiesta es a las nueve.（活动时间）', 'La tienda está cerrada.（结果状态）'], ['Es importante / necesario que…', 'Está claro que…']]},
  {'ex': [['¿Dónde es la firma de discos?', '签售会在哪儿办？'], ['Las entradas están agotadas.', '票卖光了。'], ['La puerta está abierta.', '门开着。']]},
  {'h': '复习：意思会变的形容词'},
  {'p': 'ser / estar aburrido（无聊的 / 觉得无聊）、listo（聪明 / 准备好）、rico（有钱 / 好吃）、malo（坏 / 生病）。'},
  {'tip': '过去时里的选择同理：El primer concierto de la gira fue en Goyang.'}],
 [{'s': 'La boda ___ en una iglesia.', 'o': ['está', 'es', 'hay', 'son'], 'a': 1, 'e': '活动地点用 ser。'},
  {'s': 'Las entradas ___ agotadas.', 'o': ['son', 'están', 'hay', 'es'], 'a': 1, 'e': '结果状态用 estar。'},
  {'s': '¡Esta sopa ___ muy rica!（很好吃）', 'o': ['es', 'está', 'hay', 'son'], 'a': 1, 'e': 'estar rico = 好吃。'}])

unit('a2-09', '时间介词与 por / para', 'Preposiciones de tiempo; por y para', '语法',
 'durante 持续多久，desde 从……起，hace ……之前，hasta 直到。para 指目的、对象、期限；por 指原因、途径、经过、交换。',
 [{'t': [['介词', '意思', '例句'], ['durante', '在……期间', 'Esperamos durante cinco horas.'], ['desde', '从……起', 'Soy fan desde 2022.'], ['hace', '……之前', 'Debutaron hace diez años.'], ['hasta', '直到', 'Bailamos hasta las tres.']]},
  {'t': [['para', 'por'], ['目的：Estudio para entender las letras.', '原因：Gracias por todo.'], ['对象：Un regalo para ti.', '途径：Compré las entradas por internet.'], ['期限：Para el viernes.', '经过：Pasamos por Madrid.'], ['目的地：Salgo para Seúl.', '交换：Lo compré por 20 euros.']]},
  {'tip': '介词后面的动词永远用原形：para comprar, antes de salir, después de cenar。'}],
 [{'s': 'Vivo en Madrid ___ 2023.', 'o': ['durante', 'desde', 'hace', 'para'], 'a': 1, 'e': '从某个起点开始。'},
  {'s': 'Estudio coreano ___ ver dramas sin subtítulos.', 'o': ['por', 'para', 'desde', 'hasta'], 'a': 1, 'e': '目的用 para。'},
  {'s': 'Compré el álbum ___ internet.', 'o': ['para', 'por', 'en por', 'de'], 'a': 1, 'e': '途径用 por。'}])

unit('a2-10', '进行时', 'Estar + gerundio', '时态',
 'estar + 副动词（-ando / -iendo）表示“正在做”。过去进行用 estaba + 副动词。',
 [{'t': [['原形', '副动词'], ['bailar', 'bailando'], ['comer', 'comiendo'], ['escribir', 'escribiendo'], ['leer', 'leyendo'], ['dormir', 'durmiendo'], ['decir', 'diciendo']]},
  {'ex': [['Estoy viendo el nuevo episodio.', '我正在看新的一集。'], ['¿Qué estás haciendo?', '你在干嘛？'], ['Estaban ensayando cuando llegamos.', '我们到的时候他们正在排练。']]},
  {'tip': '西语不用进行时表示将来：明天我要走 = Me voy mañana，不说 Me estoy yendo mañana。'}],
 [{'s': 'Ahora mismo Felix ___ en directo.', 'o': ['está cantando', 'es cantando', 'canta mismo', 'está cantado'], 'a': 0, 'e': 'estar + -ando。'},
  {'s': 'dormir 的副动词是？', 'o': ['dormiendo', 'durmiendo', 'dormando', 'duermiendo'], 'a': 1, 'e': 'o→u：durmiendo。'},
  {'s': 'Cuando me llamaste, ___ .', 'o': ['estaba duchándome', 'estoy duchándome', 'me duché', 'estaré duchándome'], 'a': 0, 'e': '过去正在进行，用 estaba + 副动词。'}])

unit('a2-11', '代词式动词', 'Verbos pronominales', '动词',
 '有些动词必须带 se 才是某个意思，不能丢；加不加 se 意思不同。',
 [{'t': [['带 se', '意思', '不带 se', '意思'], ['dedicarse a', '从事', 'dedicar', '献给'], ['quedarse', '留下', 'quedar', '约见；剩下'], ['irse', '离开', 'ir', '去'], ['llevarse bien', '相处好', 'llevar', '带；穿'], ['acordarse de', '记得', 'acordar', '商定'], ['enamorarse de', '爱上', '—', ''], ['darse cuenta de', '意识到', 'dar', '给']]},
  {'ex': [['Después de la gira, se dedicaron a sus proyectos.', '巡演后她们各自专注于个人作品。'], ['Me quedé en casa viendo el directo.', '我留在家看直播。'], ['En el drama, ella se enamora de su jefe.', '剧里她爱上了老板。']]},
  {'tip': 'se 要随主语变：me dedico, te dedicas, se dedica, nos dedicamos…'}],
 [{'s': 'Mi madre ___ a la enseñanza.', 'o': ['dedica', 'se dedica', 'se dedican', 'dedicarse'], 'a': 1, 'e': 'dedicarse a 不能丢 se。'},
  {'s': '“我们相处得很好。”', 'o': ['Llevamos bien.', 'Nos llevamos bien.', 'Se llevan bien.', 'Nos llevamos bueno.'], 'a': 1, 'e': 'llevarse bien。'},
  {'s': 'Ya es tarde, me ___.', 'o': ['voy', 'va', 'vas', 'ido'], 'a': 0, 'e': 'irse：me voy = 我走了。'}])

unit('a2-12', '肯定命令式（tú）', 'Imperativo afirmativo (tú)', '语法',
 'tú 的肯定命令式 = 现在时第三人称单数：¡Escucha! ¡Come! 有 8 个常用不规则。代词连写在后面。',
 [{'t': [['原形', '命令式', '原形', '命令式'], ['decir', 'di', 'salir', 'sal'], ['hacer', 'haz', 'ser', 'sé'], ['ir', 've', 'tener', 'ten'], ['poner', 'pon', 'venir', 'ven']]},
  {'ex': [['¡Escucha esta canción!', '听听这首歌！'], ['Ven conmigo al concierto.', '和我一起去演唱会。'], ['Dímelo.', '告诉我（代词连写，加重音）'], ['Siéntate aquí.', '坐这儿。']]},
  {'tip': '连写代词后音节变多要加重音：mira → mírala，di → dímelo。'}],
 [{'s': '¡___ la tarea ahora! (hacer)', 'o': ['Hace', 'Haz', 'Hazte', 'Hago'], 'a': 1, 'e': 'hacer → haz。'},
  {'s': '“快来！”', 'o': ['¡Viene rápido!', '¡Ven rápido!', '¡Venir rápido!', '¡Vienes rápido!'], 'a': 1, 'e': 'venir → ven。'},
  {'s': '“看看它（la foto）！”', 'o': ['¡Mira la!', '¡Mírala!', '¡La mira!', '¡Miraló!'], 'a': 1, 'e': '连写并加重音。'}])

V = [
 {'th': '音乐与演出', 'w': [['debutar', 'v.', '出道', 'El grupo debutó en 2016.'], ['la gira', 'n.f.', '巡演', 'La gira empezó en julio.'], ['el escenario', 'n.m.', '舞台', 'Salieron al escenario.'], ['la canción principal', 'n.f.', '主打歌', 'La canción principal es «GO».'], ['sacar un álbum', '短语', '推出专辑', 'Sacaron un mini álbum.'], ['la coreografía', 'n.f.', '编舞', 'La coreografía es difícil.'], ['la letra', 'n.f.', '歌词', 'Me sé toda la letra.'], ['el público', 'n.m.', '观众', 'El público gritó.'], ['agotado, -a', 'adj.', '售罄的', 'Las entradas están agotadas.'], ['la firma de discos', 'n.f.', '签售会', 'Fui a una firma de discos.'], ['encabezar', 'v.', '担任头牌', 'Encabezaron el festival.'], ['el lightstick', 'n.m.', '应援棒', 'Encendimos los lightsticks.']]},
 {'th': '影视与追剧', 'w': [['el episodio', 'n.m.', '一集', 'Vi tres episodios seguidos.'], ['la temporada', 'n.f.', '季', 'Ya salió la segunda temporada.'], ['el / la protagonista', 'n.', '主角', 'La protagonista es abogada.'], ['el personaje', 'n.m.', '角色', 'Mi personaje favorito es él.'], ['el final', 'n.m.', '结局', 'El final me hizo llorar.'], ['los subtítulos', 'n.m.pl.', '字幕', 'Lo veo con subtítulos.'], ['estrenar', 'v.', '首播，首映', 'La serie se estrenó en enero.'], ['la trama', 'n.f.', '剧情', 'La trama es muy original.'], ['emocionante', 'adj.', '激动人心的', '¡Qué capítulo tan emocionante!'], ['enamorarse de', 'v.', '爱上', 'Se enamora de su vecino.']]},
 {'th': '旅行', 'w': [['el billete', 'n.m.', '票（车/机票）', 'Compré el billete de avión.'], ['el vuelo', 'n.m.', '航班', 'El vuelo sale a las diez.'], ['el aeropuerto', 'n.m.', '机场', 'Te espero en el aeropuerto.'], ['el alojamiento', 'n.m.', '住宿', 'Buscamos alojamiento barato.'], ['reservar', 'v.', '预订', 'Reservé una habitación.'], ['la maleta', 'n.f.', '行李箱', 'Mi maleta pesa mucho.'], ['viajar', 'v.', '旅行', 'Viajé con mi prima.'], ['el / la turista', 'n.', '游客', 'Hay muchos turistas.'], ['perderse', 'v.', '迷路', 'Nos perdimos en Seúl.'], ['visitar', 'v.', '参观', 'Visitamos un palacio.']]},
 {'th': '购物', 'w': [['la tienda', 'n.f.', '商店', 'Hay una tienda de K-pop.'], ['el precio', 'n.m.', '价格', '¿Qué precio tiene?'], ['caro, -a / barato, -a', 'adj.', '贵 / 便宜', 'Era muy caro.'], ['la talla', 'n.f.', '尺码', '¿Qué talla usas?'], ['probarse', 'v.', '试穿', '¿Puedo probármelo?'], ['pagar', 'v.', '付钱', 'Pagué con tarjeta.'], ['las rebajas', 'n.f.pl.', '打折季', 'Lo compré en rebajas.'], ['la camiseta', 'n.f.', 'T恤', 'Una camiseta del grupo.'], ['el regalo', 'n.m.', '礼物', 'Es un regalo para ti.'], ['devolver', 'v.', '退货；归还', 'Quiero devolver esto.']]},
 {'th': '情绪与性格', 'w': [['nervioso, -a', 'adj.', '紧张的', 'Estaba muy nerviosa.'], ['tímido, -a', 'adj.', '害羞的', 'De niña era tímida.'], ['simpático, -a', 'adj.', '亲切的', 'Es muy simpático.'], ['orgulloso, -a', 'adj.', '骄傲的', 'Estoy orgullosa de ti.'], ['emocionado, -a', 'adj.', '激动的', 'Estábamos emocionados.'], ['triste', 'adj.', '难过的', 'Me pone triste.'], ['enfadado, -a', 'adj.', '生气的', '¿Estás enfadado?'], ['divertido, -a', 'adj.', '有趣的', 'Es una chica divertida.'], ['cansadísimo, -a', 'adj.', '累极了', 'Estaba cansadísima.'], ['llorar', 'v.', '哭', 'Lloré con el final.']]},
 {'th': '网络与社交', 'w': [['subir', 'v.', '上传', 'Subió una foto nueva.'], ['seguir', 'v.', '关注', 'Sigo a todas en Instagram.'], ['el / la seguidor, -a', 'n.', '粉丝，关注者', 'Tiene millones de seguidores.'], ['el directo', 'n.m.', '直播', 'Hicieron un directo.'], ['comentar', 'v.', '评论', 'Comenté su vídeo.'], ['la publicación', 'n.f.', '帖子', 'Me gustó tu publicación.'], ['compartir', 'v.', '分享', 'Comparte el enlace.'], ['el mensaje', 'n.m.', '消息', 'Te mandé un mensaje.'], ['descargar', 'v.', '下载', 'Descargué la app.'], ['la pantalla', 'n.f.', '屏幕', 'Rompí la pantalla.']]},
]
