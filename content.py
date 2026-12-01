# Content for The Four Gospels Side by Side. Verse text is the Berean Standard Bible (see verses.py).
# The event list and references are in events.py.
from verses import V
from events import SECTIONS, ORDER, ALL, n, count

def q(ref):
    return f'<p class="quote"><b>{ref}</b> {V[ref]}</p>'

def run(book, ch, a, b):
    return "".join(q(f"{book} {ch}:{i}") for i in range(a, b + 1))

def each(refs):
    return "".join(q(r) for r in refs)

def box(title, inner):
    return f'<h3>{title}</h3>{inner}'

def the(inner):
    return '<h3>The Word <span style="font-weight:400;font-size:.8em;color:var(--muted)">(Berean Standard Bible)</span></h3>' + inner

def stands(items):
    return "<h3>What stands out</h3><ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"

def trans(txt):
    return f'<div class="fair"><b>Translation matters</b>{txt}</div>'

def view(name, says, leans):
    return f'<div class="fair"><b>{name}</b>{says}<br><i>Leans on:</i> {leans}</div>'

def views(intro, items):
    return f"<h3>How people read it</h3><p>{intro}</p>" + "".join(items)

def fair(txt):
    return f'<div class="fair"><b>Fair to say</b>{txt}</div>'

def discuss(qs):
    return "<h3>Discuss</h3><ol>" + "".join(f"<li>{x}</li>" for x in qs) + "</ol>"

PAGES = []

def add(id, title, kicker, one, body, rabbits):
    PAGES.append((id, title, kicker, one, body, rabbits))

# ---------------------------------------------------------------- tables
def cell(r):
    r = r.strip()
    if not r:
        return '<span style="color:var(--muted)">—</span>'
    if r.startswith("("):
        return f'<i style="color:var(--muted)">{r}</i>'
    return r

def names(ev):
    return [nm for nm, r in zip(["Matthew", "Mark", "Luke", "John"], ev[1:5]) if n(r)]

def link(ev):
    k = ev[5]
    if not k:
        return ""
    pid, txt, _ = ORDER[k]
    return f'<br><a href="#/{pid}" style="font-size:.8rem">⇄ {txt}</a>'

def table(evs):
    rows = "".join(
        f"<tr><td>{ev[0]}{link(ev)}</td><td>{cell(ev[1])}</td><td>{cell(ev[2])}</td><td>{cell(ev[3])}</td><td>{cell(ev[4])}</td></tr>"
        for ev in evs)
    return ('<div style="overflow-x:auto"><table style="max-width:100%;font-size:.85rem"><thead><tr><th>Event</th><th>Matthew</th><th>Mark</th><th>Luke</th><th>John</th></tr></thead><tbody>'
            + rows + "</tbody></table></div>")

KEY = '<p style="font-size:.9rem;color:var(--muted)">A reference in <i>(parentheses)</i> is a related passage in a different place, or a disputed text. It is shown but not counted as that Gospel telling the story. A dash means that Gospel does not have it.</p>'

FOUR = [e for e in ALL if count(e) == 4]
THREE = [e for e in ALL if count(e) == 3]
TWO = [e for e in ALL if count(e) == 2]
ONE = [e for e in ALL if count(e) == 1]
ORD = [e for e in ALL if e[5] and ORDER[e[5]][2] == 'order']
DET = [e for e in ALL if e[5] and ORDER[e[5]][2] == 'detail']
NJOHN = sum(1 for e in ALL if n(e[4]))
ONLY = {g: [e for e in ONE if names(e) == [g]] for g in ["Matthew", "Mark", "Luke", "John"]}
SYN3 = [e for e in THREE if names(e) == ["Matthew", "Mark", "Luke"]]
TOTAL = len(ALL)

# ------------------------------------------------------------------ HOME
HOME = f"""<p>Four books tell the life of Jesus. They overlap a great deal, and they also differ: some stories are in all four, some in only one, and a few are told in a different order. This study lays them side by side so a group can see exactly where they agree, where each stands alone, and where the order changes.</p>
<h3>The count</h3>
<p>This study lists {TOTAL} events. Counting only where a Gospel actually tells the story:</p>
<table style="max-width:420px"><tr><th>Told in</th><th>Events</th></tr>
<tr><td>All four Gospels</td><td>{len(FOUR)}</td></tr>
<tr><td>Three Gospels</td><td>{len(THREE)}</td></tr>
<tr><td>Two Gospels</td><td>{len(TWO)}</td></tr>
<tr><td>One Gospel only</td><td>{len(ONE)}</td></tr>
<tr><td>Told in a different order or place</td><td>{len(ORD)} events marked</td></tr>
<tr><td>Same story, different details</td><td>{len(DET)} events marked</td></tr></table>
<p style="font-size:.9rem;color:var(--muted)">These numbers depend on how the stories are divided, so another list could give slightly different totals. The pattern is what matters.</p>
<h3>How each page works</h3>
<ol>
<li><b>The Word:</b> the verses, in full, with the book name.</li>
<li><b>What stands out:</b> a few plain observations.</li>
<li><b>Translation matters:</b> where a word changes how you read it.</li>
<li><b>How people read it:</b> the main readings and what each leans on.</li>
<li><b>Discuss:</b> questions for a group.</li>
</ol>
<h3>Start here</h3>
<div class="grid">
<a class="card" href="#/portraits"><div class="k">Orientation</div><b>Four portraits</b><span>Who each Gospel is written to, and what each says it is for</span></a>
<a class="card" href="#/why"><div class="k">Orientation</div><b>Why they differ</b><span>Four reasons people give, and what each leans on</span></a>
<a class="card" href="#/all"><div class="k">The whole list</div><b>Every event, side by side</b><span>One table, {TOTAL} events, with references</span></a>
</div>
<h3>What is the same, and what is not</h3>
<div class="grid">
<a class="card" href="#/four"><div class="k">{len(FOUR)} events</div><b>In all four</b><span>The shared backbone</span></a>
<a class="card" href="#/three"><div class="k">{len(THREE)} events</div><b>In three</b><span>Mostly Matthew, Mark and Luke</span></a>
<a class="card" href="#/two"><div class="k">{len(TWO)} events</div><b>In two</b><span>Pairs that share material</span></a>
<a class="card" href="#/one"><div class="k">{len(ONE)} events</div><b>In one only</b><span>What each Gospel alone gives us</span></a>
<a class="card" href="#/order"><div class="k">{len(ORD)} + {len(DET)} events</div><b>Different order or details</b><span>Same story, told in a different place or way</span></a>
</div>
<h3>Only in one Gospel</h3>
<div class="grid">
<a class="card" href="#/u-matthew"><div class="k">Matthew</div><b>What only Matthew has</b><span>{len(ONLY['Matthew'])} events</span></a>
<a class="card" href="#/u-mark"><div class="k">Mark</div><b>What only Mark has</b><span>{len(ONLY['Mark'])} events</span></a>
<a class="card" href="#/u-luke"><div class="k">Luke</div><b>What only Luke has</b><span>{len(ONLY['Luke'])} events</span></a>
<a class="card" href="#/u-john"><div class="k">John</div><b>What only John has</b><span>{len(ONLY['John'])} events</span></a>
</div>
<h3>Where the order differs, in depth</h3>
<div class="grid">
<a class="card" href="#/o-tempt"><div class="k">Beginning</div><b>The temptations</b><span>Two Gospels, two orders</span></a>
<a class="card" href="#/o-nazareth"><div class="k">Galilee</div><b>Rejection at Nazareth</b><span>Start of the ministry or the middle?</span></a>
<a class="card" href="#/o-call"><div class="k">Galilee</div><b>Calling the first disciples</b><span>Three settings</span></a>
<a class="card" href="#/o-temple"><div class="k">Jerusalem</div><b>Cleansing the temple</b><span>Once, or twice?</span></a>
<a class="card" href="#/o-anoint"><div class="k">Holy Week</div><b>The anointing</b><span>One woman, or two?</span></a>
<a class="card" href="#/o-supper"><div class="k">Passion</div><b>The day of the Last Supper</b><span>The hardest date question</span></a>
<a class="card" href="#/o-denials"><div class="k">Passion</div><b>Peter's denials</b><span>Same three, different details</span></a>
<a class="card" href="#/o-tomb"><div class="k">Resurrection</div><b>The empty tomb</b><span>Who went, who they saw</span></a>
</div>
<h3>More</h3>
<div class="grid">
<a class="card" href="#/o-confess"><div class="k">Detail</div><b>Peter's confession</b><span>Matthew says more than Mark and Luke</span></a>
<a class="card" href="#/o-cross"><div class="k">Detail</div><b>Words from the cross</b><span>Who records which</span></a>
<a class="card" href="#/o-endings"><div class="k">Detail</div><b>How each Gospel ends</b><span>Including Mark's two endings</span></a>
<a class="card" href="#/o-length"><div class="k">Detail</div><b>How long was the ministry?</b><span>One Passover or three?</span></a>
<a class="card" href="#/sources"><div class="k">Notes</div><b>Sources and limits</b><span>Where the list came from</span></a>
</div>"""
add("home", "The Four Gospels Side by Side", "Start here", "", HOME, [])

# ------------------------------------------------------------------ PORTRAITS
add("portraits", "Four portraits", "Orientation",
"Each Gospel names, in its own words or by long tradition, who it is for and what it is trying to do.",
the(q("Luke 1:1") + q("Luke 1:2") + q("Luke 1:3") + q("Luke 1:4") + q("John 20:30") + q("John 20:31")) +
"""<h3>The traditional summary</h3>
<table><tr><th></th><th>Matthew</th><th>Mark</th><th>Luke</th><th>John</th></tr>
<tr><td>Often described as</td><td>The promised King</td><td>The Servant</td><td>The Son of Man</td><td>The Son of God</td></tr>
<tr><td>Traditionally written first for</td><td>Jewish readers</td><td>Roman or Gentile readers</td><td>Gentile readers (Theophilus)</td><td>Everyone, to believe</td></tr>
<tr><td>Starts with</td><td>A genealogy</td><td>The ministry of John</td><td>A stated purpose, then the birth stories</td><td>The Word with God before creation</td></tr></table>
<p style="font-size:.9rem;color:var(--muted)">That table is a long-standing teaching tool, not something the Gospels say about themselves. Only Luke and John state their own purpose, quoted above.</p>""" +
stands([
"Luke says he \"carefully investigated everything from the beginning\" and wrote for one reader, Theophilus. His purpose is certainty.",
"John says up front that he chose from a larger pile. \"Many other signs\" were left out, and what he kept was kept so that people would believe.",
"That means every Gospel is a selection. None claims to be a complete diary, which is the first thing to hold in mind when two accounts differ.",
"John's selection is mostly his own. Of the {NJOHN} events in this study that John tells, {len(ONLY['John'])} are found in no other Gospel.".replace("{NJOHN}", str(NJOHN)).replace("{len(ONLY['John'])}", str(len(ONLY['John']))),
]) +
trans("<b>\"Orderly account\"</b> (Luke 1:3) renders the Greek <i>kathexēs</i>, \"in order\" or \"one after another.\" Whether that means strict calendar order or a purposeful arrangement is itself debated, and it matters for every order question in this study.") +
discuss([
"Luke and John both say why they wrote. How should that shape how we read what each included and left out?",
"If every Gospel is a selection, what do we gain from reading all four instead of one?",
"Why might God have given us four accounts instead of one combined account?",
]),
[("why", "Why the Gospels differ"), ("all", "Every event, side by side"), ("u-john", "What only John has")])

# ------------------------------------------------------------------ WHY
add("why", "Why the Gospels differ", "Orientation",
"Four explanations are offered for why the same life reads differently in four books, and they are not mutually exclusive.",
"""<p>Before looking at specific stories, it helps to know the main ways people explain differences. Most readers hold a mix.</p>""" +
view("1. Different witnesses, different memories", "Each writer tells what he or his sources saw and judged worth telling. Two honest witnesses to one event rarely give identical accounts, and small differences in wording, who is named, or how many, can be that and nothing more.", "Luke 1:2 (eyewitnesses and servants of the word) and John 20:30 (a selection)") +
view("2. Arranged by theme, not by the calendar", "A writer may group teaching or miracles by topic and not by date. On this view some \"order differences\" are not errors or conflicts, because the writer never claimed to give strict order for that part.", "The way Matthew gathers teaching into long blocks, and the debate over what Luke 1:3 means by \"orderly\"") +
view("3. Different audiences and purposes", "Each Gospel stresses what its first readers most needed to hear, and shapes the story toward that.", "The portrait of each Gospel; the stated purposes of Luke and John") +
view("4. Literary relationship", "Matthew, Mark and Luke share so much wording that many scholars think one used another or they used a common source. The usual view is that Mark came first; a minority, including some conservative scholars, put Matthew first; others say the three are independent. John is largely separate from the other three.", "The close verbal agreement between the first three, and the large distance between them and John") +
fair("Readers who hold that the Gospels are fully reliable usually treat apparent conflicts as differences of selection, summary and arrangement, and work to show how the accounts fit together. Others see real tension and treat the differences as evidence of how each writer shaped the story. Both start from the same texts; they disagree about how much freedom a writer had and how to weigh the options when two accounts cannot easily be fitted.") +
discuss([
"Which of the four explanations seems strongest to you for the temptations? For the date of the Last Supper? Does the answer change by case?",
"Is it a problem for faith if a writer arranges material by theme? Why or why not?",
"How would you answer someone who says the differences prove the Gospels cannot be trusted?",
]),
[("portraits", "Four portraits"), ("order", "Where the order differs"), ("o-tempt", "Start with the temptations")])

# ------------------------------------------------------------------ MASTER TABLE
body = KEY
for sec, evs in SECTIONS:
    body += f"<h2>{sec}</h2>" + table(evs)
add("all", "Every event, side by side", "The whole list",
f"{TOTAL} events across the four Gospels, with where each is told and a marker where the order differs.",
body,
[("four", "In all four"), ("order", "Where the order differs"), ("one", "In one only")])

def listpage(id, title, kicker, one, evs, intro, rabbits):
    body = f"<p>{intro}</p>" + KEY + table(evs)
    add(id, title, kicker, one, body, rabbits)

from collections import Counter
_pc = Counter(" and ".join(names(e)) for e in TWO)
PAIRNOTE = "By pair: " + "; ".join(f"{k} ({v})" for k, v in _pc.most_common()) + "."
listpage("four", "In all four Gospels", f"{len(FOUR)} events",
"The shared backbone: where all four writers tell the same event.",
FOUR, "These are the events all four Gospels tell. They form the core of the story that no reader can miss.",
[("three", "In three"), ("all", "Every event"), ("o-cross", "Words from the cross")])
listpage("three", "In three Gospels", f"{len(THREE)} events",
"Most of what three Gospels share is Matthew, Mark and Luke; these are called the Synoptic Gospels.",
THREE, f"{len(SYN3)} of these {len(THREE)} are shared by Matthew, Mark and Luke with John silent. Matthew, Mark and Luke are called the <i>Synoptic</i> Gospels, a word meaning \"seen together,\" because they can be laid side by side so easily.",
[("two", "In two"), ("four", "In all four"), ("why", "Why they differ")])
listpage("two", "In two Gospels", f"{len(TWO)} events",
"Events that appear in exactly two Gospels.",
TWO, "These are events found in exactly two of the four. " + PAIRNOTE + "",
[("one", "In one only"), ("three", "In three"), ("all", "Every event")])
listpage("one", "In one Gospel only", f"{len(ONE)} events",
"What each Gospel alone gives us, and what we would not know without it.",
ONE, "Each of these is told by only one Gospel. The pages below look at each Gospel's own material.",
[("u-matthew", "Only in Matthew"), ("u-mark", "Only in Mark"), ("u-luke", "Only in Luke"), ("u-john", "Only in John")])

# ------------------------------------------------------------------ ORDER INDEX
def ordrows(evs):
    return "".join(f'<tr><td><a href="#/{ORDER[e[5]][0]}">{e[0]}</a></td><td>{ORDER[e[5]][1]}</td></tr>' for e in evs)
add("order", "Where the order or details differ", f"{len(ORD)} + {len(DET)} events marked",
"The same story told in a different place, or with different details. Each linked page quotes the verses.",
"<h3>Told in a different place or order</h3><table style=\"max-width:100%\"><tr><th>Event</th><th>What differs</th></tr>" + ordrows(ORD) + "</table>"
+ "<h3>Same place, different details</h3><table style=\"max-width:100%\"><tr><th>Event</th><th>What differs</th></tr>" + ordrows(DET) + "</table>"
+ "<p style=\"font-size:.9rem;color:var(--muted)\">Some events are marked more than once because a single difference touches more than one story.</p>",
[("o-tempt", "The temptations"), ("o-temple", "Cleansing the temple"), ("o-supper", "The day of the Last Supper"), ("o-tomb", "The empty tomb")])

# ------------------------------------------------------------------ O-TEMPT
add("o-tempt", "The temptations", "Matthew 4 and Luke 4",
"Matthew and Luke give the same three temptations in a different second and third order; Mark mentions the temptation without detail.",
the("<h4>Matthew 4:1-11</h4>" + run("Matthew", 4, 1, 11) + "<h4>Luke 4:1-13</h4>" + run("Luke", 4, 1, 13) + "<h4>Mark 1:12-13</h4>" + run("Mark", 1, 12, 13)) +
"""<h3>The order, side by side</h3>
<table><tr><th></th><th>Matthew</th><th>Luke</th></tr>
<tr><td>First</td><td>Stones to bread (4:3)</td><td>A stone to bread (4:3)</td></tr>
<tr><td>Second</td><td>Pinnacle of the temple (4:5-6)</td><td>All the kingdoms (4:5-7)</td></tr>
<tr><td>Third</td><td>All the kingdoms (4:8-9)</td><td>Pinnacle of the temple, in Jerusalem (4:9-11)</td></tr>
<tr><td>Ends</td><td>The devil leaves; angels minister (4:11)</td><td>The devil leaves \"until an opportune time\" (4:13)</td></tr></table>""" +
stands([
"The three temptations are the same, and so are Jesus' three answers. Only the second and third are swapped.",
"Matthew's wording reads like a sequence: \"Then,\" \"Again,\" and finally \"Away from Me, Satan!\" (4:10). Luke's reads \"Then... Then...\" and ends in Jerusalem (4:9).",
"Matthew has \"stones\" (plural, 4:3); Luke has \"this stone\" (singular, 4:3).",
"Only Matthew has Jesus say \"Away from Me, Satan!\" (4:10); Luke has no such line at the same point.",
"Mark gives the fact (forty days, Satan, wild animals, angels) and none of the three temptations (Mark 1:13).",
]) +
trans("<b>\"Tempted\"</b> (Matthew 4:1, Luke 4:2, Mark 1:13) is the Greek <i>peirazō</i>, which means both \"to test\" and \"to tempt.\" Which one is meant depends on who is doing it: God tests, the devil tempts, and here both are true at once, since the Spirit led Jesus there. <b>\"Pinnacle\"</b> (<i>pterygion</i>) means literally \"little wing\" and probably refers to a corner or edge of the temple complex.") +
views("Which order is the original, or are both fine?", [
view("Matthew gives the order they happened", "The linking words \"Then,\" \"Again\" suggest a time order, and Luke has re-arranged to end at Jerusalem.", "Matthew's connecting words; the way Luke's Gospel is built around the journey to Jerusalem"),
view("Luke gives the order they happened", "Luke's simpler \"and\" links are no claim of sequence either way, and the temple is a fitting climax.", "The third temptation as the most dangerous: a temptation to test God in His own house"),
view("Neither claims strict order", "Both writers were after the same content and placed it where it fit their narrative.", "Luke 1:3's debated \"orderly\" and the way the Gospels group other material by theme"),
]) +
fair("All three readings fit the text, and none changes the content of any temptation or any answer. The disagreement is about whether strict order was part of what either writer was trying to give.") +
discuss([
"Do the swapped orders change the meaning of any single temptation? Why or why not?",
"If Matthew's order is the actual order, why might Luke have moved the pinnacle to last?",
"What does it tell us that Jesus answers each temptation with Scripture?",
]),
[("o-nazareth", "Nazareth: another Luke arrangement"), ("order", "All order differences"), ("why", "Why they differ")])

# ------------------------------------------------------------------ O-NAZARETH
add("o-nazareth", "Rejection at Nazareth", "Luke 4, Mark 6 and Matthew 13",
"Luke places the Nazareth visit at the very start of the public ministry; Matthew and Mark place a rejection at Nazareth much later.",
the("<h4>Luke 4:16-31</h4>" + run("Luke", 4, 16, 31) + "<h4>Mark 6:1-6</h4>" + run("Mark", 6, 1, 6) + "<h4>Matthew 13:53-58</h4>" + run("Matthew", 13, 53, 58)) +
stands([
"Luke's visit comes right after the temptation, as the first public act. Matthew and Mark place theirs after the parables, deep into the ministry.",
"Luke 4:23 has the crowd say they have heard of what Jesus did in Capernaum. Yet in Luke's own order, Jesus does not go down to Capernaum until the verse right after Nazareth (4:31). That is a hint that something has been compressed or moved.",
"Only Luke records the reading from Isaiah and the anger that nearly threw Jesus off the cliff (Luke 4:18-19, 28-29).",
"Matthew and Mark share the \"carpenter's son\" or \"the carpenter\" sentences and the \"prophet without honor\" line (Mark 6:4, Matthew 13:57), and both mention His brothers and sisters.",
"Matthew 13:58 says He did not do many miracles there; Mark 6:5 says He could do no miracle except to heal a few.",
]) +
trans("<b>\"Hometown\"</b> (Mark 6:1, Matthew 13:54) renders <i>patris</i>, \"fatherland\" or home town, and is the same word in all three accounts. Mark 6:5's \"could not\" (<i>ouk edynato</i>) is stronger than Matthew 13:58's \"did not,\" and readers differ on whether that matters.") +
views("One visit or two?", [
view("Two visits", "Luke's is an early visit with Isaiah and a near-lynching. Matthew and Mark describe a later visit with a different reaction: astonishment and offense, not attempted murder.", "The differences in what happens (cliff vs. offense) and in where each sits in its Gospel"),
view("One visit, told by Luke out of order", "Luke moved it up to open the ministry because it states the theme: good news to the poor and a rejection by His own. The details differ because each writer picked what he needed.", "The shared sayings (\"no prophet is accepted\") and the thematic opening in Luke"),
]) +
fair("Both readings are held by serious readers. Those who argue for one visit usually point to the thematic placement in Luke; those who argue for two point to the different reactions. The text does not settle it.") +
discuss([
"Does the Capernaum hint in Luke 4:23 favor one visit placed early, or two visits?",
"Why might Luke begin the ministry with a story of rejection?",
"What do the sayings about a prophet at home teach about how people treat those they know best?",
]),
[("o-call", "The first disciples"), ("o-tempt", "The temptations"), ("order", "All order differences")])

# ------------------------------------------------------------------ O-CALL
add("o-call", "Calling the first disciples", "Matthew 4, Mark 1, Luke 5, John 1",
"Matthew and Mark tell the same call by the Sea of Galilee, Luke tells a call that comes with a great catch of fish, and John has the first meeting at the Jordan.",
the("<h4>Matthew 4:18-22</h4>" + run("Matthew", 4, 18, 22) + "<h4>Mark 1:16-20</h4>" + run("Mark", 1, 16, 20) + "<h4>Luke 5:1-11</h4>" + run("Luke", 5, 1, 11) + "<h4>John 1:35-42</h4>" + run("John", 1, 35, 42) + "<h4>Luke 4:38-39 (what comes just before in Luke)</h4>" + run("Luke", 4, 38, 39)) +
stands([
"Matthew and Mark are nearly word for word: two sets of brothers, \"Come, follow Me,\" and \"fishers of men.\"",
"Luke has no \"Come, follow Me\" in the same form. Instead, a fishing miracle and \"From now on you will catch men\" (5:10).",
"John has a different setting entirely: the Jordan, John the Baptist's testimony, and Andrew bringing his brother Simon (1:35-42).",
"In John, Jesus gives Simon the name Cephas (Peter) at the very first meeting (1:42). In Matthew it is already \"Simon called Peter\" (4:18).",
"In Luke, Jesus has already healed Simon's mother-in-law at Simon's home (4:38-39) before the call in chapter 5.",
]) +
trans("<b>\"Cephas\"</b> (John 1:42) is Aramaic for \"rock\" and <b>\"Peter\"</b> (<i>Petros</i>) is the Greek for the same word. John translates the name into Greek for his readers. <b>\"Fishers of men\"</b> in Matthew and Mark reads literally \"fishers of people\" and is used there as a call to bring people in.") +
views("How do these fit together?", [
view("Stages of one relationship", "Jesus meets Andrew and Peter at the Jordan (John 1), is known to them and has visited Peter's home (Luke 4), and then calls them to leave their trade by the lake (Matthew 4, Mark 1), with Luke 5 giving the same occasion with the miracle added.", "Luke 4:38-39 showing Peter already knew Jesus; John 1:35-42 showing an earlier meeting"),
view("Luke 5 is a different event", "A second call, or a recommissioning after the catch, because Luke's version includes a miracle and Peter's confession of sin that Matthew and Mark do not.", "The details Luke alone has: the night of failed fishing, the sinking boats, \"Go away from me, Lord\""),
view("The accounts are one event, told differently", "Matthew and Mark give the short form, Luke the longer form, and John a separate earlier meeting.", "The shared names and the same lake setting"),
]) +
fair("The text does not say which of these is right. Most readers agree that John 1 is an earlier meeting and Matthew 4 and Mark 1 are the same call; the open question is Luke 5.") +
discuss([
"What does it mean that Peter knew Jesus before he was called to leave the nets?",
"Why would Luke include the miracle and Peter's confession of sin?",
"Which of the three versions of the call would you most want if you only had one?",
]),
[("o-nazareth", "Nazareth"), ("o-confess", "Peter's confession"), ("order", "All order differences")])

# ------------------------------------------------------------------ O-SERMON
add("o-sermon", "Sermon on the Mount and on the Plain", "Matthew 5 and Luke 6",
"Matthew has the Sermon on the Mount; Luke has a shorter sermon on a level place. They share the Beatitudes but differ in setting, length and what comes first.",
the(run("Matthew", 5, 1, 3) + run("Luke", 6, 17, 20) + run("Luke", 6, 24, 26)) +
stands([
"Matthew has Jesus go \"up on the mountain\" (5:1); Luke has Him come \"down\" and stand \"on a level place\" (6:17).",
"Matthew's version: \"Blessed are the poor in spirit\" (5:3). Luke's: \"Blessed are you who are poor\" (6:20), spoken to the disciples.",
"Only Luke has the matching \"woes\" (6:24-26).",
"In Matthew, the Twelve are named after the sermon (10:1-4). In Luke they are chosen just before it (6:12-16). Mark has no sermon, but also places the choosing of the Twelve early (3:13-19).",
"Matthew's sermon runs three chapters (5-7); Luke's runs 6:17-49. Some of what is in Matthew's sermon appears in Luke in other chapters, for example the Lord's Prayer in Luke 11:1-4.",
]) +
trans("<b>\"Blessed\"</b> (<i>makarios</i>) is often \"happy\" or \"fortunate\" in older translations and \"blessed\" in most modern ones. <b>\"Poor in spirit\"</b> (Matthew) versus <b>\"poor\"</b> (Luke) is one of the best-known differences between the two sermons.") +
views("Same sermon or two?", [
view("Two sermons", "Jesus taught on many occasions and surely repeated material. One was on a mountain, one on a level place, with different content and audience.", "The differences in setting and length"),
view("One sermon, reported in different forms", "Matthew gathers more of Jesus' teaching into one block; Luke gives the core and places the rest elsewhere. Both are faithful.", "The shared opening beatitudes and closing about the house on the rock"),
]) +
fair("Both are held, and both fit the text. What is not in doubt is that Matthew and Luke both treat this teaching as central.") +
discuss([
"What is the difference in meaning between \"poor in spirit\" and \"poor\"?",
"Why would Luke include woes alongside the blessings?",
"Does it matter whether this was one sermon or two?",
]),
[("o-storm", "Another arrangement difference"), ("order", "All order differences"), ("why", "Why they differ")])

# ------------------------------------------------------------------ O-STORM
add("o-storm", "The storm, and the call of Levi", "Matthew 8-9, Mark 2-5 and Luke 5-8",
"Matthew places the storm and the Gerasene miracles before the call of Levi; Mark and Luke place the call of Levi first.",
"""<p>This is a difference in arrangement only. No verse changes. It shows how Matthew groups miracles together.</p>
<table><tr><th>Matthew</th><th>Mark</th><th>Luke</th></tr>
<tr><td>Leper (8:1-4)</td><td>Leper (1:40-45)</td><td>Leper (5:12-16)</td></tr>
<tr><td>Centurion (8:5-13)</td><td>Paralytic (2:1-12)</td><td>Paralytic (5:17-26)</td></tr>
<tr><td>Peter's mother-in-law (8:14-15)</td><td>Call of Levi (2:13-17)</td><td>Call of Levi (5:27-32)</td></tr>
<tr><td>Storm stilled (8:23-27)</td><td>Fasting; Sabbath; withered hand (2:18-3:6)</td><td>Fasting; Sabbath; withered hand (5:33-6:11)</td></tr>
<tr><td>Gerasene (8:28-34)</td><td>The Twelve chosen; parables (3:13-4:34)</td><td>Sermon; Nain; parables (6:12-8:18)</td></tr>
<tr><td>Paralytic (9:1-8)</td><td>Storm stilled (4:35-41)</td><td>Storm stilled (8:22-25)</td></tr>
<tr><td>Call of Levi (9:9-13)</td><td>Gerasene (5:1-20)</td><td>Gerasene (8:26-39)</td></tr></table>""" +
stands([
"In Matthew, the storm and the Gerasene miracles come in chapter 8, before the paralytic and Levi in chapter 9.",
"In Mark and Luke, the paralytic and Levi come first, then the sermon material, then the storm and the Gerasene miracles.",
"Matthew 8-9 is a cluster of miracles, which suggests he grouped them to show Jesus' authority before the sending of the Twelve in chapter 10.",
]) +
views("Which order is real?", [
view("Matthew grouped by theme", "Matthew collects miracles into one block and gives the teaching in another. Mark and Luke, who tell more in story order, preserve the calendar.", "Matthew's visible blocks of teaching (chapters 5-7, 10, 13, 18, 24-25) and miracles (chapters 8-9)"),
view("Mark and Luke have grouped, and Matthew has the real order", "Less common. It would mean the storm came before Levi.", "Matthew's own sequence of chapters 8 and 9"),
]) +
fair("Many readers hold that Matthew grouped his miracles by theme. Saying so does not mean the miracles did not happen; it means Matthew may not have promised calendar order here.") +
discuss([
"What does a thematic arrangement gain a reader? What does it cost?",
"If Matthew grouped miracles, is he saying anything untrue?",
]),
[("o-sermon", "The two sermons"), ("order", "All order differences")])

# ------------------------------------------------------------------ O-TEMPLE
add("o-temple", "Cleansing the temple", "John 2 and Matthew 21, Mark 11, Luke 19",
"John puts a temple cleansing at the start of the ministry; Matthew, Mark and Luke put one in the final week.",
the("<h4>John 2:13-22</h4>" + run("John", 2, 13, 22) + "<h4>Matthew 21:12-13</h4>" + run("Matthew", 21, 12, 13) + "<h4>Mark 11:15-17</h4>" + run("Mark", 11, 15, 17) + "<h4>Luke 19:45-46</h4>" + run("Luke", 19, 45, 46) + "<h4>Quoted in the Synoptics: Isaiah 56:7 and Jeremiah 7:11</h4>" + q("Isaiah 56:7") + q("Jeremiah 7:11") + "<h4>Quoted in John: Psalm 69:9</h4>" + q("Psalm 69:9") + "<h4>The \"destroy this temple\" saying at the trial</h4>" + run("Mark", 14, 57, 58) + q("Matthew 26:61")) +
stands([
"John places it at a Passover near the start (2:13); the others at the end, just after the triumphal entry.",
"John's version has a whip of cords, sheep and cattle (2:15) and quotes Psalm 69:9. The others quote Isaiah 56:7 and Jeremiah 7:11 about a \"house of prayer\" and a \"den of robbers.\"",
"Only John records the sign demanded and Jesus' answer about destroying and raising \"this temple\" (2:18-22).",
"At the trial, false witnesses twist a saying about destroying the temple and rebuilding it in three days (Mark 14:58, Matthew 26:61), which is close to John 2:19.",
"Only Mark 11:16 mentions that Jesus would not allow anyone to carry merchandise through the temple.",
]) +
trans("<b>\"Temple\"</b> in John 2:19-21 uses <i>naos</i> (the sanctuary building itself) and in 2:14-15 <i>hieron</i> (the whole temple area). John's shift in word may mark the move from the building to the body of Jesus. <b>\"Den of robbers\"</b> (<i>spēlaion lēstōn</i>) is the Jeremiah phrase from the Septuagint.") +
views("Once or twice?", [
view("Two cleansings", "One at the first Passover, as John says, and a second at the last, as the others say. Different details, different quotations, different reactions: a demand for a sign in John, and in the others the leaders look for a way to destroy Him.", "The different wording and Scripture quotations, and that the two accounts have different follow-ups"),
view("One cleansing, with John moving it", "John arranged it early because it fits his theme: Jesus as the new temple, with the saying about His body at the opening of the Gospel.", "John's theological emphasis and the close tie of the \"destroy this temple\" saying to the trial"),
view("One cleansing, with the others moving it", "The cleansing really was early, and the Synoptics placed it in Holy Week to explain the opposition.", "The suggestion that the Synoptics name only one Passover"),
]) +
fair("Many conservative interpreters hold two cleansings, but one-cleansing views are held by serious readers on both sides. A third question, how many Passovers fall in Jesus' ministry, is on its own page.") +
discuss([
"What would it mean for John's Gospel if the cleansing really happened early?",
"Why would Jesus do it twice? What would repeating the act show?",
"How does the saying about the temple of His body change the meaning of the act?",
]),
[("o-length", "How long was the ministry?"), ("o-fig", "The fig tree and the temple"), ("o-supper", "The day of the Last Supper")])

# ------------------------------------------------------------------ O-FIG
add("o-fig", "The fig tree and the temple", "Matthew 21 and Mark 11",
"Matthew and Mark both tell of the cursed fig tree and the temple, but arrange them differently across the days.",
the("<h4>Matthew 21:18-20 (fig tree)</h4>" + run("Matthew", 21, 18, 20) + "<h4>Mark 11:11-14 and 20-21</h4>" + run("Mark", 11, 11, 14) + run("Mark", 11, 20, 21)) +
stands([
"In Mark, Jesus enters the temple on the day of the entry, looks around, and leaves for Bethany (11:11). The next day He curses the fig tree, then cleanses the temple (11:12-17). The tree is seen withered the day after (11:20).",
"In Matthew, the cleansing (21:12-13) comes the same day as the entry, and the fig tree is cursed the next morning and withers at once (21:18-20).",
"Matthew says the tree \"immediately\" withered (21:19); Mark says the disciples saw it withered \"from its roots\" the next morning (11:20).",
"Mark wraps the temple cleansing inside the fig tree story (the sandwich style). Matthew tells them one after another.",
]) +
trans("<b>\"Immediately\"</b> (Matthew 21:19, <i>parachrēma</i>) is a strong word that Matthew uses for sudden events. Mark's wording leaves a night between the curse and the sight of the withered tree.") +
views("Which is more exact?", [
view("They are compatible", "Mark gives the fuller timeline, with the tree withering overnight. Matthew compresses the two days into a single scene without denying the timeline.", "Mark's explicit \"the next day\" and \"in the morning\" markers, and Matthew's habit of tightening stories"),
view("They differ in order", "Matthew's version has the cleansing on the first day and the tree on the second; Mark has the tree and the cleansing on the second day, with the tree first.", "The explicit day markers in each Gospel"),
]) +
fair("Both are possible. The central point, that the tree stands for a barren temple, is in both.") +
discuss([
"Why might Mark have wrapped the temple scene inside the fig tree story?",
"What is the symbolism of a tree in leaf with no fruit?",
]),
[("o-temple", "The temple cleansing"), ("order", "All order differences")])

# ------------------------------------------------------------------ O-ANOINT
add("o-anoint", "The anointing", "Matthew 26, Mark 14, John 12 and Luke 7",
"Three Gospels tell an anointing at Bethany near the end; Luke tells an anointing of Jesus' feet at a Pharisee's house much earlier. One woman or two, and one event or two?",
the("<h4>Matthew 26:6-13</h4>" + run("Matthew", 26, 6, 13) + "<h4>Mark 14:3-9</h4>" + run("Mark", 14, 3, 9) + "<h4>John 12:1-8</h4>" + run("John", 12, 1, 8) + "<h4>Luke 7:36-50</h4>" + run("Luke", 7, 36, 50)) +
"""<h3>Side by side</h3>
<table><tr><th></th><th>Matthew</th><th>Mark</th><th>John</th><th>Luke</th></tr>
<tr><td>Where</td><td>Bethany, Simon the Leper</td><td>Bethany, Simon the Leper</td><td>Bethany, dinner for Jesus; Martha serves</td><td>A Pharisee's house, a town</td></tr>
<tr><td>Who</td><td>A woman</td><td>A woman</td><td>Mary (sister of Martha and Lazarus)</td><td>A sinful woman</td></tr>
<tr><td>Anointed</td><td>His head</td><td>His head</td><td>His feet</td><td>His feet</td></tr>
<tr><td>Who objects</td><td>The disciples</td><td>Some present</td><td>Judas Iscariot</td><td>Simon the Pharisee, to himself</td></tr>
<tr><td>Jesus says</td><td>Prepared my body for burial</td><td>Anoint my body in advance of burial</td><td>For the day of my burial</td><td>Her many sins are forgiven</td></tr>
<tr><td>When</td><td>Not dated</td><td>Not dated</td><td>Six days before Passover</td><td>Early, in Galilee</td></tr></table>""" +
stands([
"Matthew, Mark and John agree on the central lines: expensive perfume, a complaint about waste and the poor, and \"The poor you will always have with you, but you will not always have Me\" (Matthew 26:11, Mark 14:7, John 12:8).",
"Only John names the woman and the objector (Mary and Judas, John 12:3-4), and only John says Judas was a thief (12:6).",
"Mark gives the price, \"over three hundred denarii\" (14:5), and John the same number (12:5). Matthew gives no number.",
"Luke's account shares the jar of perfume and the feet-wiping, but not the poor, the cost, the burial, or Bethany. It has a parable of two debtors and forgiveness of sins.",
"Matthew and Mark tell the anointing without a date, after the plot to kill Jesus; John says it was six days before the Passover (12:1).",
]) +
trans("<b>\"Anointed\"</b> in these passages is not always the same Greek verb: Matthew and Mark use words for pouring perfume, John and Luke for anointing the feet. <b>\"Pure nard\"</b> (Mark 14:3, John 12:3) is a costly oil from a plant imported from India. <b>\"Denarii\"</b> were a day's wage for a laborer, so three hundred is close to a year's pay.") +
views("One woman, or two?", [
view("Luke is a separate event", "Different house, different Simon, different time and place (Galilee), the feet and not the head, and a different lesson (forgiveness vs. burial).", "The many differences in setting and purpose"),
view("Luke is the same event, moved early", "The perfume, the alabaster jar, the feet, the hair, the name Simon, are too close to be coincidence.", "The shared details: the jar, the feet, the hair, and a man named Simon"),
view("Matthew, Mark and John are one event", "The central sayings are the same. The head or feet difference is small, and both could be true: she poured on His head and anointed His feet.", "The shared \"poor you will always have\" line and the Bethany setting"),
]) +
fair("The great majority of readers treat the Bethany accounts as one event. The question is Luke. The text does not decide it, and the two sides are both held with good reason.") +
discuss([
"If John and Mark both say the perfume cost about three hundred denarii, what does that suggest about their sources?",
"Why might Mark and Matthew place the anointing where they do, right after the plot against Jesus?",
"What does the repeated line about the poor teach about priorities?",
]),
[("o-supper", "The day of the Last Supper"), ("order", "All order differences"), ("u-john", "John's own material")])

# ------------------------------------------------------------------ O-SUPPER
add("o-supper", "The day of the Last Supper", "Matthew 26, Mark 14, Luke 22 and John 13-19",
"The first three Gospels say Jesus ate the Passover with His disciples. John seems to say the Passover had not yet been eaten when Jesus stood before Pilate. This is the best-known date puzzle in the Gospels.",
the("<h4>Matthew 26:17-20</h4>" + run("Matthew", 26, 17, 20) + "<h4>Mark 14:12 and 14:16-17</h4>" + q("Mark 14:12") + run("Mark", 14, 16, 17) + "<h4>Luke 22:7-8 and 22:13-16</h4>" + run("Luke", 22, 7, 8) + run("Luke", 22, 13, 16) + "<h4>John 13:1, 18:28, 19:14 and 19:31</h4>" + each(["John 13:1", "John 18:28", "John 19:14", "John 19:31"])) +
stands([
"Matthew, Mark and Luke all say the disciples prepared \"the Passover\" and that Jesus ate it with them, on the first day of Unleavened Bread (Matthew 26:17, Mark 14:12, Luke 22:7).",
"Mark and Luke add \"when the Passover lamb was to be sacrificed\" (Mark 14:12, Luke 22:7). That points to the afternoon of the day on which the Passover meal was eaten that evening.",
"Luke 22:15 has Jesus say, \"I have eagerly desired to eat this Passover with you before My suffering.\"",
"John 13:1 says \"just before the Passover Feast\" when the supper starts.",
"In John 18:28, the leaders will not enter Pilate's headquarters, so they can eat the Passover, and it is already early morning.",
"John 19:14 calls it \"the day of Preparation for the Passover,\" and 19:31 says the next day was a \"High Sabbath.\"",
"John does not tell of the bread and the cup at the supper. He tells of the feet washing instead (13:1-20).",
]) +
trans("<b>\"Preparation\"</b> (<i>paraskeuē</i>) was the ordinary word for Friday, the day to prepare for the Sabbath. If John 19:14 means \"Friday of Passover week,\" it need not mean \"the day before the Passover meal.\" <b>\"Passover\"</b> (<i>pascha</i>) can mean the lamb, the meal, or the whole feast week. John 18:28's \"eat the Passover\" could mean the evening meal, or the other festival meals of that week.") +
views("How do these fit?", [
view("Jesus ate the Passover; John's words mean something else", "\"Preparation of the Passover\" means Friday of Passover week, and \"eat the Passover\" in 18:28 refers to the later festival meals. Everything then agrees: Thursday evening the Passover meal; Friday the crucifixion.", "The ordinary meaning of <i>paraskeuē</i> as Friday; the broad use of <i>pascha</i> for the feast"),
view("Different calendars", "Jesus and His disciples kept the Passover on one day, and the temple leaders on the next. Jews in the first century may not all have used the same reckoning, and Galilee and Judea may have counted differently.", "Some evidence for more than one calendar in use at that time; the leaders' timing in John 18:28"),
view("Not a Passover meal", "The supper was a meal the evening before, and Jesus died at the hour the Passover lambs were being slain on Friday afternoon. That fits John's picture of Jesus as the Lamb.", "John 13:1, 18:28, 19:14"),
view("The accounts conflict", "Some scholars hold that the Gospels do give different dates, and that John changed the date for his own theological reasons.", "The plain reading of John 18:28 and 19:14"),
]) +
fair("All four are attempted and none is certain. Those who hold the Gospels are fully reliable lean on the first two, and the first is the most common. Note that all four Gospels agree on the crucial parts: a final meal, a betrayal, a death on a Friday, and the resurrection on the first day of the week.") +
discuss([
"If the first view is right, why does John use \"Passover\" differently from the other three?",
"Does it matter whether the Last Supper was a Passover meal? What does the bread and cup mean either way?",
"If a question has several possible answers, how should a teacher present it?",
]),
[("o-length", "How long was the ministry?"), ("o-cross", "Words from the cross"), ("o-predict", "Peter's denial foretold")])

# ------------------------------------------------------------------ O-PREDICT
add("o-predict", "Peter's denial foretold", "Matthew 26, Mark 14, Luke 22 and John 13",
"All four have Jesus predict Peter's denial. Matthew and Mark place it on the walk to the Mount of Olives; Luke and John place it at the table.",
the("<h4>Matthew 26:30-31</h4>" + run("Matthew", 26, 30, 31) + "<h4>Luke 22:31-34</h4>" + run("Luke", 22, 31, 34) + "<h4>John 13:36-38</h4>" + run("John", 13, 36, 38)) +
stands([
"In Matthew 26:30-31, the prediction comes after they sing a hymn and leave for the Mount of Olives.",
"In Luke 22:31-34 and John 13:36-38, it comes while they are still in the room.",
"Only Luke has \"Satan has asked to sift each of you like wheat\" and \"I have prayed for you\" (22:31-32).",
"John's version is a conversation about where Jesus is going, and Peter's claim that he will lay down his life (13:36-37).",
"John has \"before the rooster crows\" (13:38), and Luke has \"the rooster will not crow today\" (22:34). Mark's version, with two crows, is on the denials page.",
]) +
views("Once or twice?", [
view("Said twice", "Jesus warned Peter in the room, and then again on the road. Peter's boasting would have been repeated.", "The different settings and the different wording"),
view("Said once, placed differently", "The writers recalled the content, and what mattered was the warning, not the room.", "The shared core: you will deny Me three times before the rooster crows"),
]) +
fair("Either reading allows all four accounts to be accurate. The prediction is the same in each Gospel; the difference is where each writer puts it.") +
discuss([
"If Jesus said it twice, what does that say about how well He knew Peter?",
"Why does Luke alone record that Jesus prayed for Peter?",
]),
[("o-denials", "Peter's denials"), ("o-supper", "The day of the Last Supper"), ("order", "All order differences")])

# ------------------------------------------------------------------ O-DENIALS
add("o-denials", "Peter's denials", "Matthew 26, Mark 14, Luke 22 and John 18",
"All four have three denials and a rooster; they differ in who asks, where, and how many times the rooster crows.",
the("<h4>Matthew 26:69-75</h4>" + run("Matthew", 26, 69, 75) + "<h4>Mark 14:66-72</h4>" + run("Mark", 14, 66, 72) + "<h4>Luke 22:56-62</h4>" + run("Luke", 22, 56, 62) + "<h4>John 18:25-27</h4>" + run("John", 18, 25, 27)) +
"""<h3>Side by side</h3>
<table><tr><th></th><th>Matthew</th><th>Mark</th><th>Luke</th><th>John</th></tr>
<tr><td>First</td><td>A servant girl</td><td>A servant girl of the high priest</td><td>A servant girl</td><td>The doorkeeper girl (18:17, not quoted here)</td></tr>
<tr><td>Second</td><td>Another servant girl</td><td>The servant girl again</td><td>\"Someone else\" (a man)</td><td>Those at the fire (18:25)</td></tr>
<tr><td>Third</td><td>Those standing near</td><td>Those standing near</td><td>\"Another man,\" an hour later</td><td>A relative of the man whose ear Peter cut off (18:26)</td></tr>
<tr><td>Rooster</td><td>Once, after the third</td><td>After the first, and after the third</td><td>Once, after the third</td><td>Once, after the third</td></tr>
<tr><td>Jesus looks at him</td><td>—</td><td>—</td><td>Yes (22:61)</td><td>—</td></tr></table>""" +
stands([
"Matthew has the second accuser as another servant girl (26:71); Mark has the same servant girl (14:69); Luke has a man (22:58). That is a plain difference of detail.",
"Only Mark has two crowings, which fits his earlier \"twice\" in the prediction (14:72).",
"Only Luke says \"the Lord turned and looked at Peter\" (22:61).",
"Only John names the third accuser as a relative of the man whose ear Peter had cut off (18:26), tying back to the arrest.",
"All four agree on the core: three times Peter said he did not know Him, a rooster crowed, and Peter wept (not in John).",
]) +
trans("<b>\"Denied\"</b> (<i>arneomai</i>) means to disown or refuse to acknowledge, and is used in all four. <b>\"Wept bitterly\"</b> (Matthew 26:75, Luke 22:62) is the same words; Mark has \"broke down and wept.\"") +
views("How do the differences fit?", [
view("Many accusers, grouped into three moments", "Several people spoke to Peter over the night. Each writer reports the three most telling moments or one accuser per moment, and they name different people.", "John 18:25's plural \"they\" and Mark 14:70's \"those standing nearby\""),
view("Honest differences in a shared story", "Writers shaped small details and told from different sources, with no effect on the point.", "The agreement on all that matters: three denials, a rooster, a broken man"),
]) +
fair("Both fit all four accounts. The differences are in names and details, not in any central claim.") +
discuss([
"Why might Luke alone note that Jesus looked at Peter?",
"What does Peter's repeated denial teach about courage and failure?",
"How do these details compare to what you would expect from four honest witnesses?",
]),
[("o-predict", "The prediction"), ("o-confess", "Peter's confession"), ("o-tomb", "The empty tomb")])

# ------------------------------------------------------------------ O-CONFESS
add("o-confess", "Peter's confession", "Matthew 16, Mark 8, Luke 9 and John 6",
"All three Synoptics have Peter name Jesus as the Christ. Only Matthew has Jesus' reply about the rock and the keys.",
the("<h4>Matthew 16:13-20</h4>" + run("Matthew", 16, 13, 20) + "<h4>Mark 8:27-30</h4>" + run("Mark", 8, 27, 30) + "<h4>Luke 9:18-21</h4>" + run("Luke", 9, 18, 21) + "<h4>John 6:67-69</h4>" + run("John", 6, 67, 69)) +
"""<h3>What Peter says</h3>
<table><tr><th>Matthew</th><th>Mark</th><th>Luke</th><th>John 6</th></tr>
<tr><td>\"You are the Christ, the Son of the living God.\"</td><td>\"You are the Christ.\"</td><td>\"The Christ of God.\"</td><td>\"You are the Holy One of God.\"</td></tr></table>""" +
stands([
"Mark and Luke have Peter's answer in a few words, and then a command to tell no one. Matthew adds \"the Son of the living God\" and a long reply from Jesus (16:17-19).",
"Luke has the question come while Jesus is praying in private (9:18).",
"Only Matthew has \"on this rock I will build My church\" (16:18) and \"the keys of the kingdom\" (16:19).",
"John's confession is different in setting and words: it follows the Bread of Life teaching, when many leave, and Peter says \"Lord, to whom would we go?\" (6:67-69).",
"All three Synoptics follow it with a command not to tell (Matthew 16:20, Mark 8:30, Luke 9:21).",
]) +
trans("<b>\"Peter ... rock\"</b> (Matthew 16:18) is <i>Petros ... petra</i> in Greek: \"You are Petros, and on this petra I will build.\" The two Greek words are related but not identical (one masculine, one feminine). Jesus presumably spoke Aramaic, where the same word, <i>Kepha</i>, would be used twice, as John 1:42 shows with \"Cephas.\" Which way that points is the whole debate.") +
views("What is the \"rock\"?", [
view("Peter himself", "Jesus makes a wordplay on Peter's name, so the rock is Peter. Catholics hold this as the basis for Peter's leadership, and some Protestants agree Peter is the rock while seeing no succession.", "The Aramaic wordplay and the direct address \"you are Peter\""),
view("Peter's confession", "The rock is what Peter just said, that Jesus is the Christ, the Son of the living God, because that is the foundation of the church.", "The shift from \"Petros\" to \"petra\" in the Greek, and the fact that verse 17 is about the revelation of the confession"),
view("Christ Himself", "The church is built on Christ as the foundation, with Peter as a stone built on Him.", "The way other New Testament passages speak of Christ as the foundation or cornerstone"),
]) +
fair("These are the three main readings and each has been held by serious Christians. The text is in Matthew alone, which is itself a reason many care about how to read it.") +
discuss([
"Why might Mark and Luke leave out Jesus' reply to Peter?",
"What difference does it make if the rock is Peter, the confession, or Christ?",
"How is John 6:68's \"to whom would we go\" similar to and different from the Caesarea Philippi confession?",
]),
[("o-call", "The first disciples"), ("u-matthew", "Only in Matthew"), ("o-denials", "Peter's denials")])

# ------------------------------------------------------------------ O-JERICHO etc: short pages
add("o-jericho", "The blind men at Jericho", "Matthew 20, Mark 10 and Luke 18",
"Three Gospels tell the healing at Jericho. Matthew has two men, Mark names one (Bartimaeus), and Luke places it as Jesus draws near.",
the("<h4>Matthew 20:29-34</h4>" + run("Matthew", 20, 29, 34) + "<h4>Mark 10:46-52</h4>" + run("Mark", 10, 46, 52) + "<h4>Luke 18:35-43</h4>" + run("Luke", 18, 35, 43)) +
"""<table><tr><th></th><th>Matthew 20:29-34</th><th>Mark 10:46-52</th><th>Luke 18:35-43</th></tr>
<tr><td>How many</td><td>Two</td><td>One, named Bartimaeus</td><td>One</td></tr>
<tr><td>When</td><td>As they leave Jericho</td><td>As they leave Jericho</td><td>As Jesus draws near to Jericho</td></tr></table>""" +
stands([
"All three have a cry of \"Son of David, have mercy,\" a crowd that tries to silence the men, and the same question from Jesus: \"What do You want Me to do for you?\"",
"Only Mark names the man and his father, and has the cloak thrown off (10:46, 50).",
"Matthew says Jesus touched their eyes (20:34); Mark and Luke say \"your faith has healed you\" (10:52, 18:42).",
]) +
views("How do these fit?", [
view("Two men, and the others tell about the better known one", "Matthew gives both. Mark and Luke tell about the one who spoke, or whose name was remembered. A count of two and a report of one do not conflict.", "That Mark names Bartimaeus, which suggests he was known to the early church"),
view("Two events, or a real difference", "Luke has the man near Jericho on the way in, and Matthew and Mark have the healing on the way out. Some think there were two healings; others leave the difference open.", "The wording \"drew near\" in Luke 18:35 against \"leaving\" in Matthew 20:29 and Mark 10:46"),
]) +
fair("Many readers see no conflict. A few see tension. It is the kind of small-detail difference that runs through the Gospels, and the main point is the same in all three: a blind man, or two, asks for mercy and receives his sight.") +
discuss(["Does a difference in a detail like this trouble you? Why or why not?", "Why might Mark name the man when Matthew and Luke do not?"]),
[("order", "All order differences"), ("why", "Why they differ")])

# ------------------------------------------------------------------ O-ARREST
add("o-arrest", "John's arrest and Jesus' baptism", "Luke 3, Matthew 14, Mark 6 and John 3",
"Luke tells of John the Baptist's arrest just before Jesus is baptized; Matthew and Mark tell of it later, in a flashback; and John says John was still free in the early ministry.",
the("<h4>Luke 3:19-21</h4>" + run("Luke", 3, 19, 21) + "<h4>Matthew 14:3-4</h4>" + run("Matthew", 14, 3, 4) + "<h4>Mark 6:17-18</h4>" + run("Mark", 6, 17, 18) + "<h4>John 3:22-24</h4>" + run("John", 3, 22, 24)) +
stands([
"Luke finishes John's story first (3:19-20), then says \"When all the people were being baptized, Jesus was baptized too\" (3:21).",
"Read as a strict sequence, that puts John in prison before Jesus' baptism.",
"Matthew and Mark tell of the arrest as a flashback inside the story of Herod and John's death (Matthew 14:3-4, Mark 6:17-18).",
"John 3:22-24 has Jesus baptizing in Judea while John is still baptizing and \"had not yet been thrown into prison.\"",
]) +
views("Out of order?", [
view("Luke tidied the story", "Luke finishes the Baptist's story before turning to Jesus, a literary choice. He does not say Jesus was baptized after the arrest, and his words \"when all the people were being baptized\" leave room for the baptism to have happened earlier.", "Luke's phrasing, and John 3:24, which says John had not yet been imprisoned during Jesus' early ministry"),
view("A strict sequence", "John was imprisoned before Jesus' baptism, as Luke has it.", "The plain order of Luke 3:19-21"),
]) +
fair("Most readers take Luke as grouping by subject, and note that John 3:24 would be hard to fit with a strict sequence. Nothing else turns on the point.") +
discuss(["Is it surprising that a writer would finish one person's story before beginning another's?", "What does John 3:24 tell us about the order of events early in the ministry?"]),
[("order", "All order differences"), ("o-tempt", "The temptations")])

# ------------------------------------------------------------------ O-TOMB
add("o-tomb", "The empty tomb", "Matthew 28, Mark 16, Luke 24 and John 20",
"All four agree that women went to the tomb early on the first day, found the stone moved and the body gone. They differ on who went, who they saw, and what was said.",
the("<h4>Matthew 28:1-10</h4>" + run("Matthew", 28, 1, 10) + "<h4>Mark 16:1-8</h4>" + run("Mark", 16, 1, 8) + "<h4>Luke 24:1-12</h4>" + run("Luke", 24, 1, 12) + "<h4>John 20:1-10</h4>" + run("John", 20, 1, 10) + "<h4>John 20:11-12 and 14-18</h4>" + run("John", 20, 11, 12) + each(["John 20:14", "John 20:16", "John 20:17", "John 20:18"])) +
"""<h3>Side by side</h3>
<table><tr><th></th><th>Matthew</th><th>Mark</th><th>Luke</th><th>John</th></tr>
<tr><td>Who goes</td><td>Mary Magdalene and the other Mary</td><td>Mary Magdalene, Mary the mother of James, Salome</td><td>Women, named later (24:10): Mary Magdalene, Joanna, Mary the mother of James, and others</td><td>Mary Magdalene (\"we\" in 20:2)</td></tr>
<tr><td>Time</td><td>Dawn</td><td>Very early, just after sunrise</td><td>Very early</td><td>Still dark</td></tr>
<tr><td>The stone</td><td>Rolled by an angel while they watch</td><td>Already rolled away</td><td>Already rolled away</td><td>Already removed</td></tr>
<tr><td>Who they see</td><td>An angel, outside, on the stone</td><td>A young man in white, inside</td><td>Two men in radiant clothes</td><td>(Later) two angels, inside; then Jesus</td></tr>
<tr><td>Message</td><td>Go tell the disciples; Galilee</td><td>Tell the disciples and Peter; Galilee</td><td>Remember what He said in Galilee</td><td>(To Mary) tell My brothers</td></tr>
<tr><td>Women's response</td><td>Run, with fear and joy; Jesus meets them</td><td>Flee; say nothing to anyone (16:8)</td><td>Tell the eleven; not believed</td><td>Mary tells the disciples</td></tr></table>""" +
stands([
"Core agreement: it was the first day of the week, very early; women were there; the stone was moved; the tomb was empty; and the women were told, or shown, that Jesus was alive.",
"Matthew has an earthquake, an angel and guards who become like dead men (28:2-4). Only Matthew has the guard, in 27:62-66 and 28:11-15.",
"Mark, in the shorter ending, ends on a note of fear: \"they did not say a word to anyone\" (16:8).",
"Luke has \"two men\" (24:4) and Peter running to the tomb (24:12). John has Peter and \"the other disciple\" running (20:3-10), and then Mary alone at the tomb (20:11-18).",
"The first person to see the risen Jesus is a woman in Matthew (28:9) and John (20:14-18), and the first appearance in Mark's longer ending is to Mary Magdalene (16:9).",
]) +
trans("<b>\"Young man\"</b> (Mark 16:5, <i>neaniskos</i>), <b>\"two men\"</b> (Luke 24:4, <i>andres</i>), <b>\"angel of the Lord\"</b> (Matthew 28:2) and <b>\"two angels\"</b> (John 20:12) are all used for the heavenly messengers at the tomb,. The difference is in the vocabulary, not necessarily in who they were.") +
views("How do the different details fit?", [
view("Several women, several moments", "More than one group of women, and more than one visit, with each writer following the part he knew. Mary Magdalene was in every group.", "The varying names and John's \"we do not know\" in 20:2, which implies other women"),
view("One core, details varied in telling", "The agreement on the vital points, and variety of detail in the rest, is what independent eyewitness accounts look like.", "The extensive agreement on the main events"),
view("Real tension", "Some scholars read the differences (number of angels, the stone, who went) as signs the accounts developed in the telling.", "The differences in the accounts themselves"),
]) +
fair("Almost every reader agrees on the core. How to harmonize the rest is debated. Those who treat the Gospels as fully reliable usually take the first view; others take the third. The first fits the text without strain, and none of the views removes the central claim.") +
discuss([
"Why would all four Gospels record that women were first at the tomb?",
"If you were writing from your own memory of a chaotic morning, how would your account differ from someone else's?",
"What does Mark 16:8 do to the reader?",
]),
[("o-endings", "How each Gospel ends"), ("o-denials", "Peter's denials"), ("o-cross", "Words from the cross")])

# ------------------------------------------------------------------ O-CROSS
add("o-cross", "Words from the cross", "All four Gospels",
"Seven sayings are traditionally counted from the cross. No Gospel has them all; each has its own.",
the("<h4>Matthew and Mark</h4>" + each(["Matthew 27:46", "Mark 15:34"]) + "<h4>Luke</h4>" + each(["Luke 23:34", "Luke 23:43", "Luke 23:46"]) + "<h4>John</h4>" + each(["John 19:26", "John 19:27", "John 19:28", "John 19:30"])) +
"""<h3>Who records which</h3>
<table><tr><th>Saying</th><th>Matthew</th><th>Mark</th><th>Luke</th><th>John</th></tr>
<tr><td>\"Father, forgive them\"</td><td>—</td><td>—</td><td>23:34</td><td>—</td></tr>
<tr><td>\"Today you will be with Me in Paradise\"</td><td>—</td><td>—</td><td>23:43</td><td>—</td></tr>
<tr><td>\"Woman, here is your son\"</td><td>—</td><td>—</td><td>—</td><td>19:26-27</td></tr>
<tr><td>\"My God, why have You forsaken Me?\"</td><td>27:46</td><td>15:34</td><td>—</td><td>—</td></tr>
<tr><td>\"I am thirsty\"</td><td>—</td><td>—</td><td>—</td><td>19:28</td></tr>
<tr><td>\"It is finished\"</td><td>—</td><td>—</td><td>—</td><td>19:30</td></tr>
<tr><td>\"Into Your hands I commit My Spirit\"</td><td>—</td><td>—</td><td>23:46</td><td>—</td></tr></table>""" +
stands([
"Matthew and Mark share only one saying, the cry of abandonment, and it is the only one in two Gospels.",
"Luke gives three, all of prayer and mercy; John gives three, all of care and completion.",
"Each Gospel's selection fits its portrait: Luke's mercy, John's \"It is finished,\" the raw cry in the two shortest.",
"Matthew and Mark give the Aramaic or Hebrew (\"Eli, Eli\" and \"Eloi, Eloi\") and then the translation.",
"John, the only Gospel that tells of Jesus' mother and the beloved disciple at the cross, has Him provide for her (19:26-27).",
]) +
trans("<b>\"Eli, Eli\"</b> in Matthew is Hebrew, <b>\"Eloi, Eloi\"</b> in Mark is Aramaic. Both then translate: \"My God, My God, why have You forsaken Me?\" <b>\"It is finished\"</b> (John 19:30) is the one Greek word <i>tetelestai</i>, \"it has been completed,\" and is a word also found on ancient receipts. <b>Luke 23:34</b> is footnoted or bracketed in many Bibles because some early manuscripts leave it out; many scholars still accept it.") +
fair("These sayings do not conflict. Each Gospel records a part of what was said, and no one claims a complete list. The only real question is the selection, and it tells us what each writer chose to stress.") +
discuss([
"Why might Matthew and Mark record only the cry of abandonment?",
"Which saying do you find hardest? Which most comforting?",
"If each Gospel gives a different set, what do we lose by reading only one?",
]),
[("o-endings", "How each Gospel ends"), ("o-supper", "The day of the Last Supper"), ("four", "In all four")])

# ------------------------------------------------------------------ O-ENDINGS
add("o-endings", "How each Gospel ends", "Matthew 28, Mark 16, Luke 24 and John 20-21",
"Each Gospel ends differently. Mark's ending has been the most debated of all.",
the("<h4>Matthew 28:16-20</h4>" + run("Matthew", 28, 16, 20) + "<h4>Mark 16:8-9, 14-15</h4>" + each(["Mark 16:8", "Mark 16:9", "Mark 16:14", "Mark 16:15"]) + "<h4>John 20:30-31 and 21:1-3</h4>" + run("John", 20, 30, 31) + run("John", 21, 1, 3)) +
"""<h3>The four endings</h3>
<table><tr><th>Matthew</th><th>Mark</th><th>Luke</th><th>John</th></tr>
<tr><td>A mountain in Galilee: \"All authority... go and make disciples\" (28:16-20)</td><td>Ends at 16:8, or continues to 16:20</td><td>Appearances in and near Jerusalem, then the ascension (24:36-53)</td><td>A purpose statement (20:30-31), then a further chapter by the Sea of Tiberias (21)</td></tr></table>""" +
stands([
"Matthew ends in Galilee; Luke ends in Jerusalem and nearby. They place the last appearances in different regions.",
"Mark 16:8 is the last verse in the oldest manuscripts, such as Sinaiticus and Vaticanus. Many Bibles set verses 9-20 apart in brackets or a note.",
"The longer ending (16:9-20) has appearances that sound like those in the other Gospels, and a commission to \"go into all the world\" (16:15).",
"John 20:30-31 reads like a closing statement, and then chapter 21 follows. Many readers treat chapter 21 as a second ending or an added epilogue.",
"Matthew's commission includes baptism in the name of \"the Father, and of the Son, and of the Holy Spirit\" (28:19).",
]) +
trans("<b>Mark 16:9-20</b> is called the \"longer ending.\" Some manuscripts have a \"shorter ending\" instead, and a few have both. Because the oldest manuscripts stop at 16:8, many translations bracket or footnote the rest.") +
views("What do we do with Mark's ending?", [
view("Mark ended at 16:8", "The abrupt ending is deliberate and powerful: it leaves the reader with the empty tomb and fear, and the call to respond.", "The oldest manuscripts and the unusual vocabulary of 16:9-20"),
view("Mark originally had more, now lost", "A longer ending existed and was lost early; 16:9-20 or the shorter ending fills the gap.", "The unusual idea that a Gospel would end on \"for they were afraid\""),
view("16:9-20 is original", "A minority view, which holds that the later manuscripts preserve the true text.", "The use of the longer ending by some early church fathers"),
]) +
fair("Most modern translators and scholars hold the first or second view. Readers also differ on how much weight to give any teaching that appears only in 16:9-20, a question this study leaves open.") +
discuss([
"Why might Mark have wanted to end with fear and silence?",
"How should a church handle a passage it is not sure is original?",
"What does John's 20:30-31 tell us about how he thinks of the rest of his book?",
]),
[("o-tomb", "The empty tomb"), ("o-cross", "Words from the cross"), ("portraits", "Four portraits")])

# ------------------------------------------------------------------ O-LENGTH
add("o-length", "How long was the ministry?", "John 2, 6, 11 and 12",
"John names three Passovers during Jesus' ministry; Matthew, Mark and Luke name only the last one. That is the main reason people say the ministry was about three years.",
the("<h4>The three Passovers in John</h4>" + each(["John 2:13", "John 6:4", "John 11:55", "John 12:1"]) + "<h4>Other feasts in John</h4>" + each(["John 5:1", "John 7:2", "John 10:22"]) + "<h4>Spring grass at the feeding of the five thousand (Mark)</h4>" + q("Mark 6:39")) +
stands([
"John 2:13 names a Passover at the beginning. John 6:4 names another, around the feeding of the five thousand. John 11:55 names the last.",
"John also mentions an unnamed feast in 5:1, the Feast of Tabernacles in 7:2 and the Feast of Dedication in 10:22. Those fall between the Passovers.",
"The first three Gospels name only the final Passover. They do not say that the ministry was short, but their story reads as if it moved from Galilee to Jerusalem in one pass.",
"The usual conclusion is a ministry of about three years, if the unnamed feast in John 5 is a Passover, or about two and a half years if not.",
"Mark 6:39 has the five thousand sitting on \"the green grass,\" which fits a spring season and agrees with the Passover in John 6:4.",
]) +
trans("<b>\"Passover\"</b> (<i>pascha</i>) in John 2:13, 6:4 and 11:55 is the same word in each case and always the festival. <b>\"The Jewish\"</b> in \"the Jewish Passover\" (John 2:13, 11:55) is John's way of marking the feast for readers who are not Jews.") +
views("Is it one year or three?", [
view("About three years", "John's three named Passovers are taken at face value, and the others' silence is simply that: silence.", "John 2:13, 6:4 and 11:55"),
view("A shorter ministry", "Matthew, Mark and Luke show one Passover, so the ministry was shorter, and John's chronology is arranged for a purpose.", "The shape of the first three Gospels"),
]) +
fair("The three-year view is by far the most common, and it solves the temple question in one way: it makes room for an early cleansing in John 2 and a later one in the final week.") +
discuss([
"Why would John mention the festivals so often?",
"If the Synoptics only name one Passover, what are the odds that the ministry was one year?",
]),
[("o-temple", "Cleansing the temple"), ("o-supper", "The day of the Last Supper")])

# ------------------------------------------------------------------ UNIQUE PAGES
def ulist(g):
    return "<ul>" + "".join(f"<li>{e[0]} <span style=\"color:var(--muted)\">({[e[1],e[2],e[3],e[4]][['Matthew','Mark','Luke','John'].index(g)]})</span></li>" for e in ONLY[g]) + "</ul>"

add("u-matthew", "Only in Matthew", f"{len(ONLY['Matthew'])} events",
"What Matthew alone tells us.",
f"<p>These events are told in Matthew and nowhere else among the four Gospels.</p>{ulist('Matthew')}" +
the("<h4>Judas' end</h4>" + run("Matthew", 27, 3, 5) + "<h4>The guard at the tomb</h4>" + run("Matthew", 27, 62, 66)) +
stands([
"Matthew alone has the wise men, the flight to Egypt and Herod's killing of the boys. Many readers link these to Moses and Israel's own journey out of Egypt.",
"Matthew alone tells of Judas's remorse and death (27:3-5). The book of Acts tells of Judas's end in a different way, which is a separate topic.",
"Matthew alone has the tomb guard and the report that the leaders bribed them (27:62-66; 28:11-15).",
"Matthew ends with the commission on a Galilean mountain (28:16-20).",
"Matthew has long blocks of teaching, and several of his parables are in no other Gospel: the ten virgins, the talents, the sheep and the goats (chapter 25).",
]) +
discuss([
"Why would Matthew include the guard at the tomb?",
"What do the wise men and the flight to Egypt show about Matthew's concerns?",
]),
[("u-mark", "Only in Mark"), ("u-luke", "Only in Luke"), ("one", "In one only")])

add("u-mark", "Only in Mark", f"{len(ONLY['Mark'])} events",
"What Mark alone tells us. Mark is the shortest Gospel and has little unique material, but what it has is vivid.",
f"<p>These events are in Mark and no other Gospel.</p>{ulist('Mark')}" +
the("<h4>The seed that grows by itself</h4>" + run("Mark", 4, 26, 29) + "<h4>The young man who ran away</h4>" + run("Mark", 14, 51, 52) + "<h4>The deaf man</h4>" + run("Mark", 7, 31, 37) + "<h4>The blind man at Bethsaida</h4>" + run("Mark", 8, 22, 26)) +
stands([
"Mark's own material is small. Almost everything in Mark is also in Matthew or Luke.",
"The parable of the growing seed (4:26-29) is the only parable that is wholly Mark's.",
"The young man in the linen cloth (14:51-52) is named nowhere. Some think Mark is describing himself, but the text does not say.",
"Two healings, the deaf man (7:31-37) and the blind man at Bethsaida (8:22-26), are in Mark alone. Both involve touch, and in the second the healing comes in two stages (8:24-25).",
]) +
discuss(["Why might the story of the young man be included?", "What does the growing seed teach that other parables do not?"]),
[("u-matthew", "Only in Matthew"), ("u-luke", "Only in Luke"), ("one", "In one only")])

add("u-luke", "Only in Luke", f"{len(ONLY['Luke'])} events",
"What Luke alone tells us. It is the largest block of unique material in the Synoptics.",
f"<p>These events are told in Luke and in no other Gospel.</p>{ulist('Luke')}" +
the("<h4>The Good Samaritan</h4>" + run("Luke", 10, 30, 35)) +
stands([
"Luke alone has the birth stories of John and of Jesus from Mary's side: Gabriel's visits, the shepherds, the presentation and the boy in the temple.",
"Luke alone has many of the best-known parables: the Good Samaritan, the prodigal son, the rich man and Lazarus.",
"Luke alone has Jesus' prayer for His executioners (23:34) and the promise to the thief (23:43).",
"Luke has more about women and about the poor, outsiders and sinners than any other Gospel.",
"Luke has the Emmaus road (24:13-35).",
]) +
discuss(["Why might Luke have included so many stories about outsiders?", "Which of Luke's unique stories do you think would be most missed if it were lost?"]),
[("u-matthew", "Only in Matthew"), ("u-john", "Only in John"), ("one", "In one only")])

add("u-john", "Only in John", f"{len(ONLY['John'])} events",
"What John alone tells us. John has the most unique material of the four.",
f"<p>These events are told in John and nowhere else.</p>{ulist('John')}" +
the("<h4>Lazarus</h4>" + run("John", 11, 43, 44) + "<h4>Washing the disciples' feet</h4>" + run("John", 13, 3, 5)) +
stands([
"Most of John does not overlap with the other three, including the wedding at Cana, Nicodemus, the woman of Samaria and the raising of Lazarus.",
"John has the long Upper Room teaching (chapters 14-17) and Jesus' prayer for His own (17).",
"John reports several trips to Jerusalem, and the Synoptics report only one.",
"John does not report the bread and the cup at the supper, but has the foot washing.",
"John does not tell of Jesus' baptism directly, the temptation, the transfiguration or Gethsemane's prayer in the same form, though he refers to some of them.",
]) +
discuss(["Which of John's unique stories is the most important to the story of Jesus?", "Why might John have left out the bread and the cup?"]),
[("u-luke", "Only in Luke"), ("o-length", "How long was the ministry?"), ("one", "In one only")])

# ------------------------------------------------------------------ SOURCES
add("sources", "Sources and limits", "Notes",
"Where the event list came from, and how far to trust the numbers.",
"""<h3>Sources</h3>
<ul>
<li>The event list and references were built from the Gospel Parallels table at <a href="https://bible-researcher.com/parallels.html">bible-researcher.com</a>, an Aland-style synopsis, and trimmed and regrouped into the {total} events used here.</li>
<li>Verse text is the Berean Standard Bible (BSB), taken from the bible tool, and every verse quoted in this study was checked against it.</li>
<li>The traditional \"four portraits\" summary is a long-standing teaching tradition, not a claim the Gospels make about themselves.</li>
</ul>
<h3>Limits</h3>
<ul>
<li>Where one story ends and the next begins is a judgment, so a different list could give slightly different counts. Treat the counts as a guide.</li>
<li>Parenthesized references are not counted as that Gospel telling the story.</li>
<li>Where an order question is open, this study says so and gives more than one reading.</li>
<li>Pages marked with a note that verses are not quoted refer to passages that the study does not quote, so a reader should look them up.</li>
</ul>""".replace("{total}", str(TOTAL)),
[("home", "Back to the start")])
