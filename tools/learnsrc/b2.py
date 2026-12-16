U = []
def unit(id, title, es, cat, sum, body, q):
    U.append(dict(id=id, title=title, es=es, cat=cat, sum=sum, body=body, q=q))

unit('b2-01', '过去虚拟式', 'Pretérito imperfecto de subjuntivo', '时态',
 '从简单过去时 ellos 形式出发，去掉 -ron，加 -ra, -ras, -ra, -ramos, -rais, -ran（另有 -se 形式）。主句是过去时或条件式时，从句虚拟式用它。',
 [{'t': [['原形', 'ellos 过去时', '过去虚拟式 yo'], ['hablar', 'hablaron', 'hablara'], ['tener', 'tuvieron', 'tuviera'], ['ser / ir', 'fueron', 'fuera'], ['hacer', 'hicieron', 'hiciera'], ['decir', 'dijeron', 'dijera']]},
  {'ex': [['Quería que vinieras al concierto.', '我（当时）想让你来演唱会。'], ['Me gustaría que sacaran un álbum completo.', '我希望他们出一张正规专辑。'], ['Bailaba como si nadie la mirara.', '她跳舞仿佛没人在看。']]},
  {'h': '愿望与遗憾'},
  {'ex': [['Ojalá estuvieras aquí.', '要是你在这儿就好了（与现在相反）'], ['Ojalá hubiera estudiado más.', '要是我当时多学点就好了（对过去的遗憾，虚拟式过去完成时）'], ['Me habría gustado que vinieras.', '我本来希望你能来']]},
  {'tip': 'nosotros 形式要加重音：habláramos, tuviéramos。como si 后面永远接过去虚拟式。'}],
 [{'s': 'Le pedí que me ___ la verdad. (decir)', 'o': ['diga', 'dijera', 'decía', 'dijo'], 'a': 1, 'e': '主句过去时，从句过去虚拟式。'},
  {'s': 'tener 的过去虚拟式 nosotros：', 'o': ['tuviéramos', 'tenéramos', 'tuvieramos', 'tengamos'], 'a': 0, 'e': '带重音 tuviéramos。'},
  {'s': 'Habla como si lo ___ todo. (saber)', 'o': ['sabe', 'sepa', 'supiera', 'sabría'], 'a': 2, 'e': 'como si + 过去虚拟式。'}])

unit('b2-02', '条件句', 'Oraciones condicionales', '语法',
 '三类条件句：可能实现（si + 现在时）、现在不太可能（si + 过去虚拟式 → 条件式）、过去没实现（si + 过去完成虚拟式 → 条件完成式）。',
 [{'t': [['类型', 'si 从句', '主句', '例句'], ['真实可能', '现在时', '现在/将来/命令', 'Si tengo tiempo, iré.'], ['现在假设', '过去虚拟式', '条件式', 'Si tuviera tiempo, iría.'], ['过去假设', '过去完成虚拟式', '条件完成式', 'Si hubiera tenido tiempo, habría ido.']]},
  {'tip': 'si 后面绝不用将来时和条件式：✗ Si tendré… / ✗ Si tendría…'}],
 [{'s': 'Si ___ rica, compraría todos los álbumes.', 'o': ['soy', 'fuera', 'sería', 'seré'], 'a': 1, 'e': '现在假设：si + 过去虚拟式。'},
  {'s': 'Si hubiera estudiado, ___ aprobado.', 'o': ['habría', 'había', 'habré', 'haya'], 'a': 0, 'e': '过去假设：条件完成式。'},
  {'s': 'Si mañana hace sol, ___ a la playa.', 'o': ['iríamos', 'iremos', 'fuéramos', 'hubiéramos ido'], 'a': 1, 'e': '真实可能：将来时。'}])

unit('b2-03', '时间从句与虚拟式', 'Subjuntivo en oraciones temporales', '语法',
 'cuando, en cuanto, hasta que, antes de que 等引导的从句：说的是将来还没发生的事用虚拟式，习惯或已发生的事用陈述式。antes de que 永远接虚拟式。',
 [{'t': [['将来（虚拟式）', '习惯/过去（陈述式）'], ['Cuando salga el MV, lo veré.', 'Cuando sale un MV, lo veo.'], ['En cuanto llegues, avísame.', 'En cuanto llegó, me avisó.']]},
  {'ex': [['Esperaré hasta que termine el ensayo.', '我会等到排练结束。'], ['Compra las entradas antes de que se agoten.', '在票卖完之前买。']]},
  {'tip': 'cuando 引导将来从句时用虚拟式，不能用将来时：✗ Cuando tendré dinero…'}],
 [{'s': 'Cuando ___ a Madrid, te llamaré.', 'o': ['llegaré', 'llegue', 'llego', 'llegara'], 'a': 1, 'e': '将来的事用虚拟式。'},
  {'s': 'Siempre me llama cuando ___ triste.', 'o': ['está', 'esté', 'estará', 'estuviera'], 'a': 0, 'e': '习惯用陈述式。'}])

unit('b2-04', '让步：aunque', 'Concesivas', '语法',
 'aunque + 陈述式 = 虽然（事实）；aunque + 虚拟式 = 即使（不确定或不在乎）。',
 [{'ex': [['Aunque llueve, vamos al concierto.', '虽然在下雨（事实），我们还是去。'], ['Aunque llueva, iremos.', '即使下雨也去（不确定会不会下）。'], ['Aunque fuera caro, lo compraría.', '就算贵我也会买（假设）。']]},
  {'h': '其他让步表达'},
  {'p': 'a pesar de (que), por mucho que + 虚拟式, por más que…：Por mucho que practique, no me sale el baile.'},
  {'tip': '中文“虽然…但是…”在西语里不要同时用 aunque 和 pero。'}],
 [{'s': '___ estaba cansada, siguió bailando.', 'o': ['Aunque', 'Si', 'Cuando', 'Para que'], 'a': 0, 'e': '事实让步。'},
  {'s': 'Por mucho que ___, no lo entiendo. (explicar, tú)', 'o': ['explicas', 'expliques', 'explicarás', 'explicaste'], 'a': 1, 'e': 'por mucho que + 虚拟式。'}])

unit('b2-05', '目的与原因从句', 'Finales y causales', '语法',
 'para que / a fin de que + 虚拟式（目的，主语不同）；porque, como, ya que, puesto que + 陈述式（原因）。',
 [{'t': [['类别', '连接词', '例句'], ['目的', 'para que + subj.', 'Lo explico para que lo entiendas.'], ['目的（同主语）', 'para + inf.', 'Estudio para entender.'], ['原因（句首）', 'como', 'Como no había entradas, lo vimos online.'], ['原因（正式）', 'ya que / puesto que', 'Ya que estás aquí, ayúdame.']]},
  {'h': '表示结果：de ahí que + 虚拟式'},
  {'p': 'de ahí que = “因此、所以”，引出前面原因带来的结果，后面用虚拟式：Ensayan diez horas al día; de ahí que sus actuaciones sean tan precisas. 同义的 por eso、por lo tanto 后面用陈述式。'},
  {'tip': 'como 表原因只能放句首；放句中用 porque。no porque… 接虚拟式：No lo digo porque sea tu bias.'}],
 [{'s': 'Te lo mando ___ lo escuches.', 'o': ['porque', 'para que', 'como', 'ya que'], 'a': 1, 'e': '目的 + 虚拟式。'},
  {'s': '___ no tenía dinero, no fui.', 'o': ['Porque', 'Como', 'Para que', 'Aunque'], 'a': 1, 'e': '句首原因用 como。'}])

unit('b2-06', '将来完成与条件完成', 'Futuro y condicional compuestos', '时态',
 'habré + 分词：将来某时之前已完成，或对过去的猜测；habría + 分词：过去没实现的事，或对更早过去的猜测。',
 [{'ex': [['Para junio habré terminado el curso.', '到六月我将已经学完课程。'], ['No contesta; se habrá dormido.', '他没回，大概已经睡了（猜测）。'], ['Yo habría elegido otro final.', '换我会选别的结局。']]},
  {'tip': '猜测的“时间后退”：现在→将来时，过去完成→将来完成，简单过去→条件式。'}],
 [{'s': 'A estas horas ya ___ el MV. (salir)', 'o': ['habrá salido', 'habría salido', 'salía', 'salga'], 'a': 0, 'e': '对已完成之事的猜测。'},
  {'s': 'Con más tiempo, lo ___ mejor. (hacer)', 'o': ['habré hecho', 'habría hecho', 'había hecho', 'haya hecho'], 'a': 1, 'e': '过去没实现的事。'}])

unit('b2-07', '被动语态', 'La voz pasiva', '语法',
 'ser + 过去分词（+ por 施动者），分词与主语性数一致。多用于新闻和正式文体，口语更常用被动 se。',
 [{'ex': [['La canción fue compuesta por el líder.', '这首歌由队长作曲。'], ['Los premios serán entregados en diciembre.', '奖项将于十二月颁发。'], ['La serie ha sido vista en 90 países.', '该剧在 90 个国家播出。']]},
  {'tip': '区分：ser + 分词 = 动作被做；estar + 分词 = 结果状态。La puerta fue cerrada / La puerta está cerrada。'}],
 [{'s': 'El álbum fue ___ en 2026.', 'o': ['publicado', 'publicada', 'publicando', 'publicar'], 'a': 0, 'e': '分词与 el álbum 一致。'},
  {'s': 'Las entradas ___ vendidas en diez minutos.', 'o': ['fue', 'fueron', 'estaban', 'eran siendo'], 'a': 1, 'e': '复数主语 fueron。'}])

unit('b2-08', '转述引语（进阶）', 'Estilo indirecto (II)', '语法',
 '转述命令、请求时用虚拟式：主句现在时接现在虚拟式，过去时接过去虚拟式。问句转述用 si 或疑问词。',
 [{'t': [['直接', '间接'], ['«Ven.»', 'Me dijo que fuera.'], ['«No llores.»', 'Me pidió que no llorara.'], ['«¿Vienes?»', 'Me preguntó si iba.'], ['«¿Dónde vives?»', 'Me preguntó dónde vivía.']]},
  {'tip': 'decir 转述命令用虚拟式，转述信息用陈述式：Me dijo que venía（告诉我他要来） / Me dijo que viniera（叫我来）。'}],
 [{'s': '«Escúchame.» → Me pidió que la ___.', 'o': ['escucho', 'escuchara', 'escuchaba', 'escuche'], 'a': 1, 'e': '过去主句 + 过去虚拟式。'},
  {'s': '«¿Te gusta?» → Me preguntó ___ me gustaba.', 'o': ['que', 'si', 'qué', 'cuál'], 'a': 1, 'e': '一般疑问句用 si。'}])

unit('b2-09', '动词短语', 'Perífrasis verbales', '动词',
 '用“助动词 + 原形/副动词/分词”表达动作的阶段与方式，是 B2 阅读和写作的高频点。',
 [{'t': [['短语', '意思', '例句'], ['acabar de + inf.', '刚刚', 'Acaban de anunciar la gira.'], ['volver a + inf.', '再次', 'Volví a ver el drama.'], ['dejar de + inf.', '停止', 'Dejé de seguir a ese grupo.'], ['ponerse a + inf.', '开始（突然）', 'Se puso a llorar.'], ['llevar + 时段 + gerundio', '已经……了多久', 'Llevo tres años estudiando español.'], ['seguir + gerundio', '继续', 'Sigue bailando.'], ['estar a punto de + inf.', '正要', 'Está a punto de empezar.']]},
  {'tip': 'llevar + 时段 + 副动词 = hace + 时段 + que + 现在时：Hace tres años que estudio español.'}],
 [{'s': '___ dos horas esperando.', 'o': ['Llevo', 'Hace', 'Estoy', 'Sigo'], 'a': 0, 'e': 'llevar + 时段 + 副动词。'},
  {'s': '“他们刚刚宣布了回归。”', 'o': ['Acaban de anunciar su regreso.', 'Vuelven a anunciar su regreso.', 'Dejan de anunciar.', 'Llevan anunciando.'], 'a': 0, 'e': 'acabar de = 刚刚。'}])

unit('b2-10', '话语标记与正式写作', 'Marcadores del discurso', '写作',
 'B2 作文要用连接词组织观点：引入、补充、对比、举例、结论。',
 [{'t': [['功能', '表达'], ['引入', 'En primer lugar, Para empezar'], ['补充', 'Además, Asimismo, Por otro lado'], ['对比', 'Sin embargo, No obstante, En cambio'], ['举例', 'Por ejemplo, Es el caso de'], ['因果', 'Por lo tanto, Por eso, Debido a'], ['结论', 'En conclusión, En definitiva, Para terminar']]},
  {'ex': [['Por un lado, el K-pop une a fans de todo el mundo; por otro, crea mucha presión sobre los artistas.', '一方面……另一方面……']]},
  {'tip': '议论文结构：观点 → 两三个论据（各带例子）→ 反方观点 → 结论。'}],
 [{'s': '表示“然而”的是：', 'o': ['Además', 'Sin embargo', 'Por ejemplo', 'En primer lugar'], 'a': 1, 'e': 'Sin embargo = 然而。'},
  {'s': '表示“因此”的是：', 'o': ['Por lo tanto', 'No obstante', 'Asimismo', 'En cambio'], 'a': 0, 'e': 'Por lo tanto = 因此。'}])

unit('b2-11', '关系从句进阶', 'Relativos (III)', '语法',
 'el cual / la cual / los cuales / las cuales 多用于正式语体和介词后；lo cual 只能指代前面整句；cuyo 与后面的名词一致；非限定从句（有逗号）指人可用 quien。',
 [{'t': [['结构', '用法', '例句'], ['介词 + el cual', '正式，常用于较长介词', 'El escenario sobre el cual actuaron era enorme.'], ['lo cual / lo que', '指代前面整句', 'Llegó tarde, lo cual molestó a todos.'], ['cuyo, -a, -os, -as', '“其……”，与后面的名词一致', 'Un grupo cuyas fans son muy fieles.'], ['quien（非限定）', '有逗号时指人', 'Mi prima, quien vive en Osaka, vino ayer.']]},
  {'h': 'el que 还是 el cual？'},
  {'p': '两者在介词后常可互换：la razón por la que / por la cual。但 lo cual 不能用于开头泛指：Lo que quiero es… 不能说 Lo cual quiero。'},
  {'tip': '没有先行词、泛指“谁……”时只能用 quien 或 el que：Quien mucho abarca, poco aprieta.'}],
 [{'s': 'Llegó tarde, ___ molestó a todos.', 'o': ['el cual', 'lo cual', 'la cual', 'cual'], 'a': 1, 'e': 'lo cual 指代前面整句。'},
  {'s': 'Es una cantante ___ voz es inconfundible.', 'o': ['cuyo', 'cuya', 'que su', 'la cual'], 'a': 1, 'e': 'cuya 与 voz（阴性单数）一致。'},
  {'s': 'Esa es la razón por ___ no vine.', 'o': ['el cual', 'la cual', 'lo cual', 'cual'], 'a': 1, 'e': 'razón 阴性 → la cual。'}])

unit('b2-12', '过去时态综合与时间表达', 'Los pasados y el tiempo', '时态',
 '简单过去时讲完整的事件，未完成过去时讲背景和习惯，过去完成时讲“过去的过去”。表示持续多久：hace + 时间 + que、llevar + 时间 + 副动词、desde (que)。',
 [{'t': [['时态', '用法', '例句'], ['简单过去时', '完整、一次性的事件', 'Debutó en 2019.'], ['未完成过去时', '背景、描写、习惯', 'De niña soñaba con ser actriz.'], ['过去完成时', '另一个过去动作之前', 'Cuando la conocí, ya había rodado diez series.']]},
  {'h': '持续时间'},
  {'ex': [['Hace tres años que estudio español.', '我学西语三年了'], ['Llevo tres años estudiando español.', '同上（llevar + 时间 + 副动词）'], ['Estudio español desde 2023.', '从 2023 年起'], ['Hacía dos años que no la veía.', '过去语境：那时已经两年没见她了'], ['Cuando la conocí, llevaba diez años actuando.', '我认识她时，她已经演了十年戏']]},
  {'tip': '过去语境里要把 hace / llevo 换成 hacía / llevaba。'}],
 [{'s': 'Cuando llegué, la película ya ___.', 'o': ['empezó', 'había empezado', 'empezaba', 'ha empezado'], 'a': 1, 'e': '先于“我到达” → 过去完成时。'},
  {'s': '___ dos horas esperando cuando por fin abrieron.', 'o': ['Llevaba', 'Llevo', 'Hace', 'Desde'], 'a': 0, 'e': '过去语境：llevaba + 时间 + 副动词。'},
  {'s': 'De pequeña, ___ ir al cine con mi abuela.', 'o': ['solía', 'solí', 'había solido', 'suelo'], 'a': 0, 'e': '过去的习惯：soler 的未完成过去时。'}])

unit('b2-13', '观点、可能性与怀疑', 'Opinión, probabilidad y duda', '语法',
 '肯定的看法（creo que, pienso que, me parece que, estoy seguro de que）+ 陈述式；否定的看法和怀疑（no creo que, dudo que, no estoy seguro de que）+ 虚拟式。可能性：a lo mejor + 陈述式，es probable / puede que + 虚拟式，quizá 两者都行。',
 [{'t': [['表达', '语气', '例句'], ['creo / pienso que', '陈述式', 'Creo que vendrán a Europa.'], ['no creo / no pienso que', '虚拟式', 'No creo que vengan a Europa.'], ['dudo que', '虚拟式', 'Dudo que haya entradas.'], ['estoy seguro de que', '陈述式', 'Estoy seguro de que será un éxito.'], ['no estoy seguro de que', '虚拟式', 'No estoy seguro de que sea buena idea.']]},
  {'h': '例外：否定疑问句'},
  {'p': '用否定疑问句寻求对方认同时，常用陈述式：¿No crees que es demasiado caro?（我觉得太贵了，你说是不是？）'},
  {'tip': '对过去的怀疑用虚拟式现在完成时或过去时：No creo que lo haya visto. / No creía que fuera verdad.'}],
 [{'s': 'No creo que ___ fácil conseguir entradas.', 'o': ['es', 'sea', 'será', 'era'], 'a': 1, 'e': '否定看法 + 虚拟式。'},
  {'s': 'Estoy segura de que ___ un concierto increíble.', 'o': ['será', 'sea', 'fuera', 'haya sido'], 'a': 0, 'e': '肯定看法 + 陈述式。'},
  {'s': 'A lo mejor ___ nuevas fechas.', 'o': ['añadan', 'añaden', 'añadieran', 'añadido'], 'a': 1, 'e': 'a lo mejor + 陈述式。'}])

V = [
 {'th': '社会与媒体', 'w': [['la fama', 'n.f.', '名气', 'La fama tiene un precio.'], ['la presión', 'n.f.', '压力', 'Sufren mucha presión.'], ['la privacidad', 'n.f.', '隐私', 'Respetemos su privacidad.'], ['el rumor', 'n.m.', '传闻', 'Es solo un rumor.'], ['desmentir', 'v.', '辟谣', 'La agencia lo desmintió.'], ['el fenómeno', 'n.m.', '现象', 'El K-pop es un fenómeno global.'], ['influir en', 'v.', '影响', 'Influye en los jóvenes.'], ['la tendencia', 'n.f.', '趋势', 'Es tendencia en redes.'], ['el impacto', 'n.m.', '影响，冲击', 'Tuvo un gran impacto.'], ['difundir', 'v.', '传播', 'Se difundió muy rápido.']]},
 {'th': '议论与评价', 'w': [['el argumento', 'n.m.', '论据', 'Es un argumento sólido.'], ['la ventaja', 'n.f.', '优点', 'Tiene muchas ventajas.'], ['el inconveniente', 'n.m.', '缺点', 'El inconveniente es el precio.'], ['plantear', 'v.', '提出', 'Plantea una pregunta.'], ['defender', 'v.', '捍卫，主张', 'Defiendo esta idea.'], ['destacar', 'v.', '突出，强调', 'Cabe destacar su voz.'], ['a favor / en contra', '短语', '赞成 / 反对', 'Estoy a favor.'], ['en definitiva', '短语', '总之', 'En definitiva, merece la pena.'], ['sin embargo', '短语', '然而', 'Sin embargo, no es fácil.'], ['por lo tanto', '短语', '因此', 'Por lo tanto, hay que cambiar.']]},
 {'th': '创作与产业', 'w': [['componer', 'v.', '作曲', 'Compuso la canción él mismo.'], ['producir', 'v.', '制作', 'Produjo el álbum.'], ['la estética', 'n.f.', '美学风格', 'Me encanta su estética.'], ['el concepto', 'n.m.', '概念', 'Cambiaron de concepto.'], ['la propuesta', 'n.f.', '提案；作品方向', 'Es una propuesta arriesgada.'], ['la colaboración', 'n.f.', '合作', 'Una colaboración inesperada.'], ['el derecho de autor', 'n.m.', '版权', 'Respeta los derechos de autor.'], ['patrocinar', 'v.', '赞助', 'Una marca patrocina la gira.'], ['la rentabilidad', 'n.f.', '盈利能力', 'La rentabilidad es alta.'], ['lanzar', 'v.', '发布', 'Lanzaron un sencillo.']]},
 {'th': '情感与人际', 'w': [['conmover', 'v.', '打动', 'Me conmovió su discurso.'], ['agradecer', 'v.', '感谢', 'Agradezco tu apoyo.'], ['apoyar', 'v.', '支持', 'Siempre los apoyaré.'], ['superar', 'v.', '克服', 'Superó la crisis.'], ['la nostalgia', 'n.f.', '怀旧', 'Siento nostalgia.'], ['la confianza', 'n.f.', '信任；自信', 'Le tengo confianza.'], ['arrepentirse de', 'v.', '后悔', 'Me arrepiento de no ir.'], ['reconciliarse', 'v.', '和好', 'Se reconciliaron.'], ['el vínculo', 'n.m.', '纽带', 'Un vínculo muy fuerte.'], ['estar harto de', '短语', '受够了', 'Estoy harta de esperar.']]},
]
