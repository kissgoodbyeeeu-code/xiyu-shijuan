U = []
def unit(id, title, es, cat, sum, body, q):
    U.append(dict(id=id, title=title, es=es, cat=cat, sum=sum, body=body, q=q))

unit('b1-01', '将来时', 'Futuro simple', '时态',
 '原形 + 词尾 -é, -ás, -á, -emos, -éis, -án，三类动词共用。表示将来，也能表示对现在的猜测。',
 [{'t': [['', 'hablar', '不规则词根'], ['yo', 'hablaré', 'tener → tendr-é'], ['tú', 'hablarás', 'poder → podr-ás'], ['él', 'hablará', 'hacer → har-á'], ['nosotros', 'hablaremos', 'decir → dir-emos'], ['vosotros', 'hablaréis', 'salir → saldr-éis'], ['ellos', 'hablarán', 'venir → vendr-án / saber → sabr-án']]},
  {'ex': [['El grupo sacará un nuevo álbum en primavera.', '组合春天将推出新专辑。'], ['¿Dónde estará Hanni ahora? Estará en el ensayo.', '她现在在哪？大概在排练吧（猜测）。']]},
  {'tip': 'ir a + 原形更口语、更“有计划”；将来时更书面，或带猜测语气。'}],
 [{'s': 'El año que viene ___ a Corea. (yo, ir)', 'o': ['iré', 'voy a irá', 'iría', 'iba'], 'a': 0, 'e': 'ir 规则：iré。'},
  {'s': 'tener 的将来时 nosotros：', 'o': ['teneremos', 'tendremos', 'tenremos', 'tuvimos'], 'a': 1, 'e': '不规则词根 tendr-。'},
  {'s': '—¿Qué hora es? —No sé, ___ las diez.', 'o': ['son', 'serán', 'fueron', 'eran'], 'a': 1, 'e': '将来时表示对现在的猜测。'}])

unit('b1-02', '条件式', 'Condicional simple', '时态',
 '原形 + -ía, -ías, -ía, -íamos, -íais, -ían，不规则词根和将来时一样。用于礼貌请求、建议、假设和“过去的将来”。',
 [{'t': [['用法', '例句'], ['礼貌请求', '¿Podrías ayudarme?'], ['建议', 'Yo que tú, vería ese drama.'], ['愿望', 'Me gustaría ir al fanmeeting.'], ['假设（配合过去虚拟式）', 'Si tuviera dinero, iría a todos los conciertos.'], ['过去的将来', 'Dijo que vendría.']]},
  {'tip': '“我想要”最礼貌的说法：Me gustaría… / Quería…（未完成过去时也表示客气）。'}],
 [{'s': '___ un café, por favor. (querer, 礼貌)', 'o': ['Quiero', 'Querría', 'Quise', 'Querré'], 'a': 1, 'e': '条件式表示礼貌。'},
  {'s': 'Yo que tú, no lo ___. (hacer)', 'o': ['hacería', 'haría', 'hará', 'hacía'], 'a': 1, 'e': 'hacer 词根 har-。'},
  {'s': 'Me dijo que ___ al día siguiente. (venir)', 'o': ['vendría', 'vendrá', 'venía', 'viene'], 'a': 0, 'e': '过去的将来用条件式。'}])

unit('b1-03', '现在虚拟式：构成', 'Presente de subjuntivo: formas', '时态',
 '从现在时 yo 形式出发，去掉 -o，-ar 动词换 e 系词尾，-er/-ir 动词换 a 系词尾，元音“对调”。',
 [{'t': [['', 'hablar', 'comer', 'vivir', 'tener (tengo)'], ['yo', 'hable', 'coma', 'viva', 'tenga'], ['tú', 'hables', 'comas', 'vivas', 'tengas'], ['él', 'hable', 'coma', 'viva', 'tenga'], ['nosotros', 'hablemos', 'comamos', 'vivamos', 'tengamos'], ['vosotros', 'habléis', 'comáis', 'viváis', 'tengáis'], ['ellos', 'hablen', 'coman', 'vivan', 'tengan']]},
  {'h': '六个完全不规则'},
  {'p': 'ser → sea, ir → vaya, estar → esté, haber → haya, saber → sepa, dar → dé。'},
  {'tip': '词根变化动词同样“靴子型”：quiera, quieras… queramos；pueda… podamos。'}],
 [{'s': 'hacer 的现在虚拟式 yo：', 'o': ['hace', 'haga', 'haca', 'hiciera'], 'a': 1, 'e': '从 hago 去 -o 加 -a。'},
  {'s': 'ir 的现在虚拟式 ellos：', 'o': ['van', 'vayan', 'iran', 'fueran'], 'a': 1, 'e': '不规则：vaya, vayan。'},
  {'s': 'Espero que (tú) ___ bien. (estar)', 'o': ['estás', 'estés', 'estes', 'esté'], 'a': 1, 'e': 'estar → esté，tú 为 estés。'}])

unit('b1-04', '虚拟式：愿望与情感', 'Subjuntivo: deseos y sentimientos', '语法',
 '主句表达愿望、情感，且从句主语不同 → 从句用虚拟式。主语相同就用原形。',
 [{'t': [['主句', '例句'], ['querer / esperar que', 'Espero que ganen el premio.'], ['ojalá (que)', 'Ojalá vengan a España.'], ['me alegra / me encanta que', 'Me alegra que te guste la canción.'], ['me molesta / me da pena que', 'Me da pena que se separe el grupo.']]},
  {'h': '同主语 vs 不同主语'},
  {'ex': [['Quiero ir al concierto.', '我想去（同一个人 → 原形）'], ['Quiero que vayas al concierto.', '我想让你去（不同人 → 虚拟式）']]},
  {'tip': 'ojalá 后面永远用虚拟式。'}],
 [{'s': 'Ojalá ___ entradas. (nosotros, conseguir)', 'o': ['conseguimos', 'consigamos', 'conseguiremos', 'consiguemos'], 'a': 1, 'e': 'ojalá + 虚拟式；e→i 变化：consigamos。'},
  {'s': 'Quiero ___ coreano.', 'o': ['que aprenda', 'aprender', 'que aprendo', 'aprenda'], 'a': 1, 'e': '同主语用原形。'},
  {'s': 'Me alegra que (tú) ___ aquí.', 'o': ['estás', 'estés', 'estar', 'eres'], 'a': 1, 'e': '情感 + que + 虚拟式。'}])

unit('b1-05', '虚拟式：建议、怀疑与否定', 'Subjuntivo: consejo, duda, negación', '语法',
 '建议、要求、怀疑、否定看法后面的从句用虚拟式；肯定的看法（creo que, es verdad que）用陈述式。',
 [{'t': [['陈述式（肯定）', '虚拟式（否定/怀疑）'], ['Creo que es verdad.', 'No creo que sea verdad.'], ['Es cierto que vienen.', 'Dudo que vengan.'], ['Pienso que tiene razón.', 'No pienso que tenga razón.']]},
  {'ex': [['Te recomiendo que veas este drama.', '建议'], ['Es importante que practiques cada día.', '无人称评价 es + adj + que'], ['Es posible que lancen un single.', '可能性']]},
  {'tip': '“es + 评价形容词 + que”几乎都接虚拟式，但 es verdad / cierto / obvio que 接陈述式。'}],
 [{'s': 'No creo que ___ mañana. (llover)', 'o': ['llueve', 'llueva', 'lloverá', 'llovía'], 'a': 1, 'e': '否定看法 + 虚拟式。'},
  {'s': 'Creo que el drama ___ muy bueno.', 'o': ['sea', 'es', 'esté', 'ser'], 'a': 1, 'e': '肯定看法用陈述式。'},
  {'s': 'Te aconsejo que ___ temprano. (salir)', 'o': ['sales', 'salgas', 'salir', 'saldrás'], 'a': 1, 'e': '建议 + 虚拟式；salgo → salgas。'}])

unit('b1-06', '过去完成时', 'Pretérito pluscuamperfecto', '时态',
 'había + 过去分词，表示“过去的过去”：在另一个过去动作之前已经完成。',
 [{'t': [['yo', 'tú', 'él', 'nosotros', 'vosotros', 'ellos'], ['había', 'habías', 'había', 'habíamos', 'habíais', 'habían']]},
  {'ex': [['Cuando llegué, el concierto ya había empezado.', '我到的时候演唱会已经开始了。'], ['Nunca había visto un drama tan bueno.', '我从没看过这么好的剧。']]},
  {'tip': '常和 ya, todavía no, nunca, antes 连用。'}],
 [{'s': 'Cuando encendí la tele, el episodio ya ___.', 'o': ['terminó', 'había terminado', 'ha terminado', 'terminaba'], 'a': 1, 'e': '比“打开电视”更早完成。'},
  {'s': 'había + ___', 'o': ['原形', '过去分词', '副动词', '虚拟式'], 'a': 1, 'e': '复合时态都用过去分词。'}])

unit('b1-07', '命令式（全部人称与否定）', 'Imperativo completo', '语法',
 'usted / ustedes / nosotros 的命令式和否定命令式都借用现在虚拟式。否定时代词放在动词前。',
 [{'t': [['', '肯定', '否定'], ['tú', 'habla / come', 'no hables / no comas'], ['usted', 'hable / coma', 'no hable / no coma'], ['nosotros', 'hablemos', 'no hablemos'], ['vosotros', 'hablad / comed', 'no habléis / no comáis'], ['ustedes', 'hablen / coman', 'no hablen / no coman']]},
  {'ex': [['Dímelo. / No me lo digas.', '告诉我 / 别告诉我'], ['Siéntense, por favor.', '请坐（您们）'], ['¡Vamos! / ¡No nos vayamos!', '走吧 / 我们别走']]},
  {'tip': '肯定：代词连写在后；否定：代词放在 no 和动词之间。'}],
 [{'s': '“别担心！”（tú）', 'o': ['¡No preocúpate!', '¡No te preocupes!', '¡No te preocupas!', '¡Preocúpate no!'], 'a': 1, 'e': '否定命令式用虚拟式，代词前置。'},
  {'s': 'Señora, ___ aquí, por favor. (firmar)', 'o': ['firma', 'firme', 'firmad', 'firmas'], 'a': 1, 'e': 'usted 用虚拟式 firme。'}])

unit('b1-08', '关系代词', 'Pronombres relativos', '语法',
 'que 最常用，人和物都行；donde 指地点；lo que = 所……的事；quien 指人（常在介词后）。',
 [{'t': [['关系词', '例句'], ['que', 'La canción que más me gusta es «Supernova».'], ['donde', 'Es el estadio donde actuaron.'], ['lo que', 'Lo que más me gusta es su voz.'], ['quien / quienes', 'La chica con quien hablé es fan de ILLIT.'], ['el / la que', 'El chico del que te hablé.']]},
  {'tip': '介词 + 关系词时，介词不能丢：la persona con la que vivo。'}],
 [{'s': 'Es la ciudad ___ nací.', 'o': ['que', 'donde', 'lo que', 'quien'], 'a': 1, 'e': '地点用 donde。'},
  {'s': '___ necesito es dormir.', 'o': ['Que', 'Lo que', 'El que', 'Quien'], 'a': 1, 'e': 'lo que = 所……的事。'}])

unit('b1-09', '无人称 se 与被动 se', 'Se impersonal y pasivo', '语法',
 'se + 第三人称动词，表示“人们……”或“被……”。被动 se 时动词和后面的名词单复数一致。',
 [{'ex': [['En España se cena muy tarde.', '在西班牙人们很晚吃晚饭（无人称）'], ['Se venden entradas aquí.', '这里卖票（被动，复数）'], ['Se busca bailarina.', '招聘女舞者'], ['¿Cómo se dice «fighting» en español?', '西语怎么说……']]},
  {'tip': 'Se vende piso / Se venden pisos：动词跟着名词变单复数。'}],
 [{'s': 'En esta tienda se ___ álbumes firmados.', 'o': ['vende', 'venden', 'vendo', 'vendemos'], 'a': 1, 'e': '被动 se 与 álbumes 一致。'},
  {'s': '¿Cómo ___ escribe tu nombre?', 'o': ['te', 'se', 'le', 'lo'], 'a': 1, 'e': '无人称 se。'}])

unit('b1-10', '转述引语（基础）', 'Estilo indirecto', '语法',
 '转述别人的话：现在时→未完成过去时，简单过去时→过去完成时，将来时→条件式；人称和时间词也跟着换。',
 [{'t': [['直接引语', '间接引语'], ['«Estoy cansada.»', 'Dijo que estaba cansada.'], ['«Volveremos pronto.»', 'Dijeron que volverían pronto.'], ['«Ayer grabé el MV.»', 'Contó que el día anterior había grabado el MV.']]},
  {'t': [['原词', '转述'], ['hoy', 'ese día'], ['mañana', 'al día siguiente'], ['ayer', 'el día anterior'], ['aquí', 'allí']]},
  {'tip': '主句是现在时（dice que…）时，从句时态不需要后移。'}],
 [{'s': 'Ella dijo: «Tengo hambre». → Dijo que ___ hambre.', 'o': ['tiene', 'tenía', 'tendrá', 'tuvo'], 'a': 1, 'e': '现在时 → 未完成过去时。'},
  {'s': '«Iremos mañana.» → Dijeron que irían ___.', 'o': ['mañana', 'al día siguiente', 'ayer', 'hoy'], 'a': 1, 'e': 'mañana → al día siguiente。'}])

V = [
 {'th': '娱乐圈与行业', 'w': [['la agencia', 'n.f.', '经纪公司', 'Firmó con una nueva agencia.'], ['el / la aprendiz', 'n.', '练习生', 'Fue aprendiz durante cinco años.'], ['la audición', 'n.f.', '试镜，选拔', 'Pasó la audición a los quince.'], ['el contrato', 'n.m.', '合同', 'Renovaron el contrato.'], ['el regreso', 'n.m.', '回归', 'Esperamos su regreso.'], ['las ventas', 'n.f.pl.', '销量', 'Batió récords de ventas.'], ['el récord', 'n.m.', '纪录', 'Rompió un récord.'], ['la industria', 'n.f.', '行业', 'La industria del K-pop crece.'], ['el / la representante', 'n.', '经纪人', 'Habló su representante.'], ['la polémica', 'n.f.', '争议', 'Hubo mucha polémica.']]},
 {'th': '剧集评论', 'w': [['el guion', 'n.m.', '剧本', 'El guion está muy bien escrito.'], ['el / la guionista', 'n.', '编剧', 'La guionista es famosa.'], ['la actuación', 'n.f.', '演技；表演', 'Su actuación me convenció.'], ['el reparto', 'n.m.', '演员阵容', 'Tiene un reparto increíble.'], ['la audiencia', 'n.f.', '收视率；观众', 'Tuvo mucha audiencia.'], ['recomendar', 'v.', '推荐', 'Te la recomiendo.'], ['predecible', 'adj.', '可预测的', 'El final era predecible.'], ['conmovedor, -a', 'adj.', '感人的', 'Una historia conmovedora.'], ['la crítica', 'n.f.', '评论；批评', 'Recibió buenas críticas.'], ['engancharse a', 'v.', '追剧上瘾', 'Me enganché a la serie.']]},
 {'th': '学习与工作', 'w': [['aprobar', 'v.', '考试通过', 'Aprobé el DELE.'], ['suspender', 'v.', '考试不及格', 'Suspendí matemáticas.'], ['la beca', 'n.f.', '奖学金', 'Conseguí una beca.'], ['el / la jefe, -a', 'n.', '老板', 'Mi jefa es muy estricta.'], ['la entrevista', 'n.f.', '面试；采访', 'Tengo una entrevista.'], ['el sueldo', 'n.m.', '工资', 'El sueldo es bajo.'], ['solicitar', 'v.', '申请', 'Solicité el puesto.'], ['el plazo', 'n.m.', '期限', 'El plazo termina mañana.'], ['la experiencia', 'n.f.', '经验', 'No tengo experiencia.'], ['esforzarse', 'v.', '努力', 'Se esfuerza mucho.']]},
 {'th': '感受与观点', 'w': [['opinar', 'v.', '认为', '¿Qué opinas?'], ['estar de acuerdo', '短语', '同意', 'Estoy de acuerdo contigo.'], ['dudar', 'v.', '怀疑', 'Dudo que venga.'], ['esperar', 'v.', '希望；等待', 'Espero que te guste.'], ['ojalá', 'interj.', '但愿', '¡Ojalá ganen!'], ['echar de menos', '短语', '想念', 'Te echo de menos.'], ['agobiado, -a', 'adj.', '压力大的', 'Estoy agobiada.'], ['ilusionado, -a', 'adj.', '满怀期待的', 'Está muy ilusionada.'], ['decepcionado, -a', 'adj.', '失望的', 'Me quedé decepcionado.'], ['merecer la pena', '短语', '值得', 'Merece la pena verla.']]},
]
