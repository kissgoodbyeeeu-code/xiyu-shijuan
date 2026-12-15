from pb import *
def A1(id, no, title, theme, focus, units, mcs, cloze, reads, voc, essay, pts, vocab):
    save(id, 'A1', no, title, theme, focus, units, [MC(mcs, 2), CLOZE(cloze[0], cloze[1], 2), READ(reads, 4), VOC(voc[0], voc[1], 2), essay], pts, vocab, minutes=50)
def E(prompt, opening, closing): return ESSAY(prompt + '<br>注意:(1) 词数 50 左右,开头和结尾已给出,不计入总词数;<br>(2) 使用一般现在时。', opening, closing, 20, 50)
