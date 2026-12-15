from b1h import *

def B2(*a, **k): return B1(*a, level='B2', **k)
def E2(prompt, opening, closing): return E(prompt, opening, closing, words=120)

# ================= B2-01 女团：BLACKPINK =================
B2('b2-01', 1, 'BLACKPINK：个人与团体之间', '女团', '虚拟式过去时与过去完成时', ['b2-01', 'b2-02', 'b2-10'], [
  mc('Los fans temían que el grupo se ___ tras el fin de su primer contrato.', ['separara', 'separa', 'separará', 'haya separado'], 'A', '主句过去时（temían）→ que + 虚拟式过去时。'),
  mc('Si no ___ sus carreras en solitario, quizá no habrían crecido tanto como artistas.', ['hubieran desarrollado', 'desarrollaran', 'han desarrollado', 'desarrollarían'], 'A', '与过去事实相反：si + 虚拟式过去完成时。'),
  mc('Me alegró mucho que las cuatro ___ juntas al escenario en 2025.', ['volvieran', 'vuelvan', 'volverán', 'volvían'], 'A', '情感动词过去时 + 虚拟式过去时。'),
  mc('Era imprescindible que la agencia ___ un acuerdo con cada miembro.', ['alcanzara', 'alcanza', 'alcanzó', 'alcanzará'], 'A', '无人称评价（过去）+ 虚拟式过去时。'),
  mc('Hablaba de la gira como si ___ el último capítulo de una etapa.', ['fuera', 'es', 'sea', 'será'], 'A', 'como si + 虚拟式过去时。'),
  mc('Ojalá ___ a verlas en Madrid; me quedé sin entradas.', ['hubiera ido', 'fuera', 'iría', 'iba'], 'A', '对过去无法实现的遗憾：ojalá + 虚拟式过去完成时。'),
  mc('No creía que Rosé ___ un éxito tan global con una sola canción.', ['tuviera', 'tiene', 'tendrá', 'tenía'], 'A', 'no creer（过去）+ 虚拟式过去时。'),
  mc('Les pidieron que no ___ fotos durante el concierto.', ['hicieran', 'hacen', 'harán', 'hicieron'], 'A', 'pedir（过去）+ que + 虚拟式过去时。'),
  mc('Aunque la gira ___ meses, las entradas se agotaron en minutos.', ['duraba', 'durara', 'dure', 'durará'], 'A', '这里陈述已知事实，用陈述式（过去）。'),
  mc('Lamento que no ___ (nosotros) a tiempo para el primer concierto.', ['llegáramos', 'llegamos', 'llegaremos', 'lleguemos'], 'A', '对过去事件表示遗憾：虚拟式过去时。'),
  mc('Si las entradas ___ más baratas, habría ido a dos conciertos.', ['hubieran sido', 'eran', 'serían', 'fueron'], 'A', '与过去事实相反：si + 虚拟式过去完成时。'),
  mc('Buscaban a alguien que ___ coreano, inglés y tailandés.', ['hablara', 'habla', 'hablará', 'hablaba'], 'A', '先行词不确定（过去）：虚拟式过去时。'),
  mc('Me sorprendió que Jennie ___ su propia empresa tan joven.', ['hubiera fundado', 'ha fundado', 'fundará', 'funda'], 'A', '在“惊讶”之前已发生：虚拟式过去完成时。'),
  mc('Era lógico que muchos fans ___ preocupados.', ['estuvieran', 'están', 'estarán', 'estaban'], 'A', '无人称评价 + 虚拟式过去时。'),
  mc('Nadie esperaba que la canción ___ tantas semanas en las listas.', ['permaneciera', 'permanece', 'permanecerá', 'permaneció'], 'A', 'esperar que（过去）+ 虚拟式过去时。'),
 ], ([
  'Durante 2024 y 2025, las cuatro integrantes de BLACKPINK se centraron en sus carreras individuales. Muchos fans temían que esta etapa {0} el final del grupo, sobre todo después de que cada una {1} con una agencia diferente para sus proyectos en solitario.',
  'Los resultados, sin embargo, superaron todas las expectativas. Rosé lanzó «APT.», una colaboración con Bruno Mars que se convirtió en un fenómeno mundial; Jennie publicó «Ruby», su primer álbum completo; Lisa presentó «Alter Ego», y Jisoo, su mini álbum «AMORTAGE».',
  'Cuando en julio de 2025 el grupo inició la gira «DEADLINE» en Goyang, fue como si nunca se {2}. Una crítica escribió que, si las cuatro no {3} crecido por separado, quizá el reencuentro no {4} tanta fuerza.',
  'Mi prima, que asistió al concierto de París, me contó que, cuando sonaron las primeras notas, todo el público lloraba como si {5} a unas viejas amigas. «Ojalá {6} estado allí contigo», le dije. Ella me respondió que ya lo sabía, y que por eso me había grabado un vídeo para que {7} la emoción.',
  'En febrero de 2026, el grupo publicó por fin el mini álbum «DEADLINE». Para mí, la lección es clara: estar juntos no significa {8} lo mismo, sino respetar que cada uno {9} su propio camino.',
 ], [
  cq(['supusiera', 'supone', 'supondrá', 'ha supuesto'], 'A', 'temían que + 虚拟式过去时。'),
  cq(['firmara', 'firma', 'firmará', 'firmaba'], 'A', 'después de que + 虚拟式（过去语境用虚拟式过去时）。'),
  cq(['hubieran separado', 'separaron', 'separan', 'separarían'], 'A', 'como si + 虚拟式过去完成时（好像从未分开过）。'),
  cq(['hubieran', 'habían', 'habrían', 'han'], 'A', '与过去事实相反的条件：si + 虚拟式过去完成时。'),
  cq(['habría tenido', 'hubiera tenido', 'tuvo', 'tenía'], 'A', '主句：条件完成时。'),
  cq(['reencontrara', 'reencuentra', 'reencontrará', 'reencontró'], 'A', 'como si + 虚拟式过去时。'),
  cq(['hubiera', 'habría', 'había', 'haya'], 'A', '对过去的遗憾：ojalá + hubiera + 过去分词。'),
  cq(['sintiera', 'siento', 'sentiré', 'sentía'], 'A', 'para que（过去语境）+ 虚拟式过去时。'),
  cq(['hacer', 'haga', 'hacemos', 'hiciera'], 'A', 'significar + 原形（无具体主语）。'),
  cq(['siga', 'sigue', 'seguirá', 'siguió'], 'A', 'respetar que + 虚拟式现在时（普遍道理）。'),
 ]), [
  PASS('A', '体育场灯海', 'stadium concert lights night', [
   'La gira «DEADLINE» comenzó el 5 de julio de 2025 en el Goyang Stadium, cerca de Seúl, y fue la primera del grupo formada exclusivamente por conciertos en estadios. En Los Ángeles, BLACKPINK llenó dos noches seguidas el SoFi Stadium, algo que ninguna artista femenina asiática había logrado hasta entonces.',
   'Tras una etapa europea y un largo recorrido por Asia, la gira concluyó en enero de 2026 con conciertos en el Tokyo Dome y en el Kai Tak Stadium de Hong Kong. Un mes más tarde, el 27 de febrero, vio la luz el mini álbum «DEADLINE», el primer trabajo del grupo en más de tres años.',
   'Para muchos analistas, el éxito de la gira demostró que las carreras individuales no habían debilitado al grupo, sino que lo habían fortalecido.'], [
   rq('¿Qué tenía de particular la gira «DEADLINE»?', ['Era gratuita.', 'Estaba formada solo por conciertos en estadios.', 'Era la primera gira del grupo.', 'Se celebró solo en Corea.'], 'B', '第一段。', 'la primera del grupo formada exclusivamente por conciertos en estadios'),
   rq('¿Qué logro se menciona en Los Ángeles?', ['Cantaron con Bruno Mars.', 'Llenaron dos noches seguidas el SoFi Stadium.', 'Grabaron un documental.', 'Ganaron un Grammy.'], 'B', '第一段。', 'llenó dos noches seguidas el SoFi Stadium'),
   rq('¿Qué significa «vio la luz» en el segundo párrafo?', ['Se canceló.', 'Se publicó.', 'Se iluminó.', 'Se retrasó.'], 'B', 'ver la luz = 问世、发布。', 'vio la luz el mini álbum'),
   rq('Según los analistas, ¿qué efecto tuvieron las carreras individuales?', ['Debilitaron al grupo.', 'Fortalecieron al grupo.', 'No tuvieron efecto.', 'Provocaron la separación.'], 'B', '第三段。', 'no habían debilitado al grupo, sino que lo habían fortalecido'),
  ]),
  PASS('B', '录音室合作', 'recording studio collaboration duet', [
   'Las colaboraciones entre artistas de distintos países no son nuevas, pero en los últimos años se han convertido en una estrategia clave para la música global. Cuando un cantante coreano trabaja con una estrella estadounidense, ambos acceden a públicos que de otro modo difícilmente habrían alcanzado.',
   'El caso de «APT.», de Rosé y Bruno Mars, es paradigmático: una canción inspirada en un juego de beber coreano acabó sonando en radios y discotecas de todo el mundo. Muchos oyentes que nunca habían escuchado K-pop descubrieron así a la cantante.',
   'No obstante, algunos críticos advierten de que, si todas las colaboraciones siguieran la misma fórmula, el público acabaría cansándose. La clave, afirman, es que la unión resulte natural y no un simple cálculo comercial.'], [
   rq('¿Por qué son estratégicas las colaboraciones internacionales?', ['Porque son más baratas.', 'Porque permiten llegar a nuevos públicos.', 'Porque son obligatorias.', 'Porque duran más.'], 'B', '第一段。', 'ambos acceden a públicos que de otro modo difícilmente habrían alcanzado'),
   rq('¿En qué se inspiró «APT.»?', ['En una película.', 'En un juego coreano.', 'En una novela.', 'En un viaje.'], 'B', '第二段。', 'una canción inspirada en un juego de beber coreano'),
   rq('La palabra «paradigmático» significa aquí…', ['raro', 'ejemplar, representativo', 'antiguo', 'aburrido'], 'B', 'paradigmático = 典型的、具有代表性的。', 'es paradigmático'),
   rq('¿Qué advierten algunos críticos?', ['Que las colaboraciones son ilegales.', 'Que el público podría cansarse si todas siguen la misma fórmula.', 'Que solo funcionan en Corea.', 'Que Bruno Mars no canta bien.'], 'B', '第三段。', 'si todas las colaboraciones siguieran la misma fórmula, el público acabaría cansándose'),
  ]),
  PASS('C', '分岔路口', 'crossroads path choice', [
   'Los psicólogos que estudian los grupos —ya sean equipos deportivos, bandas de música o empresas— coinciden en que la estabilidad no depende de que sus miembros lo hagan todo juntos. Al contrario: los grupos más duraderos son aquellos que dejan espacio para el desarrollo individual.',
   '«Cuando una persona siente que el grupo le impide crecer, tarde o temprano se marcha», explica una investigadora. «En cambio, si el grupo le permite explorar otros caminos y volver, la relación se refuerza».',
   'Esta idea, según ella, también puede aplicarse a las amistades: no hace falta que dos amigos compartan todas sus aficiones para que su vínculo sea sólido.'], [
   rq('Según los psicólogos, ¿de qué NO depende la estabilidad de un grupo?', ['De hacerlo todo juntos.', 'Del respeto.', 'Del espacio individual.', 'De la comunicación.'], 'A', '第一段。', 'la estabilidad no depende de que sus miembros lo hagan todo juntos'),
   rq('¿Qué ocurre cuando alguien siente que el grupo le impide crecer?', ['Se queda para siempre.', 'Acaba marchándose.', 'Se convierte en líder.', 'Cambia de nombre.'], 'B', '第二段引语。', 'tarde o temprano se marcha'),
   rq('¿Qué refuerza la relación, según la investigadora?', ['Prohibir otros proyectos.', 'Permitir explorar otros caminos y volver.', 'Trabajar más horas.', 'Ganar más dinero.'], 'B', '第二段。', 'si el grupo le permite explorar otros caminos y volver, la relación se refuerza'),
   rq('¿A qué otro ámbito aplica la idea?', ['A la economía.', 'A las amistades.', 'A la política.', 'Al deporte profesional.'], 'B', '第三段。', 'también puede aplicarse a las amistades'),
  ]),
 ], ([
  'Muchos jóvenes sueñan con formar parte de un grupo de música. Sin embargo, pocos imaginan lo que supone convivir y trabajar juntos durante años. {0}',
  'En primer lugar, está la cuestión del protagonismo. {1} Por eso las agencias suelen repartir con cuidado las partes de cada canción.',
  'En segundo lugar, los intereses de cada miembro cambian con el tiempo. {2}',
  'Además, la presión pública es enorme. {3}',
  'Con todo, los grupos que logran superar estas dificultades suelen desarrollar un vínculo muy especial. {4}',
 ], ['La experiencia de muchos artistas demuestra que no es tan sencillo como parece.', 'Si un miembro recibe mucha más atención que los demás, pueden surgir tensiones.', 'Lo que a los dieciocho años era un sueño compartido puede convertirse, a los veinticinco, en una limitación.', 'Cualquier gesto o comentario se analiza en las redes y puede convertirse en polémica.', 'Como explicó una cantante en una entrevista, «al final, somos familia, aunque no siempre estemos de acuerdo».', 'Las agencias nunca permiten que los miembros hablen con la prensa.', 'Los grupos de cuatro miembros son siempre los más populares.'],
 [('A', '总起：并不像看起来那么简单。'), ('B', '解释“主角问题”，并引出 Por eso。'), ('C', '与“兴趣随时间变化”呼应。'), ('D', '解释舆论压力。'), ('E', '与“特殊的纽带”呼应。')]),
 (['fuera', 'hubiera', 'tuviera', 'pudiera', 'supiera', 'dijera', 'hiciera', 'estuviera', 'viniera', 'quisiera'], [
  ('Si ___ (yo) más tiempo libre, aprendería a tocar la guitarra.', ['tuviera']),
  ('Me habló como si ___ (él) toda la verdad, pero no sabía nada.', ['supiera']),
  ('Ojalá ___ (tú) venido a la fiesta; te echamos de menos.', ['hubieras']),
  ('Le pedí que me ___ la verdad.', ['dijera']),
  ('No había nadie que ___ ayudarnos.', ['pudiera']),
  ('Era necesario que el profesor ___ presente durante el examen.', ['estuviera']),
  ('Me sorprendió que mi hermano ___ la cena sin que nadie se lo pidiera.', ['hiciera']),
  ('Si mi abuela ___ más joven, viajaría por todo el mundo.', ['fuera']),
 ]),
 ([
  'Cuando Laura tenía quince años, formó un grupo de baile con tres amigas. Ensayaban cada tarde y soñaban con presentarse a un concurso nacional. Sin embargo, dos años después, cada una empezó a tener intereses distintos: una quería estudiar Medicina, otra empezó a trabajar y Laura descubrió el teatro.',
  'Al principio se sintió culpable, como si estuviera traicionando a sus amigas. Pero un día lo hablaron abiertamente y comprendieron que separarse no significaba dejar de quererse.',
  'Hoy, cinco años más tarde, se reúnen cada verano para bailar juntas una vez más. «Si no nos hubiéramos dado ese espacio, quizá habríamos terminado enfadadas», reconoce Laura.',
  '<span style="float:right">（虚构人物）</span>'], [
  ('¿Qué formó Laura a los quince años?', 'Un grupo de baile con tres amigas.'),
  ('¿Qué descubrió Laura dos años después?', 'El teatro.'),
  ('¿Cómo se sintió al principio?', 'Culpable, como si estuviera traicionando a sus amigas.'),
  ('Según Laura, ¿qué habría pasado si no se hubieran dado espacio?', 'Quizá habrían terminado enfadadas.'),
 ]),
 E2('有人认为:“偶像组合成员发展个人事业,会削弱组合。”请写一篇议论文,内容包括:<br>(1) 你的观点;<br>(2) 至少两个论据(可结合具体组合或你身边的例子);<br>(3) 结论。<br>请至少使用三次虚拟式过去时或过去完成时(如 si hubieran…, como si…, era necesario que…)。', '¿Carreras individuales o grupo?', '(tu nombre)'),
 [PT('虚拟式过去时', '1、3、4、5、7、8、10、12、14、15、16–18、22、24、43–50', '主句为过去时或条件式时，从句用虚拟式过去时：temían que se separara, pidieron que no hicieran fotos。'),
  PT('虚拟式过去完成时', '2、6、11、13、18、19、21', 'hubiera + 过去分词：与过去事实相反的假设（si hubieran desarrollado…）、过去的遗憾（ojalá hubiera ido）、比主句更早发生的事。'),
  PT('como si', '5、18、21、44', 'como si + 虚拟式过去时（同时）/ 过去完成时（更早）：como si nunca se hubieran separado。'),
  PT('无具体主语用原形', '24', 'estar juntos no significa hacer lo mismo。')],
 [['la integrante', 'n.f.', '成员'], ['centrarse en', 'v.', '专注于'], ['superar las expectativas', '短语', '超出预期'], ['la colaboración', 'n.f.', '合作'],
  ['el reencuentro', 'n.m.', '重聚'], ['por separado', '短语', '分别地'], ['ver la luz', '短语', '问世，发布'], ['debilitar', 'v.', '削弱'],
  ['fortalecer', 'v.', '加强'], ['paradigmático, -a', 'adj.', '典型的'], ['no obstante', '短语', '然而'], ['duradero, -a', 'adj.', '持久的'],
  ['reforzarse', 'v.', '得到加强'], ['el vínculo', 'n.m.', '纽带'], ['el protagonismo', 'n.m.', '主角地位，风头'], ['culpable', 'adj.', '内疚的；有罪的']])
