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
  {'h': '介词 + el / la / los / las que'},
  {'p': '关系词前有介词时，一般用“介词 + 冠词 + que”，冠词和先行词性数一致：el restaurante en el que cenamos；las escenas en las que llora；el actor con el que creció。指地点时 en el que 也可以换成 donde。'},
  {'ex': [['Es el chico con el que bailo.', '这就是和我一起跳舞的男孩'], ['La serie de la que te hablé.', '我跟你说过的那部剧'], ['Los días en los que no hay ensayo.', '不用排练的日子']]},
  {'tip': '介词 + 关系词时，介词不能丢：la persona con la que vivo。'}],
 [{'s': 'Es la ciudad ___ nací.', 'o': ['que', 'donde', 'lo que', 'quien'], 'a': 1, 'e': '地点用 donde。'},
  {'s': '___ necesito es dormir.', 'o': ['Que', 'Lo que', 'El que', 'Quien'], 'a': 1, 'e': 'lo que = 所……的事。'},
  {'s': 'Es la amiga con ___ viajé a Seúl.', 'o': ['que', 'la que', 'lo que', 'el que'], 'a': 1, 'e': 'amiga 阴性单数，介词 con 后用 la que。'}])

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

unit('b1-11', '时间从句与虚拟式', 'Oraciones temporales', '语法',
 'cuando、en cuanto、hasta que、mientras 等时间连词：说将来的事用虚拟式；说习惯或已经发生的事用陈述式。antes de que 永远用虚拟式。',
 [{'t': [['情况', '语气', '例句'], ['指将来', '虚拟式', 'Cuando salga el álbum, lo compraré.'], ['习惯（每次都）', '陈述式', 'Cuando sale un álbum, lo compro.'], ['过去已发生', '陈述式', 'Cuando salió el álbum, lo compré.']]},
  {'h': '常用时间连词'},
  {'ex': [['En cuanto lleguen las entradas, te aviso.', '票一到我就告诉你（en cuanto = 一……就）'], ['Esperaré hasta que termine el concierto.', '我会一直等到演唱会结束'], ['Mientras estés en Madrid, puedes quedarte en mi casa.', '你在马德里期间可以住我家'], ['Te lo digo antes de que te vayas.', '在你走之前告诉你（antes de que 永远 + 虚拟式）'], ['Después de que termine la gira, descansarán.', '巡演结束之后她们会休息']]},
  {'tip': '主语相同时用原形：Antes de salir, cierro la puerta.（不说 antes de que salga yo）'}],
 [{'s': 'Cuando ___ a Madrid, iremos al concierto.', 'o': ['vienes', 'vengas', 'vendrás', 'viniste'], 'a': 1, 'e': 'cuando 指将来 → 虚拟式 vengas。'},
  {'s': 'Siempre que ___ K-pop, me pongo contenta.', 'o': ['escucho', 'escuche', 'escucharé', 'escuchara'], 'a': 0, 'e': '习惯性的事 → 陈述式。'},
  {'s': 'Llámame antes de que ___ el tren.', 'o': ['sale', 'salga', 'saldrá', 'salió'], 'a': 1, 'e': 'antes de que + 虚拟式。'}])

unit('b1-12', '可能性与推测', 'Expresar probabilidad', '语法',
 '表达“可能、也许”：a lo mejor + 陈述式；es probable que / puede que + 虚拟式；quizá(s) / tal vez 两者都行，越不确定越常用虚拟式。将来时还能表示对现在的猜测。',
 [{'t': [['结构', '语气', '例句'], ['a lo mejor', '陈述式', 'A lo mejor vienen a España.'], ['seguramente / probablemente', '陈述式', 'Seguramente sacarán un álbum.'], ['quizá(s) / tal vez', '陈述式或虚拟式', 'Quizá vengan / Quizá vienen.'], ['es probable / es posible que', '虚拟式', 'Es probable que haya más fechas.'], ['puede que', '虚拟式', 'Puede que llueva mañana.']]},
  {'h': '用将来时猜测现在'},
  {'ex': [['¿Dónde está Lucía? — Estará en el ensayo.', '露西亚在哪？——大概在排练吧'], ['Tendrá unos veinte años.', '她大概二十岁左右']]},
  {'tip': 'a lo mejor 后面绝不用虚拟式：A lo mejor voy（不说 a lo mejor vaya）。'}],
 [{'s': 'A lo mejor ___ (ellas) a Barcelona.', 'o': ['vayan', 'van', 'fueran', 'irían'], 'a': 1, 'e': 'a lo mejor + 陈述式。'},
  {'s': 'Es probable que ___ más fechas.', 'o': ['hay', 'haya', 'habrá', 'había'], 'a': 1, 'e': 'es probable que + 虚拟式。'},
  {'s': '—¿Qué hora es? —No sé, ___ las diez.', 'o': ['serán', 'sean', 'son seguro', 'fueran'], 'a': 0, 'e': '将来时表示对现在的推测。'}])

unit('b1-13', '评价句中的虚拟式', 'Valorar con subjuntivo', '语法',
 '“es + 形容词/名词 + que”和“me parece + 形容词 + que”这类评价句后面用虚拟式；但表示“确定”的 es verdad / está claro / es evidente que 用陈述式。',
 [{'t': [['评价', '例句'], ['es normal / lógico que', 'Es normal que estés nerviosa.'], ['es una pena / lástima que', 'Es una pena que no vengan.'], ['es increíble que', 'Es increíble que tenga solo 20 años.'], ['me parece bien / mal que', 'Me parece bien que descanses.'], ['me molesta / me encanta que', 'Me molesta que hablen en el cine.']]},
  {'h': '确定 vs 评价'},
  {'ex': [['Es verdad que es muy buena actriz.', '她确实是个好演员（确定 → 陈述式）'], ['Es increíble que sea tan buena actriz.', '她演得这么好真不可思议（评价 → 虚拟式）']]},
  {'p': '评价已经发生的事，用虚拟式现在完成时：Me alegra que hayas venido. 没有具体主语时用原形：Es importante descansar.'}],
 [{'s': 'Es normal que ___ nerviosa antes del examen.', 'o': ['estás', 'estés', 'estarás', 'estar'], 'a': 1, 'e': '评价 + 虚拟式。'},
  {'s': 'Está claro que ___ mucho talento.', 'o': ['tiene', 'tenga', 'tuviera', 'tendría'], 'a': 0, 'e': 'está claro que 表示确定 → 陈述式。'},
  {'s': 'Me alegra que ___ (tú) a la fiesta ayer.', 'o': ['vengas', 'hayas venido', 'has venido', 'vendrás'], 'a': 1, 'e': '评价已发生的事 → 虚拟式现在完成时。'}])

unit('b1-14', '让步与目的', 'Concesión y finalidad', '语法',
 'aunque + 陈述式 = 虽然（事实）；aunque + 虚拟式 = 即使（假设或不重要）。为了让别人做某事：para que + 虚拟式；sin que + 虚拟式 = 在……没有……的情况下。主语相同用 para / sin + 原形。',
 [{'t': [['结构', '意思', '例句'], ['aunque + 陈述式', '虽然（我知道是事实）', 'Aunque llueve, voy a salir.'], ['aunque + 虚拟式', '即使（不确定/无所谓）', 'Aunque llueva, voy a salir.'], ['a pesar de que', '尽管', 'A pesar de que estaba cansada, bailó.'], ['para que + 虚拟式', '为了让（别人）', 'Te lo explico para que lo entiendas.'], ['sin que + 虚拟式', '在……不……的情况下', 'Salí sin que me vieran.']]},
  {'h': '主语相同就用原形'},
  {'ex': [['Estudio para aprobar.', '我学习是为了考过（同一主语）'], ['Estudio para que mis padres estén contentos.', '我学习是为了让父母高兴（不同主语）']]},
  {'tip': '主句是过去时，para que / sin que 后面用虚拟式过去时（见第四单元）：Lo dijo para que lo supiéramos.'}],
 [{'s': 'Aunque ___ cansada, terminó el ensayo.', 'o': ['estaba', 'estuviera', 'esté', 'estará'], 'a': 0, 'e': '已知事实 → 陈述式。'},
  {'s': 'Te presto el libro para que lo ___.', 'o': ['lees', 'leas', 'leer', 'leerás'], 'a': 1, 'e': 'para que + 虚拟式。'},
  {'s': 'Estudio coreano para ___ las series sin subtítulos.', 'o': ['entienda', 'entender', 'que entienda', 'entiendo'], 'a': 1, 'e': '主语相同 → para + 原形。'}])

unit('b1-15', '关系从句进阶', 'Relativos (II)', '语法',
 'cuyo, cuya, cuyos, cuyas = “其……”，和后面的名词性数一致；lo que / lo cual 可以指代前面整件事；quien 可以不带先行词，泛指“谁……”。',
 [{'t': [['结构', '例句'], ['cuyo + 名词', 'Es un grupo cuyas canciones conozco.'], ['lo que / lo cual（指整句）', 'Llegó tarde, lo que me molestó.'], ['quien（泛指）', 'Quien quiera venir, que venga.'], ['el / la que（泛指）', 'El que llegue primero, gana.']]},
  {'h': '注意 cuyo 的一致'},
  {'p': 'cuyo 跟后面的名词一致，不跟先行词：la cantante cuyo hermano es actor（hermano 阳性 → cuyo）。'},
  {'tip': '非限定从句（有逗号）指人时可以用 quien：Mi prima, quien vive en Osaka, vino ayer.'}],
 [{'s': 'Es una actriz ___ películas me encantan.', 'o': ['cuyo', 'cuyas', 'cuya', 'que sus'], 'a': 1, 'e': 'cuyas 与 películas（阴性复数）一致。'},
  {'s': 'No vino, ___ me sorprendió.', 'o': ['lo que', 'que', 'la que', 'cual'], 'a': 0, 'e': 'lo que 指代前面整件事。'},
  {'s': '___ quiera entradas, que se dé prisa.', 'o': ['Quien', 'Que', 'Cual', 'Cuyo'], 'a': 0, 'e': 'quien 泛指“谁……”。'}])

unit('b1-16', '虚拟式过去时', 'Pretérito imperfecto de subjuntivo', '时态',
 '构成：简单过去时 ellos 形式去掉 -ron，加 -ra, -ras, -ra, -ramos, -rais, -ran（hablaron → hablara；tuvieron → tuviera）。主句是过去时或条件式时，从句该用虚拟式就用虚拟式过去时。',
 [{'t': [['原形', 'ellos（简单过去时）', '虚拟式过去时'], ['hablar', 'hablaron', 'hablara, hablaras, hablara…'], ['tener', 'tuvieron', 'tuviera'], ['ser / ir', 'fueron', 'fuera'], ['poder', 'pudieron', 'pudiera'], ['decir', 'dijeron', 'dijera']]},
  {'h': '时态配合'},
  {'ex': [['Quiero que vengas. → Quería que vinieras.', '主句现在时 → 虚拟式现在时；主句过去时 → 虚拟式过去时'], ['Me pidió que la llamara.', '她让我给她打电话（转述请求）'], ['Esperaban que los fans disfrutaran.', '她们希望粉丝们喜欢'], ['Me gustaría que vinieras.', '我希望你能来（条件式 + 虚拟式过去时）']]},
  {'tip': 'nosotros 形式重音前移要加重音符号：habláramos, tuviéramos, fuéramos。'}],
 [{'s': 'Mi madre me pidió que ___ temprano.', 'o': ['vuelva', 'volviera', 'volveré', 'vuelvo'], 'a': 1, 'e': '主句过去时 → 虚拟式过去时。'},
  {'s': 'tener 的虚拟式过去时（yo）是？', 'o': ['tenera', 'tuviera', 'tuvera', 'teniera'], 'a': 1, 'e': 'tuvieron → tuviera。'},
  {'s': 'Me gustaría que ___ conmigo.', 'o': ['vengas', 'vinieras', 'vendrás', 'vienes'], 'a': 1, 'e': '条件式 + que + 虚拟式过去时。'}])

unit('b1-17', 'si 条件句', 'Oraciones condicionales con si', '语法',
 '可能实现：si + 陈述式现在时，主句用现在时 / 将来时 / 命令式。与现在事实相反或不太可能：si + 虚拟式过去时，主句用条件式。si 后面不能用将来时或条件式。',
 [{'t': [['类型', 'si 从句', '主句', '例句'], ['真实可能', '现在时', '将来时 / 现在时 / 命令式', 'Si tengo dinero, iré al concierto.'], ['不太可能 / 与现在相反', '虚拟式过去时', '条件式', 'Si tuviera dinero, iría al concierto.']]},
  {'h': '常见说法'},
  {'ex': [['Si yo fuera tú, no le diría nada.', '要是我是你，我什么都不跟他说'], ['Si pudiera, viviría en Seúl.', '要是可以，我会住在首尔'], ['Si vienes, avísame.', '你来的话告诉我（命令式）']]},
  {'tip': '错误：si tendría / si tendré。si 后面永远不接条件式和将来时。'}],
 [{'s': 'Si ___ más tiempo, aprendería japonés.', 'o': ['tengo', 'tuviera', 'tendría', 'tendré'], 'a': 1, 'e': '与现在相反 → si + 虚拟式过去时。'},
  {'s': 'Si mañana hace sol, ___ a la playa.', 'o': ['iremos', 'iríamos', 'fuéramos', 'vayamos'], 'a': 0, 'e': '真实可能 → 主句将来时。'},
  {'s': 'Si yo ___ tú, se lo diría.', 'o': ['soy', 'fuera', 'sería', 'sea'], 'a': 1, 'e': '固定说法 si yo fuera tú。'}])

V = [
 {'th': '娱乐圈与行业', 'w': [['la agencia', 'n.f.', '经纪公司', 'Firmó con una nueva agencia.'], ['el / la aprendiz', 'n.', '练习生', 'Fue aprendiz durante cinco años.'], ['la audición', 'n.f.', '试镜，选拔', 'Pasó la audición a los quince.'], ['el contrato', 'n.m.', '合同', 'Renovaron el contrato.'], ['el regreso', 'n.m.', '回归', 'Esperamos su regreso.'], ['las ventas', 'n.f.pl.', '销量', 'Batió récords de ventas.'], ['el récord', 'n.m.', '纪录', 'Rompió un récord.'], ['la industria', 'n.f.', '行业', 'La industria del K-pop crece.'], ['el / la representante', 'n.', '经纪人', 'Habló su representante.'], ['la polémica', 'n.f.', '争议', 'Hubo mucha polémica.']]},
 {'th': '剧集评论', 'w': [['el guion', 'n.m.', '剧本', 'El guion está muy bien escrito.'], ['el / la guionista', 'n.', '编剧', 'La guionista es famosa.'], ['la actuación', 'n.f.', '演技；表演', 'Su actuación me convenció.'], ['el reparto', 'n.m.', '演员阵容', 'Tiene un reparto increíble.'], ['la audiencia', 'n.f.', '收视率；观众', 'Tuvo mucha audiencia.'], ['recomendar', 'v.', '推荐', 'Te la recomiendo.'], ['predecible', 'adj.', '可预测的', 'El final era predecible.'], ['conmovedor, -a', 'adj.', '感人的', 'Una historia conmovedora.'], ['la crítica', 'n.f.', '评论；批评', 'Recibió buenas críticas.'], ['engancharse a', 'v.', '追剧上瘾', 'Me enganché a la serie.']]},
 {'th': '学习与工作', 'w': [['aprobar', 'v.', '考试通过', 'Aprobé el DELE.'], ['suspender', 'v.', '考试不及格', 'Suspendí matemáticas.'], ['la beca', 'n.f.', '奖学金', 'Conseguí una beca.'], ['el / la jefe, -a', 'n.', '老板', 'Mi jefa es muy estricta.'], ['la entrevista', 'n.f.', '面试；采访', 'Tengo una entrevista.'], ['el sueldo', 'n.m.', '工资', 'El sueldo es bajo.'], ['solicitar', 'v.', '申请', 'Solicité el puesto.'], ['el plazo', 'n.m.', '期限', 'El plazo termina mañana.'], ['la experiencia', 'n.f.', '经验', 'No tengo experiencia.'], ['esforzarse', 'v.', '努力', 'Se esfuerza mucho.']]},
 {'th': '感受与观点', 'w': [['opinar', 'v.', '认为', '¿Qué opinas?'], ['estar de acuerdo', '短语', '同意', 'Estoy de acuerdo contigo.'], ['dudar', 'v.', '怀疑', 'Dudo que venga.'], ['esperar', 'v.', '希望；等待', 'Espero que te guste.'], ['ojalá', 'interj.', '但愿', '¡Ojalá ganen!'], ['echar de menos', '短语', '想念', 'Te echo de menos.'], ['agobiado, -a', 'adj.', '压力大的', 'Estoy agobiada.'], ['ilusionado, -a', 'adj.', '满怀期待的', 'Está muy ilusionada.'], ['decepcionado, -a', 'adj.', '失望的', 'Me quedé decepcionado.'], ['merecer la pena', '短语', '值得', 'Merece la pena verla.']]},
]
