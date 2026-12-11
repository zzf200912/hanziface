# -*- coding: utf-8 -*-
"""Generate 10 Monkey Crew shorts comic-style static pages + hub. Zero AI credit cost."""
import json, os

ROLES = {
    "nao":  ("monkey-nao.webp",       "Xiao-Nao",  "the learner"),
    "sg":   ("monkey-shengguai.webp", "Sheng-Guai","tones"),
    "zj":   ("monkey-zijing.webp",    "Zi-Jing",   "characters"),
    "bs":   ("monkey-bisheng.webp",   "Bi-Sheng",  "strokes"),
    "bj":   ("monkey-bajie.webp",     "Ba-Jie",    "daily talk"),
}

# slug, title, short title, teaching point, roles, hook, lines[(zh,py,en)], joke, tags, related(href,label)
SHORTS = [
 dict(slug="four-tones-ma", title="Chinese has 4 meanings for ONE word?!",
      point="四声辨义 · The four tones", roles=["nao","sg"],
      hook="Xiao-Nao confidently declares \"我中文很好！\" — then meets Sheng-Guai's four tone badges.",
      lines=[("妈妈，你好！","māma, nǐ hǎo!","Mom, hello!"),
             ("妈 = mother","mā","mā (1st tone) = mom"),
             ("麻 = numb","má","má (2nd) = numb / spicy"),
             ("马 = horse","mǎ","mǎ (3rd) = horse"),
             ("骂 = to scold","mà","mà (4th) = to scold"),
             ("我骑马，妈妈骂我。","Wǒ qí mǎ, māma mà wǒ.","I rode a horse, and mom scolded me.")],
      joke="Same sound, four meanings — Xiao-Nao goes from proud to scolded in six seconds.",
      tags=["learnchinese","mandarin","chinesetones","hsk","chinesevocabulary"],
      links=[("learn-chinese-poem-quiet-night-thoughts.html","Tone practice in a Tang poem"),
             ("chinese-pronunciation-checker.html","Check your own pronunciation")]),
 dict(slug="nihao-vs-ninhao", title="Saying 你好 wrong could get you in trouble",
      point="礼貌层级 · nǐ vs nín", roles=["nao","zj"],
      hook="Xiao-Nao casually says 你好 to his \"boss\" (Zi-Jing), who slams a red 错 stamp on it.",
      lines=[("你好！","nǐ hǎo!","Hello! (friends, peers)"),
             ("对朋友：你好 ✓","duì péngyou: nǐ hǎo","To a friend: nǐ hǎo ✓"),
             ("对长辈、老板：您好 ✓","duì zhǎngbèi, lǎobǎn: nín hǎo","To elders / boss: nín hǎo ✓"),
             ("老师，您好！","lǎoshī, nín hǎo!","Teacher, hello (polite)!"),
             ("nǐ 和 nín，差一个字，差一个礼貌","—","One character, a whole level of respect.")],
      joke="One sound changes Xiao-Nao from \"too casual\" to \"well mannered\".",
      tags=["learnchinese","chinesemanner","nihao","mandarin","hsk1"],
      links=[("scenario-l1.html","Free L1 survival dialogues"),
             ("learn-chinese-solar-terms.html","More respectful Chinese")]),
 dict(slug="yisiqi-phone-numbers", title="Why 一四七 sounds like \"yao si qi\"?!",
      point="数字变调 · yī → yāo in numbers", roles=["nao","sg"],
      hook="Xiao-Nao reads his phone number \"yī sì qī\" — Sheng-Guai covers his face.",
      lines=[("一、四、七","yī, sì, qī","one, four, seven (isolated)"),
             ("一四七，读 yāo sì qī","yāo sì qī","In phone numbers, 一 is read yāo"),
             ("我的号码：yāo yāo sì qī…","—","My number: yāo yāo sì qī…"),
             ("一 alone = yī；在号码里 = yāo","—","yī alone, yāo in numbers"),
             ("打给我！yāo yāo sì qī！","—","Call me!")],
      joke="Three years of yī, and phone numbers still sound like a different language.",
      tags=["learnchinese","chinesenumbers","mandarin","tones","hsk"],
      links=[("chinese-skills.html","Tones & pinyin lab"),
             ("chinese-pronunciation-checker.html","Practise the tones")]),
 dict(slug="chilemei-greeting", title="When a Chinese person asks 吃了没, they DON'T care about your food",
      point="中式寒暄 · 吃了没 as a greeting", roles=["nao","bj"],
      hook="Ba-Jie leans in: \"吃了没？\" Xiao-Nao answers earnestly: \"I ate pizza.\" Ba-Jie freezes.",
      lines=[("吃了没？","chī le méi?","Literally: \"Have you eaten?\""),
             ("我吃了披萨。","Wǒ chī le pīsà.","\"I ate pizza.\""),
             ("这是打招呼！不是真问你！","Zhè shì dǎ zhāohu!","It's a GREETING, not a real question!"),
             ("吃了！你呢？","chī le! nǐ ne?","\"Yes! And you?\""),
             ("你好 ≈ 吃了没？","—","吃了没 ≈ \"How's it going?\"")],
      joke="A literal translation disaster — the honest pizza answer.",
      tags=["learnchinese","chineseculture","xiaohua","mandarin","chinesegreetings"],
      links=[("learn-chinese-city-walk.html","Everyday street Chinese"),
             ("learn-chinese-tea-by-the-stove.html","More Chinese small talk")]),
 dict(slug="xiu-character-picture", title="This Chinese character is a PICTURE — 人+木=休",
      point="会意字结构 · 休 = person + tree", roles=["nao","zj"],
      hook="Zi-Jing splits 休 into two halves — a person resting beside a tree.",
      lines=[("休","xiū","rest"),
             ("人 + 木 = 休","rén + mù = xiū","person + tree = rest"),
             ("人靠着树，休息。","Rén kào zhe shù, xiūxi.","A person leans on a tree to rest."),
             ("原来汉字是画！","Yuánlái Hànzì shì huà!","Chinese characters are pictures!"),
             ("记住\"休\"，就不会忘","—","Once you see it, you can't forget it.")],
      joke="Xiao-Nao treats \"characters are pictures\" as a groundbreaking discovery; Zi-Jing sighs.",
      tags=["learnchinese","chinesecharacters","hanzi","etymology","hsk"],
      links=[("chinese-skills.html","Radicals & stroke order lab"),
             ("learn-chinese-idiom-draw-snake-add-feet.html","Idioms with a story")]),
 dict(slug="huashe-tianzu-idiom", title="\"Draw a snake, add feet\" — what?!",
      point="成语含义 · 画蛇添足 = to overdo it", roles=["nao","zj"],
      hook="Xiao-Nao is drawing a snake and seriously adds four legs. Zi-Jing bursts in: \"Stop!\"",
      lines=[("画蛇添足","huà shé tiān zú","draw a snake, add feet"),
             ("古时候，有人画蛇比赛。","gǔ shíhou, yǒu rén huà shé bǐsài.","Long ago, people had a snake-drawing contest."),
             ("蛇加了脚，就不是蛇了！","Shé jiā le jiǎo, jiù bù shì shé le!","Add feet to a snake, it's no longer a snake!"),
             ("意思：多此一举！","yìsi: duō cǐ yī jǔ!","Meaning: to overdo it / gild the lily."),
             ("别画蛇添足！","Bié huà shé tiān zú!","Don't overdo it!")],
      joke="Xiao-Nao follows the idiom literally — and adds legs to the snake.",
      tags=["learnchinese","chengyu","idioms","chineseculture","hsk5"],
      links=[("learn-chinese-idiom-draw-snake-add-feet.html","Full story: 画蛇添足"),
             ("learn-chinese-idiom-carve-boat-seek-sword.html","Another idiom story")]),
 dict(slug="duoshao-vs-ji", title="Asking \"how many\" in Chinese — one word changes everything",
      point="疑问词用法 · 几 vs 多少", roles=["nao","bj"],
      hook="Xiao-Nao holds grapes and asks \"你有多少岁？\" Ba-Jie sprays his drink.",
      lines=[("你有多少岁？","nǐ yǒu duōshǎo suì?","\"How many age do you have?\""),
             ("不对！问年龄用\"几\"！","bù duì! wèn niánlíng yòng \"jǐ\"!","Wrong! For age, use jǐ!"),
             ("你几岁？","nǐ jǐ suì?","How old are you?"),
             ("几 + 小数字；多少 + 大数字","jǐ + small numbers; duōshǎo + big","jǐ for small numbers, duōshǎo for big"),
             ("你有几个苹果？多少钱？","nǐ yǒu jǐ ge píngguǒ? duōshǎo qián?","How many apples? How much money?")],
      joke="The absurd literal \"how much age\" — Ba-Jie can't contain himself.",
      tags=["learnchinese","mandarin","chinesegrammar","hsk2","chineseforbeginners"],
      links=[("scenario-l1.html","Free L1 dialogues"),
             ("free-chinese-lessons.html","All free lessons")]),
 dict(slug="reply-to-xiexie", title="How to reply to 谢谢 like a native",
      point="礼貌应答 · 不客气 / 没事儿 / 应该的", roles=["nao","bj"],
      hook="Ba-Jie hands over food; Xiao-Nao says \"不客气! 不客气!\" Ba-Jie tries not to laugh.",
      lines=[("给你吃。","gěi nǐ chī.","Here, have some."),
             ("谢谢！不客气！不客气！","xièxie! bù kèqi! bù kèqi!","Thanks! You're welcome! You're welcome!"),
             ("\"不客气\"是别人谢你时说的！","\"bù kèqi\" shì biérén xiè nǐ shí shuō de!","\"Bù kèqi\" is what YOU say when someone thanks YOU."),
             ("谢谢 → 不客气 / 没事儿 / 应该的","—","Replies: 不客气 / 没事儿 / 应该的"),
             ("谢谢——不客气！","—","Thanks — You're welcome!")],
      joke="Xiao-Nao jumps in with the other person's line.",
      tags=["learnchinese","chinesemanner","xiexie","mandarin","hsk1"],
      links=[("learn-chinese-city-walk.html","Polite Chinese in the city"),
             ("scenario-l1.html","More daily dialogues")]),
 dict(slug="wo-vs-women", title="In Chinese, dropping ONE word changes \"I\" to \"WE\"",
      point="人称代词 · 我 + 们 = 我们", roles=["nao","zj"],
      hook="Xiao-Nao holds up a certificate: \"我考过了！\" Zi-Jing points behind him: \"还有他们呢\".",
      lines=[("我考过了！","Wǒ kǎo guò le!","I passed the exam!"),
             ("是\"我们\"，不是\"我\"！","Shì \"wǒmen\", bù shì \"wǒ\"!","It's \"we,\" not \"I\"!"),
             ("我 + 们 = 我们","wǒ + men = wǒmen","wǒ + men = we"),
             ("我们考过了！","Wǒmen kǎo guò le!","We passed the exam!"),
             ("\"们\"表示复数，加在人或代词后","—","\"们\" marks plural for people / pronouns")],
      joke="Xiao-Nao takes all the credit; Zi-Jing corrects him on the spot.",
      tags=["learnchinese","chinesegrammar","pronouns","hsk1","mandarin"],
      links=[("chinese-skills.html","Chinese skills lab"),
             ("free-chinese-lessons.html","All free lessons")]),
 dict(slug="ganga-awkward", title="How to say \"awkward\" in Chinese",
      point="高频情绪词 · 尴尬 gāngà", roles=["nao","sg"],
      hook="Xiao-Nao waves at someone and gets it wrong — silence. Sheng-Guai's tone badges all start sweating.",
      lines=[("尴尬","gān gà","awkward"),
             ("gān (1st)  gà (4th)","—","Pronunciation: gān gà"),
             ("叫错名字，好尴尬！","Jiào cuò míngzi, hǎo gāngà!","Called someone by the wrong name — so awkward!"),
             ("说错话了，有点尴尬。","Shuō cuò huà le, yǒudiǎn gāngà.","Said the wrong thing, a bit awkward."),
             ("你学会了吗？别像我一样！","Nǐ xuéhuì le ma? Bié xiàng wǒ yíyàng!","Did you get it? Don't be like me!")],
      joke="A cringe moment plus Xiao-Nao's self-deprecation.",
      tags=["learnchinese","chinesevocabulary","emotions","ganga","mandarin"],
      links=[("learn-chinese-pet-economy.html","More real-life Chinese"),
             ("chinese-pronunciation-checker.html","Check your tones")]),
]

STYLE = """<style>
:root{--red:#c0392b;--red-dark:#96281b;--gold:#d4a017;--gold-light:#f6e7c1;--ink:#1f2937;--muted:#6b7280;--line:#e7e2d8;--bg:#faf7f0;--card:#fff;--green:#2e7d32}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:"PingFang SC","Microsoft YaHei","Segoe UI",Arial,sans-serif;background:var(--bg);color:var(--ink);line-height:1.7}
.wrap{max-width:900px;margin:0 auto;padding:0 20px}
header{background:var(--card);border-bottom:3px solid var(--gold);padding:12px 0;position:sticky;top:0;z-index:30}
header .wrap{display:flex;align-items:center;justify-content:space-between}
header a{color:var(--ink);text-decoration:none;font-size:14px}
header .brand{font-weight:800;color:var(--red);font-size:18px}
main{padding:26px 0 70px}
.kicker{font-size:11px;letter-spacing:2px;color:var(--gold);font-weight:800;text-transform:uppercase}
h1{font-size:29px;line-height:1.3;color:var(--red-dark);margin:6px 0 10px}
h2{font-size:19px;color:var(--red-dark);margin:26px 0 10px}
.lead{color:var(--muted);font-size:15px;margin:0 0 18px}
.back{display:inline-block;font-size:13px;color:var(--red);text-decoration:none;margin-bottom:12px}
.badge{display:inline-block;font-size:11px;font-weight:800;letter-spacing:.4px;background:var(--gold-light);color:#8a6d1f;border-radius:999px;padding:3px 10px;margin:0 6px 6px 0}
.cast{display:flex;gap:10px;flex-wrap:wrap;margin:14px 0 20px}
.cast .who{display:flex;align-items:center;gap:8px;background:#fff;border:1px solid var(--line);border-radius:999px;padding:5px 14px 5px 5px}
.cast img{width:38px;height:38px;border-radius:50%;object-fit:cover;border:2px solid var(--gold)}
.cast b{font-size:13px;color:var(--red-dark)}
.cast small{display:block;font-size:11px;color:var(--muted)}
.hook{background:linear-gradient(135deg,#fff,#f3ead9);border:1px solid var(--line);border-left:4px solid var(--red);border-radius:12px;padding:14px 18px;margin:0 0 22px;font-size:15px}
.scene{background:#fff;border:1px solid var(--line);border-radius:14px;padding:16px 18px;margin:0 0 12px;display:grid;grid-template-columns:34px 1fr;gap:14px}
.scene .num{width:30px;height:30px;border-radius:50%;background:var(--red);color:#fff;font-weight:800;font-size:13px;display:flex;align-items:center;justify-content:center}
.scene .zh{font-size:21px;color:var(--ink);font-weight:700}
.scene .py{font-size:14px;color:var(--gold);font-weight:600;margin-top:2px}
.scene .en{font-size:14px;color:var(--muted);margin-top:3px}
.joke{background:#f2f8f2;border:1px solid #d6e8d6;border-radius:12px;padding:12px 16px;font-size:14px;color:#2f5d2f;margin:20px 0}
.tags span{display:inline-block;font-size:12px;color:var(--blue,#2563eb);background:#eef4ff;border-radius:999px;padding:2px 9px;margin:0 5px 5px 0}
.rel{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px;margin-top:10px}
.rel a{display:block;background:#fff;border:1px solid var(--line);border-radius:12px;padding:13px 16px;text-decoration:none;color:var(--ink);font-size:14px;font-weight:600}
.rel a:hover{border-color:var(--gold);background:var(--gold-light)}
.rel a span{display:block;font-size:11px;color:var(--muted);font-weight:400;margin-top:2px}
.cta{text-align:center;background:var(--red);color:#fff;border-radius:14px;padding:18px;margin-top:26px}
.cta a{color:#fff;font-weight:800;text-decoration:underline}
.hub-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:14px;margin-top:18px}
.hub-card{display:block;background:#fff;border:2px solid var(--line);border-radius:16px;padding:16px;text-decoration:none;color:var(--ink);transition:.15s}
.hub-card:hover{transform:translateY(-3px);border-color:var(--gold);box-shadow:0 8px 22px rgba(0,0,0,.07)}
.hub-card .top{display:flex;align-items:center;gap:8px;margin-bottom:8px}
.hub-card img{width:40px;height:40px;border-radius:50%;object-fit:cover;border:2px solid var(--gold)}
.hub-card b{font-size:15px;color:var(--red-dark)}
.hub-card p{font-size:12px;color:var(--muted);margin:0 0 6px}
.hub-card .pt{font-size:12px;color:var(--green);font-weight:700}
footer{text-align:center;color:var(--muted);font-size:12px;padding:24px 0;border-top:1px solid var(--line)}
@media(max-width:640px){h1{font-size:23px}.scene{grid-template-columns:1fr}.scene .num{margin-bottom:4px}}
</style>"""

HEADER = """<header><div class="wrap"><a class="brand" href="index.html">HanziFace</a>
<a href="monkey-crew-shorts.html">← Monkey Crew Shorts</a></div></header>"""

FOOTER = """<footer>© 2026 HanziFace · Original characters inspired by Chinese folk clay art and public-domain Journey to the West & opera clown traditions. No copyrighted character designs or film stills used.</footer>"""

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")

def cast_html(roles):
    out = []
    for r in roles:
        img, name, role = ROLES[r]
        out.append(f'<div class="who"><img src="{img}" alt="{name}" width="38" height="38"><div><b>{name}</b><small>{role}</small></div></div>')
    return "".join(out)

def page(s, idx):
    scenes = "".join(
        f'<div class="scene"><div class="num">{i}</div><div><div class="zh">{esc(zh)}</div>'
        f'<div class="py">{esc(py)}</div><div class="en">{esc(en)}</div></div></div>'
        for i,(zh,py,en) in enumerate(s["lines"],1))
    tags = "".join(f'<span>#{t}</span>' for t in s["tags"])
    rel = "".join(f'<a href="{href}">{esc(label)}<span>hanziface.com</span></a>' for href,label in s["links"])
    schema = {
      "@context":"https://schema.org","@graph":[
        {"@type":"Article","headline":s["title"],"description":s["point"],
         "url":f'https://hanziface.com/shorts-{s["slug"]}',"inLanguage":"en",
         "publisher":{"@type":"Organization","name":"HanziFace","url":"https://hanziface.com"},
         "isAccessibleForFree":True,"about":{"@type":"Thing","name":s["point"]}}
      ]}
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(s['title'])} — Monkey Crew | HanziFace</title>
<meta name="description" content="{esc(s['point'])}. A short illustrated Chinese lesson with Xiao-Nao and friends — pinyin, English and culture notes.">
<link rel="icon" type="image/svg+xml" href="favicon.svg">
<link rel="canonical" href="https://hanziface.com/shorts-{s['slug']}">
<meta property="og:type" content="article">
<meta property="og:title" content="{esc(s['title'])} — Monkey Crew">
<meta property="og:description" content="{esc(s['point'])}">
<meta property="og:url" content="https://hanziface.com/shorts-{s['slug']}">
<script type="application/ld+json">{json.dumps(schema,ensure_ascii=False)}</script>
{STYLE}</head><body>
{HEADER}
<main class="wrap">
<a class="back" href="monkey-crew-shorts.html">← All 10 Monkey Crew shorts</a>
<div class="kicker">Monkey Crew · Short {idx} of 10</div>
<h1>{esc(s['title'])}</h1>
<p class="lead"><span class="badge">{esc(s['point'])}</span></p>
<div class="cast">{cast_html(s['roles'])}</div>
<div class="hook"><b>The hook: </b>{esc(s['hook'])}</div>
<h2>Line by line</h2>
{scenes}
<div class="joke"><b>Why it's funny: </b>{esc(s['joke'])}</div>
<div class="tags">Tags: {tags}</div>
<h2>Keep learning</h2>
<div class="rel">{rel}</div>
<div class="cta">Enjoyed this? Learn Chinese properly — <a href="free-chinese-lessons.html">start with 14 free full lessons →</a></div>
</main>
{FOOTER}</body></html>"""

def hub():
    cards = []
    items = []
    for i,s in enumerate(SHORTS,1):
        img,name,_ = ROLES[s["roles"][0]]
        cards.append(f'<a class="hub-card" href="shorts-{s["slug"]}.html"><div class="top"><img src="{img}" alt="{name}" width="40" height="40"><b>{i}. {esc(s["title"])}</b></div><p>{esc(s["hook"])}</p><div class="pt">{esc(s["point"])}</div></a>')
        items.append({"@type":"ListItem","position":i,"name":s["title"],"url":f'https://hanziface.com/shorts-{s["slug"]}'})
    schema = {"@context":"https://schema.org","@graph":[
      {"@type":"CollectionPage","name":"Monkey Crew Shorts","description":"Ten illustrated Chinese micro-lessons starring five original clay-figurine characters.","url":"https://hanziface.com/monkey-crew-shorts","inLanguage":"en","isAccessibleForFree":True,"publisher":{"@type":"Organization","name":"HanziFace","url":"https://hanziface.com"}},
      {"@type":"ItemList","name":"Monkey Crew Shorts","numberOfItems":10,"itemListElement":items}]}
    cast = "".join(f'<div class="who"><img src="{v[0]}" alt="{v[1]}" width="38" height="38"><div><b>{v[1]}</b><small>{v[2]}</small></div></div>' for v in ROLES.values())
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Monkey Crew Shorts: 10 Illustrated Chinese Micro-Lessons | HanziFace</title>
<meta name="description" content="Learn Chinese in 60 seconds with Monkey Crew — five original clay-figurine characters teaching tones, characters, idioms and daily Mandarin through funny illustrated shorts.">
<meta name="keywords" content="learn Chinese shorts, Chinese tones, Mandarin for beginners, Chinese characters, Chinese idioms, Monkey Crew">
<link rel="icon" type="image/svg+xml" href="favicon.svg">
<link rel="canonical" href="https://hanziface.com/monkey-crew-shorts">
<meta property="og:type" content="website">
<meta property="og:title" content="Monkey Crew Shorts: 10 Illustrated Chinese Micro-Lessons">
<meta property="og:description" content="Five original clay-figurine characters teach real Mandarin in 60-second illustrated stories.">
<meta property="og:url" content="https://hanziface.com/monkey-crew-shorts">
<script type="application/ld+json">{json.dumps(schema,ensure_ascii=False)}</script>
{STYLE}</head><body>
{HEADER}
<main class="wrap">
<div class="kicker">HanziFace Originals</div>
<h1>Monkey Crew — 10 illustrated Chinese micro-lessons</h1>
<p class="lead">Five original clay-figurine characters teach tones, characters, idioms and everyday Mandarin through short, funny scenes. Each story below is a complete text version: Chinese, pinyin, English, and the point behind the joke.</p>
<div class="cast">{cast}</div>
<h2>All 10 shorts</h2>
<div class="hub-grid">{"".join(cards)}</div>
<div class="cta">Ready for the full course? <a href="free-chinese-lessons.html">Start with 14 free full lessons →</a></div>
</main>
{FOOTER}</body></html>"""

if __name__ == "__main__":
    open("monkey-crew-shorts.html","w",encoding="utf-8",newline="\n").write(hub())
    for i,s in enumerate(SHORTS,1):
        open(f'shorts-{s["slug"]}.html',"w",encoding="utf-8",newline="\n").write(page(s,i))
    print("generated hub +", len(SHORTS), "short pages")
