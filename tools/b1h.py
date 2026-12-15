from pb import *

def B1(id, no, title, theme, focus, units, mcs, cloze, reads, seven, wb, qa, essay, pts, vocab, level='B1'):
    assert len(mcs) == 15 and len(cloze[1]) == 10 and len(reads) == 3 and all(len(r['items']) == 4 for r in reads)
    assert len(seven[1]) == 7 and len(seven[2]) == 5 and len(wb[1]) == 8 and len(qa[1]) == 4
    save(id, level, no, title, theme, focus, units, [
        MC(mcs, 1), CLOZE(cloze[0], cloze[1], 1), READ(reads, 2),
        SEVEN(seven[0], seven[1], seven[2], 2), WB(wb[0], wb[1], 1), QA(qa[0], qa[1], 2), essay
    ], pts, vocab, minutes=90)

def E(prompt, opening, closing, words=90):
    return ESSAY(prompt + f'<br>注意:(1) 词数 {words} 左右,开头和结尾已给出,不计入总词数;<br>(2) 内容完整,语句通顺,时态正确。', opening, closing, 25, words)
