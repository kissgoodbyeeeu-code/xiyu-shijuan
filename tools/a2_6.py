from pb import *

# ---------- A2-13 女团：ILLIT ----------
save('a2-13', 'A2', 13, 'ILLIT 特辑', '女团', '宾语代词与肯定命令式', ['a2-06', 'a2-12', 'a2-05', 'a1-02'], [
 MC([
  mc('—¿Conoces «Magnetic»? —Sí, ___ escucho todos los días.', ['la', 'lo', 'le', 'las'], 'A', 'la canción → la。'),
  mc('¡Escucha esta canción y ___ (decirme) qué piensas!', ['dime', 'dímelo', 'me dices', 'di me'], 'A', 'decir 的 tú 命令式 di + me。'),
  mc('—¿Le has enseñado el vídeo a tu madre? —Sí, ___ he enseñado.', ['se lo', 'le lo', 'lo le', 'se le'], 'A', 'le + lo → se lo。'),
  mc('¡___ (ponerse) los auriculares y baila conmigo!', ['Ponte', 'Pon te', 'Te pones', 'Ponse'], 'A', 'poner → pon + te = ponte。'),
  mc('Las chicas ganaron el concurso y los fans ___ felicitaron.', ['las', 'les', 'los', 'la'], 'A', '直接宾语指 las chicas：las felicitaron。'),
  mc('Si ves a Moka, ___ que soy su fan.', ['dile', 'le di', 'dila', 'di le'], 'A', 'di + le（对她说）= dile。'),
  mc('ILLIT ___ en marzo de 2024.', ['debutó', 'ha debutado ya', 'debutaba', 'debuta'], 'A', '具体时间，简单过去时。'),
  mc('Este es ___ primer álbum que compro.', ['el', 'la', 'un', 'lo'], 'A', 'álbum 阳性：el primer álbum。'),
 ], 2),
 CLOZE([
  'ILLIT es un grupo de cinco chicas de Belift Lab: Yunah, Minju, Moka, Wonhee e Iroha. Las miembros {0} conocieron en el programa de supervivencia «R U Next?» en 2023.',
  'El grupo {1} el 25 de marzo de 2024 con «Magnetic». La canción fue un éxito enorme: millones de personas la {2} en las redes sociales y muchas bailaron su coreografía.',
  'Yo la descubrí gracias a mi amiga Mei. Un día me mandó un vídeo y me escribió: «¡{3} ya! Te va a encantar». Lo vi y tenía razón. Desde entonces escucho la canción en el autobús y la {4} con mis compañeras en el recreo.',
  'La semana pasada le regalé a Mei una foto firmada de Wonhee. {5} la di en su cumpleaños y se puso a gritar. Luego me dijo: «¡{6} un abrazo!». Y yo le contesté: «Vale, pero {7} tranquila, ¡que todo el mundo nos mira!».',
 ], [
  cq(['se', 'las', 'les', 'lo'], 'A', 'conocerse = 相识，相互动词带 se。'),
  cq(['debutó', 'debutaba', 'ha debutado', 'debuta'], 'A', '具体日期，简单过去时。'),
  cq(['bailaron', 'bailaba', 'bailan', 'bailar'], 'A', '指 la canción，过去一次性事件，复数主语。'),
  cq(['Míralo', 'Mírala', 'Lo mira', 'Mírale'], 'A', 'mira + lo（指视频）= míralo，加重音。'),
  cq(['bailo', 'bailé', 'bailaba', 'he bailado'], 'A', '与 escucho 并列，现在的习惯。'),
  cq(['Se', 'Le', 'La', 'Lo'], 'A', 'le + la → se la di。'),
  cq(['Dame', 'Da me', 'Dámelo', 'Me das'], 'A', 'dar 的 tú 命令式 da + me = dame。'),
  cq(['ponte', 'pon', 'está', 'estate'], 'D', 'estarse tranquilo = 安静待着：estate tranquila。'),
 ], 2),
 READ([
  PASS('A', '出道曲 MV 截图', 'ILLIT Magnetic music video', [
   'ILLIT es un grupo de Belift Lab, una agencia de HYBE. Sus miembros se eligieron en el programa «R U Next?», que se emitió en 2023.',
   'El grupo debutó en marzo de 2024 con «Magnetic». La canción tuvo un éxito muy rápido en las listas coreanas y en las redes sociales. Su estilo es dulce, alegre y un poco misterioso.',
   'Dos de las miembros, Moka e Iroha, son japonesas. Iroha es la más joven del grupo. Los fans de ILLIT se llaman GLLIT.'], [
   rq('¿Cómo se eligieron las miembros?', ['En un concurso de belleza.', 'En el programa «R U Next?».', 'En una escuela de baile.', 'Por internet.'], 'B', 'se eligieron en el programa «R U Next?»。', 'se eligieron en el programa «R U Next?»'),
   rq('¿Con qué canción debutaron?', ['«Supernova».', '«Magnetic».', '«Easy».', '«Wannabe».'], 'B', 'debutó en marzo de 2024 con «Magnetic»。', 'con «Magnetic»'),
   rq('¿Cómo es su estilo?', ['Oscuro y triste.', 'Dulce, alegre y un poco misterioso.', 'Muy agresivo.', 'Clásico.'], 'B', 'Su estilo es dulce, alegre y un poco misterioso。', 'Su estilo es dulce, alegre y un poco misterioso'),
   rq('¿Quién es la más joven?', ['Yunah.', 'Minju.', 'Moka.', 'Iroha.'], 'D', 'Iroha es la más joven del grupo。', 'Iroha es la más joven del grupo'),
  ]),
  PASS('B', '手机备忘录', 'phone note list', [
   'Cómo grabar un buen vídeo de baile (consejos de mi prima, que tiene un canal con 20.000 seguidores):',
   '1. Busca un lugar con mucha luz. Si es de día, ponte delante de una ventana. 2. No uses el zoom: acércate al móvil. 3. Aprende la coreografía antes de grabar; no la aprendas mientras grabas. 4. Graba el vídeo varias veces y elige el mejor.',
   '5. Y lo más importante: diviértete. Si te equivocas, no pasa nada. ¡Sonríe y sigue bailando!'], [
   rq('¿Quién da estos consejos?', ['Una profesora.', 'La prima de la autora.', 'Una idol.', 'Un fotógrafo.'], 'B', 'consejos de mi prima。', 'consejos de mi prima'),
   rq('Si grabas de día, ¿dónde debes ponerte?', ['Detrás de una puerta.', 'Delante de una ventana.', 'En el baño.', 'Debajo de una lámpara.'], 'B', 'ponte delante de una ventana。', 'ponte delante de una ventana'),
   rq('¿Qué NO debes hacer?', ['Usar el zoom.', 'Grabar varias veces.', 'Aprender la coreografía antes.', 'Sonreír.'], 'A', 'No uses el zoom。', 'No uses el zoom'),
   rq('¿Qué es lo más importante según el texto?', ['Tener un móvil caro.', 'Divertirse.', 'No equivocarse nunca.', 'Tener muchos seguidores.'], 'B', 'lo más importante: diviértete。', 'lo más importante: diviértete'),
  ]),
 ], 4),
 VOC([
  'Ayer mi hermano me pidió ayuda con su vídeo de baile. Le dije: «Primero, {0} la canción tres veces. Después, {1} los pasos uno a uno».',
  'Él no {2} hacía bien, así que yo le enseñé la coreografía despacio. Cuando por fin le salió, me dijo: «¡Grábame ahora!». Cogí su móvil y lo {3}. Luego subimos el vídeo a internet y {4} mandamos a nuestra madre. Ella nos contestó: «¡{5} bailando así, sois geniales!».',
 ], ['escucha', 'practica', 'lo', 'grabé', 'se lo', 'Seguid'], 2),
 ESSAY('你的西班牙朋友 Pau 想学跳 K-pop 舞。请给他写一封邮件,内容包括:<br>(1) 推荐一首适合初学者的歌并说明理由;<br>(2) 给他至少四条具体建议;<br>(3) 约他周末一起练习。<br>注意:(1) 词数 80 左右,开头和结尾已给出,不计入总词数;<br>(2) 使用 tú 的肯定命令式,并至少用两个宾语代词。', 'Hola, Pau:', '¡Nos vemos!<br>(tu nombre)', 24),
], [
 PT('宾语代词', '1、3、5、14、15、16、27、29', 'lo/la/los/las（直接）、le/les（间接）；le + lo/la → se lo/se la。'),
 PT('肯定命令式 + 代词', '2、4、6、12、15、16、25、26、30', '代词连写在命令式后：dime, ponte, dile, míralo, dame；多音节时加重音。', ['不规则：di, pon, ven, haz, sal, ten, ve, sé']),
 PT('相互动词', '9', 'conocerse, quererse：se conocieron（他们相识了）。'),
 PT('阅读：指南类文章', '23、24', '否定命令（no uses）表示“不要做”，lo más importante 指出重点。'),
], [
 ['el programa de supervivencia', 'n.m.', '选秀节目', 'Se conocieron en un programa de supervivencia.'],
 ['elegir', 'v.', '选择', 'Se eligieron en un programa.'],
 ['misterioso, -a', 'adj.', '神秘的', 'Su estilo es un poco misterioso.'],
 ['las redes sociales', 'n.f.pl.', '社交网络', 'Fue un éxito en las redes sociales.'],
 ['firmado, -a', 'adj.', '签名的', 'Le regalé una foto firmada.'],
 ['el abrazo', 'n.m.', '拥抱', '¡Dame un abrazo!'],
 ['el canal', 'n.m.', '频道', 'Tiene un canal de baile.'],
 ['la luz', 'n.f.', '光线', 'Busca un lugar con mucha luz.'],
 ['equivocarse', 'v.', '出错', 'Si te equivocas, no pasa nada.'],
 ['el recreo', 'n.m.', '课间休息', 'Bailamos en el recreo.'],
 ['tener razón', '短语', '说得对', 'Tenía razón.'],
 ['el paso', 'n.m.', '舞步；步', 'Practica los pasos uno a uno.'],
])

# ---------- A2-14 国剧：炽夏 ----------
save('a2-14', 'A2', 14, '《炽夏》特辑', '国剧', '两种过去时对比与代词式动词', ['a2-04', 'a2-11', 'a2-05', 'a2-07'], [
 MC([
  mc('Cuando Zhou Wan ___ a Lu Xixiao, tenía diecisiete años.', ['conoció', 'conocía', 'ha conocido', 'conoce'], 'A', '结识是一次性事件：conoció。'),
  mc('Su abuela ___ enferma y necesitaba dinero.', ['estaba', 'era', 'estuvo a', 'es'], 'A', '过去的状态背景：estaba enferma。'),
  mc('Los dos ___ de vista durante diez años.', ['se perdieron', 'perdieron', 'se perdían', 'perdía'], 'A', 'perderse de vista = 失去联系；时段整体完成。'),
  mc('Mi hermana ___ del protagonista desde el primer capítulo.', ['se enamoró', 'enamoró', 'se enamora de', 'enamoraba'], 'A', 'enamorarse de，一次性事件。'),
  mc('Cuando terminó el último episodio, ___ (yo) a llorar.', ['me puse', 'puse', 'me ponía', 'pongo'], 'A', 'ponerse a + 原形 = 突然开始。'),
  mc('En el instituto, Lu Xixiao ___ un chico rebelde.', ['era', 'estaba', 'fue siendo', 'es'], 'A', '过去的性格特点，用 era。'),
  mc('¿Por qué no ___ (tú) a ver el estreno anoche?', ['te quedaste', 'quedaste', 'te quedabas', 'te quedas'], 'A', 'quedarse = 留下；anoche 一次性。'),
  mc('Mi hermana es ___ joven que yo.', ['más', 'tan', 'muy', 'mejor'], 'A', 'más + 形容词 + que。'),
 ], 2),
 CLOZE([
  '«炽夏» es una serie china de 2026 protagonizada por Zhou Keyu y Bao Shangen. Está basada en la novela «坠落». La historia {0} cuando los protagonistas eran estudiantes de instituto.',
  'Zhou Wan era una chica fuerte, pero tenía un problema: su abuela {1} enferma y ella necesitaba ayuda. Por eso {2} a Lu Xixiao, un chico rebelde y popular, con un plan secreto.',
  'Poco a poco, los dos {3} enamorando y se ayudaron a salir de sus problemas. Pero la vida los separó. Diez años después, {4} a encontrarse.',
  'La vi con mi mejor amiga. Ella {5} de Lu Xixiao enseguida, pero a mí me gustó más Zhou Wan. Cuando terminó, las dos {6} en silencio cinco minutos. Después mi amiga me dijo: «Es la serie {7} triste que he visto este año».',
 ], [
  cq(['empieza', 'empezaba', 'empezó', 'empezará'], 'A', '介绍剧情用现在时。'),
  cq(['estaba', 'era', 'estuvo', 'está'], 'A', '背景状态 + estar enferma。'),
  cq(['se acercó', 'se acercaba', 'acercó', 'se acerca a'], 'A', 'acercarse a = 接近；一次性行动。'),
  cq(['se fueron', 'fueron', 'iban', 'se iban'], 'D', 'irse + 副动词 = 逐渐：se iban enamorando。'),
  cq(['volvieron', 'volvían', 'vuelven a', 'han vuelto'], 'A', '十年后的一次性事件：volvieron a encontrarse。'),
  cq(['se enamoró', 'enamoró', 'se enamoraba', 'se enamora'], 'A', 'enamorarse de，一次性。'),
  cq(['nos quedamos', 'quedamos', 'se quedaron', 'nos quedábamos'], 'A', 'quedarse en silencio，主语 las dos（包括我）→ nos。'),
  cq(['más', 'mejor', 'tan', 'muy'], 'A', '最高级：la serie más triste que…'),
 ], 2),
 READ([
  PASS('A', '剧集海报', 'Zhou Keyu Bao Shangen drama poster', [
   '«炽夏» es una serie romántica de 2026 que se emitió en Mango TV. Los protagonistas son Zhou Keyu, que también es cantante, y Bao Shangen. El director es el taiwanés Hsu Chao-jen.',
   'Cuenta la historia de Zhou Wan, una chica que se acerca a un chico rebelde, Lu Xixiao, porque necesita ayuda para su abuela. Al principio es un plan, pero luego nace un amor de verdad. Diez años después, la vida los vuelve a juntar.',
   'Las opiniones sobre la serie fueron muy diferentes: a algunos espectadores les encantó y a otros no. Aun así, la serie estuvo varias semanas entre las diez más vistas de Netflix.'], [
   rq('¿En qué plataforma se emitió en China?', ['Youku.', 'Mango TV.', 'iQIYI.', 'Tencent Video.'], 'B', 'se emitió en Mango TV。', 'se emitió en Mango TV'),
   rq('¿Por qué se acerca Zhou Wan a Lu Xixiao al principio?', ['Porque le gusta mucho.', 'Porque necesita ayuda para su abuela.', 'Porque son vecinos.', 'Porque él es su profesor.'], 'B', 'porque necesita ayuda para su abuela。', 'porque necesita ayuda para su abuela'),
   rq('¿Qué pasa diez años después?', ['Se casan.', 'La vida los vuelve a juntar.', 'Ella se va al extranjero.', 'Él gana un premio.'], 'B', 'la vida los vuelve a juntar。', 'la vida los vuelve a juntar'),
   rq('¿Qué dice el texto sobre las opiniones?', ['A todos les encantó.', 'A nadie le gustó.', 'Fueron muy diferentes.', 'No hubo opiniones.'], 'C', 'Las opiniones … fueron muy diferentes。', 'Las opiniones sobre la serie fueron muy diferentes'),
  ]),
  PASS('B', '论坛帖子', 'online forum post', [
   'Pregunta de Lucía_15: ¿Las series tristes son buenas para nosotros? Yo lloro con todas y mi madre dice que no debería verlas.',
   'Respuesta de Pablo_R: Yo creo que sí son buenas. Cuando era pequeño no me gustaban, pero ahora pienso que nos enseñan a entender a los demás. Eso sí, no veas cinco episodios seguidos a las dos de la mañana.',
   'Respuesta de Marta.Zhou: Estoy de acuerdo con Pablo. El año pasado vi una serie muy triste cuando estaba mal por un examen y me sentí menos sola. A veces llorar ayuda.'], [
   rq('¿Qué le dice la madre a Lucía?', ['Que vea más series.', 'Que no debería ver series tristes.', 'Que estudie coreano.', 'Que llore más.'], 'B', 'mi madre dice que no debería verlas。', 'mi madre dice que no debería verlas'),
   rq('¿Qué pensaba Pablo cuando era pequeño?', ['Que las series tristes le gustaban.', 'Que no le gustaban las series tristes.', 'Que eran para adultos.', 'Que eran cortas.'], 'B', 'Cuando era pequeño no me gustaban。', 'Cuando era pequeño no me gustaban'),
   rq('¿Qué consejo da Pablo?', ['No ver series de noche muchas horas seguidas.', 'No ver series nunca.', 'Ver series solo con la familia.', 'Llorar en silencio.'], 'A', 'no veas cinco episodios seguidos a las dos de la mañana。', 'no veas cinco episodios seguidos'),
   rq('¿Cómo se sintió Marta al ver la serie triste?', ['Más sola.', 'Menos sola.', 'Enfadada.', 'Aburrida.'], 'B', 'me sentí menos sola。', 'me sentí menos sola'),
  ]),
 ], 4),
 VOC([
  'El verano pasado me {0} de un chico que conocí en la playa. Se llamaba Leo y {1} de Valencia.',
  'Todos los días nos veíamos en el mismo sitio y {2} durante horas. Cuando terminó el verano, él se {3} a su ciudad y yo me {4} muy triste. Ahora seguimos hablando por mensajes. Dice que el año que viene va a {5} a mi pueblo.',
 ], ['enamoré', 'era', 'hablábamos', 'fue', 'quedé', 'volver'], 2),
 ESSAY('请写一篇短文,介绍一部让你印象深刻的剧或电影的故事,内容包括:<br>(1) 主角是谁,故事开始时他们的生活怎样;<br>(2) 后来发生了什么重要的事;<br>(3) 你的评价。<br>注意:(1) 词数 80 左右,开头和结尾已给出,不计入总词数;<br>(2) 用两种过去时讲故事,并至少用两个代词式动词(enamorarse, quedarse, irse…)。', 'Una historia que me gustó', '(tu nombre)', 24),
], [
 PT('简单过去时 vs 未完成过去时', '1、2、6、9、10、11、13、25、26、27', 'era / estaba / tenía 写背景；conoció / se acercó / volvieron 推进剧情。'),
 PT('代词式动词', '3、4、5、7、11、14、15、25、28、29', 'enamorarse de, quedarse, irse, acercarse a, ponerse a, perderse：se 随主语。', ['irse + 副动词 = 逐渐']),
 PT('最高级', '8、16', 'la serie más triste que he visto este año。'),
 PT('阅读：论坛', '21–24', '分清每个回答者的观点；estoy de acuerdo con… 表示同意。'),
], [
 ['rebelde', 'adj.', '叛逆的', 'Era un chico rebelde.'],
 ['secreto, -a', 'adj.', '秘密的', 'Tenía un plan secreto.'],
 ['separar', 'v.', '分开', 'La vida los separó.'],
 ['juntar', 'v.', '使重聚', 'La vida los vuelve a juntar.'],
 ['nacer', 'v.', '诞生', 'Nace un amor de verdad.'],
 ['la opinión', 'n.f.', '意见，看法', 'Las opiniones fueron diferentes.'],
 ['aun así', '短语', '尽管如此', 'Aun así, fue un éxito.'],
 ['entender a los demás', '短语', '理解他人', 'Nos enseñan a entender a los demás.'],
 ['estar mal', '短语', '状态不好', 'Estaba mal por un examen.'],
 ['seguido, -a', 'adj.', '连续的', 'Vi cinco episodios seguidos.'],
 ['enseguida', 'adv.', '立刻', 'Se enamoró enseguida.'],
 ['en silencio', '短语', '默默地', 'Nos quedamos en silencio.'],
])
