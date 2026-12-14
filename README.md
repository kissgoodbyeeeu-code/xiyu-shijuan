# 西语试卷

自用的西班牙语练习卷 App：A1–B2 四个等级，每级 18 张仿真试卷，K-pop / 韩剧 / 内娱主题。

## 打包 IPA（不需要 Mac）

1. 在 GitHub 新建一个**私有**仓库，把这个文件夹里的所有文件上传（包括隐藏的 `.github` 文件夹）。
2. 上传后 GitHub Actions 会自动开始编译（仓库页面 → Actions → Build IPA），大约 10–15 分钟。
3. 编译完成后，在这次运行的页面底部 Artifacts 里下载 `XiyuShijuan-ipa`，解压得到 `XiyuShijuan.ipa`。
4. 用你自己的证书签名安装。
5. 打开 App →「设置」→ 填 DeepSeek API key → 点「测试连接」。

以后每次往 `main` 分支推送新内容（比如新卷子），都会自动出一个新的 IPA。也可以在 Actions 页面手动点 Run workflow。

## 在电脑浏览器里预览

```
npm run serve
```
然后打开 http://localhost:8080 。（浏览器里调用 DeepSeek 可能被跨域拦截；装到手机上的 App 走原生请求，不受影响。）

## 添加新卷子

1. 把卷子 JSON 放进 `www/papers/`，文件名如 `a2-02.json`。
2. 在 `www/papers/index.json` 对应等级里加一行：`{"id":"a2-02","no":2,"title":"…","theme":"…","focus":"…"}`。
3. 推送到 GitHub，等新 IPA。

## 知识点课程

`www/learn/a1.json` … `b2.json`：每级的语法知识点（讲解、表格、例句、易错、小测）和主题词汇。
卷子 JSON 里的 `"units": ["a2-01", …]` 写明本卷考哪些知识点，`index.json` 里的条目也要带上同样的 `units`，App 会在书架、首页和「考点·词汇」里提示先学。

## 卷子 JSON 格式

```jsonc
{
  "id": "a2-01", "level": "A2", "no": 1, "title": "BLACKPINK 特辑", "theme": "女团",
  "focus": "本卷语法重点", "minutes": 60,
  "sections": [
    { "type": "mc", "title": "单项选择", "instr": "…", "pts": 2,
      "items": [{ "s": "题干，___ 是空格", "o": ["A","B","C","D"], "a": 1, "e": "简短解析" }] },
    { "type": "cloze", "title": "完形填空", "instr": "…", "pts": 2,
      "text": ["段落，{0} {1} 是空格编号"], "items": [{ "o": [...], "a": 0, "e": "…" }] },
    { "type": "reading", "title": "阅读理解", "instr": "…", "pts": 4,
      "passages": [{ "label": "A", "pic": "配图说明", "imgQuery": "配图搜索词",
        "body": ["段落"], "items": [{ "s": "问题", "o": [...], "a": 1, "e": "…", "ev": "原文依据句" }] }] },
    { "type": "seven", "title": "阅读理解（七选五）", "instr": "…", "pts": 2,
      "text": ["段落 {0} …"], "options": ["A 句","B 句","…共 7 句"], "items": [{ "a": 2, "e": "…" }] },
    { "type": "vocab", "title": "词汇运用", "instr": "…", "pts": 2,
      "text": ["段落 {0} …"], "words": ["días", "…"] },
    { "type": "wordbank", "title": "选词填空", "instr": "…", "pts": 1,
      "bank": ["词1","词2"], "items": [{ "s": "句子 ___ 。", "a": ["可接受答案1","答案2"] }] },
    { "type": "qa", "title": "阅读表达", "instr": "…", "pts": 2,
      "body": ["短文段落"], "items": [{ "s": "问题", "a": "参考答案" }] },
    { "type": "essay", "title": "书面表达", "pts": 24, "words": 80,
      "prompt": "题目（可含 <br>）", "opening": "开头", "closing": "结尾" }
  ],
  "points": [{ "t": "考点名", "q": "题号", "r": "规则说明", "l": ["要点"] }],
  "vocab": [["单词", "词性", "中文", "卷中例句"]],
  "explain": { "0-0": { "kp": ["知识点"], "t": "讲解", "eg": ["例句", "翻译"], "tip": "易错" } }
}
```

`explain` 可以不写，交卷后 App 会用 DeepSeek 生成讲解并缓存。题目 id 规则：`大题序号-小题序号`，阅读是 `大题-篇-小题`，都从 0 开始。

## 数据

做题记录、错题本、生词本、配图、背景、API key 都只存在手机本地。「设置」里可以复制备份。
