import json,re,os
def I(q,ans,why,opts=None):
 d={"q":q,"ans":ans if isinstance(ans,list) else [ans],"why":why}
 if opts:d["opts"]=opts
 return d
tasks=[
{"id":"A","type":"passage","start":1,"mark":1,"title":"Write one word in each gap","marks":"(1 mark per answer)",
"passage":"<h4>THE OLD HARBOUR TOWN</h4><p>What (1) {0} the name of our old harbour town bring to mind? Most visitors, if they answer (2) {1} the top of their heads, associate (3) {2} on holiday here with grey skies, empty piers and guesthouses that have seen better days. Nowadays, when travellers prefer to go abroad to (4) {3} the sights, small coastal towns like ours (5) {4} suffering from an image problem. At last, however, local hotels (6) {5} decided to smarten themselves up, hoping that a (7) {6} of direction will tempt people back. It will take a lot of persuading, but those who (8) {7} come will discover that the town today differs quite a bit (9) {8} the sleepy place in old postcards.</p><p>After years of being left behind, the town has to work hard to catch (10) {9} with fashionable resorts overseas, and that is exactly what it (11) {10} doing. It is the first time so much (12) {11} happened here in such a short period. A large marina and a covered market, (13) {12} that visitors no longer need to worry about wet weather. And the plan appears (14) {13} be working. As holidaymakers begin to make (15) {14} the harbour lights once more, the old town seems to have a bright future ahead.</p>",
"items":[
 I("1","does","What <b>does</b> ... bring to mind? — present simple, trợ động từ does."),
 I("2","off","<b>off</b> the top of your head = nghĩ ngay, chưa kiểm tra."),
 I("3","going","associate <b>going</b> on holiday with... — associate + V-ing."),
 I("4","see","<b>see</b> the sights = tham quan các điểm nổi tiếng."),
 I("5","are","towns <b>are</b> suffering — present continuous, tình trạng hiện tại."),
 I("6","have","hotels <b>have</b> decided — present perfect, quyết định vừa đưa ra."),
 I("7","change","a <b>change</b> of direction = thay đổi hướng đi."),
 I("8","do","those who <b>do</b> come — do nhấn mạnh."),
 I("9","from","differ <b>from</b> = khác với."),
 I("10","up","catch <b>up</b> with = đuổi kịp."),
 I("11","is","that is what it <b>is</b> doing — present continuous."),
 I("12","has","so much <b>has</b> happened — present perfect sau the first time."),
 I("13","means","A marina and a market <b>means</b> that... — chủ ngữ coi như một dự án."),
 I("14","to","appears <b>to</b> be working — appear to do."),
 I("15","for","make <b>for</b> = đi về hướng.")]},
{"id":"B","type":"inline","start":16,"mark":1,"title":"Complete the sentences by changing the form of the word in capitals when this is necessary.","marks":"(1 mark per answer)","items":[
 I("My sister hopes to work as a travel ___ (PHOTOGRAPH) for a magazine.",["photographer"],"PHOTOGRAPH → <b>photographer</b> (người)."),
 I("Nobody knew which ___ (DIRECT) the footpath took, so we checked the signpost.",["direction"],"DIRECT → <b>direction</b> (hướng)."),
 I("Since my last visit, the village has changed so much that it is almost ___ (RECOGNISE).",["unrecognisable","unrecognizable"],"RECOGNISE → <b>unrecognisable</b> (không nhận ra được)."),
 I("At the bus station, I looked through the ___ (TIME) to find the next departure.",["timetable"],"TIME → <b>timetable</b> (thời gian biểu)."),
 I("He is studying ___ (TOUR) at college and wants to work for an airline.",["tourism"],"TOUR → <b>tourism</b> (ngành du lịch)."),
 I("As we reached the island village, the ___ (INHABIT) came down to the harbour to greet us.",["inhabitants"],"INHABIT → <b>inhabitants</b> (cư dân, số nhiều)."),
 I("The ___ (ARRIVE) of the evening ferry has been put back by forty minutes.",["arrival"],"ARRIVE → <b>arrival</b> (sự đến nơi).")]},
{"id":"C","type":"inline","start":23,"mark":2,"title":"Complete each second sentence using the word given, so that it has a similar meaning to the first sentence. Write between two and five words in each gap.","marks":"(2 marks per answer)","items":[
 I("As soon as we boarded the train, the guard asked us to get off again. &nbsp;<b>just</b><br>We ___ the train when the guard asked us to get off again.",["had just boarded","had just got on"],"had just + V3: vừa mới lên tàu thì..."),
 I("We arrived in Da Lat three days ago. &nbsp;<b>for</b><br>We ___ three days.",["have been in Da Lat for","have been here for"],"have been in + nơi + for + khoảng thời gian."),
 I("I have been to Hue once before. &nbsp;<b>second</b><br>This is the ___ Hue.",["second time I have been to","second time I've been to","second time I have visited"],"the second time + present perfect."),
 I("I find it hard to walk as fast as my brother on hiking trips. &nbsp;<b>up</b><br>I find it hard to ___ my brother on hiking trips.",["keep up with"],"keep up with = theo kịp."),
 I("Mai has always loved travelling and has been almost everywhere. &nbsp;<b>keen</b><br>Mai has always been very ___ and has been almost everywhere.",["keen on travelling","keen on traveling"],"be keen on doing = rất thích làm gì."),
 I("We cycled away as fast as we could, eager to start our trip. &nbsp;<b>full</b><br>We cycled away ___, eager to start our trip.",["at full speed"],"at full speed = hết tốc độ."),
 I("When the rain began, we headed towards the nearest café. &nbsp;<b>direction</b><br>When the rain began, we went ___ the nearest café.",["in the direction of"],"in the direction of = về hướng."),
 I("I'm sorry I didn't check the room before I paid for it. &nbsp;<b>regret</b><br>I ___ the room before I paid for it.",["regret not checking","regret not having checked"],"regret (not) doing = tiếc vì (không) đã làm.")]},
{"id":"D","type":"mcq","start":31,"mark":1,"title":"Choose the correct answer.","marks":"(1 mark per answer)","items":[
 I("Our neighbour ___ his motorbike every Sunday morning.","B","every Sunday → present simple: <b>washes</b>.",["is washing","washes","has washed","is wash"]),
 I("Last winter, I ___ to the lake almost every weekend.","A","Last winter → past simple: <b>went</b>.",["went","was going","have been","have been going"]),
 I("'Whose passport is this on the desk?'<br>'Oh, it ___ to me. Thank you.'","B","belong là stative verb → present simple <b>belongs</b>.",["is belonging","belongs","has belonged","belonged"]),
 I("'I'm exhausted after travelling all day.'<br>'I thought you ___ a bit quiet.'","D","thought + quá khứ: <b>seemed</b> (seem là stative).",["were seeming","have seemed","have been seeming","seemed"]),
 I("'You look deep in thought.'<br>'I ___ about our trip last year.'","D","think = đang suy nghĩ → <b>was just thinking</b>.",["just think","had just thought","am just think","was just thinking"]),
 I("'You went to Thailand, didn't you?'<br>'No, but I ___ to Laos, which is nearby.'","C","Nhấn mạnh việc đã làm trong quá khứ: <b>did go</b>.",["had gone","was gone","did go","was going"])]},
{"id":"E","type":"mcq","start":37,"mark":1,"title":"Choose the correct answer.","marks":"(1 mark per answer)","items":[
 I("Two travellers were stopped at the ___ today while trying to enter the country.","C","<b>border</b> = biên giới.",["line","equator","border","edge"]),
 I("There's a wonderful ___ from the top of the lighthouse!","A","<b>view</b> = tầm nhìn từ một nơi.",["view","sight","appearance","look"]),
 I("Once we reach the hotel, let's just ___ quickly and then explore the town.","C","<b>check in</b> = đăng ký nhận phòng.",["set down","make up","check in","turn up"]),
 I("I'm going to ask for directions because I think we've ___ our way.","D","lose your way → we've <b>lost</b> our way = lạc đường.",["missed","misplaced","mistaken","lost"]),
 I("We usually travel by train, even though the car ___ is much quicker.","B","car <b>journey</b> = hành trình bằng ô tô.",["travel","journey","trip","voyage"]),
 I("Passengers who need a vegetarian meal should tell the airline in ___.","B","in <b>advance</b> = trước.",["ahead","advance","front","forward"])]}]

theory="""<section class="theory"><div class="unithead"><span>Units 1 and 2</span><strong>Review 1</strong></div>
<p class="subtitle">● Present time (Unit 1) + Travel and transport (Unit 2) — Tổng điểm: 50</p>
<h3 class="pill">Unit 1 — Present time: nhắc lại nhanh</h3>
<table><tr><td><span class="en">present simple</span>: thói quen, sự thật, lịch trình • <span class="en">present continuous</span>: đang xảy ra, tình trạng tạm thời, thay đổi • <span class="en">present perfect simple</span>: kinh nghiệm, kết quả, <span class="en">the first/second time</span> • <span class="en">present perfect continuous</span>: nhấn mạnh quá trình/thời lượng • <span class="en">stative verbs</span>: belong, seem, know... không dùng tiếp diễn</td></tr>
<tr><td><span class="en">do/does/did + verb</span>: nhấn mạnh • <span class="en">think</span>: tin rằng (stative) / đang suy nghĩ (continuous) • <span class="en">have been in + nơi + for</span>: đã ở đâu bao lâu • <span class="en">had just done</span>: vừa mới làm xong</td></tr></table>
<h3 class="pill">Unit 2 — Travel and transport: từ vựng trọng tâm</h3>
<table><tr><td><span class="en">voyage</span>: đi biển dài • <span class="en">journey</span>: hành trình dài • <span class="en">trip</span>: chuyến đi có về • <span class="en">travel</span>: đi lại nói chung • <span class="en">excursion</span>: tham quan ngắn • <span class="en">view</span>: tầm nhìn • <span class="en">sight</span>: cảnh/điểm tham quan • <span class="en">border</span>: biên giới</td></tr>
<tr><td><span class="en">catch up with</span>: đuổi kịp • <span class="en">keep up with</span>: theo kịp • <span class="en">make for</span>: đi về hướng • <span class="en">check in</span>: đăng ký nhận phòng • <span class="en">lose your way</span>: lạc đường • <span class="en">in advance</span>: trước • <span class="en">see the sights</span>: tham quan • <span class="en">off the top of your head</span>: nghĩ ngay</td></tr>
<tr><td><span class="en">keen on doing</span>: rất thích làm • <span class="en">regret doing</span>: tiếc vì đã làm • <span class="en">differ from</span>: khác với • <span class="en">appear to be</span>: dường như • <span class="en">at full speed</span>: hết tốc độ • <span class="en">in the direction of</span>: về hướng</td></tr>
<tr><td><span class="en">photographer</span>: nhiếp ảnh gia • <span class="en">direction</span>: hướng • <span class="en">unrecognisable</span>: không nhận ra được • <span class="en">timetable</span>: thời gian biểu • <span class="en">tourism</span>: du lịch • <span class="en">inhabitant</span>: cư dân • <span class="en">arrival</span>: sự đến nơi</td></tr></table>
<p><b>Cách làm:</b> làm hết một task rồi mới bấm <b>Check Answer</b> ở cuối task để xem đáp án và giải thích. Điểm của task được khóa sau lần Check đó. Task C mỗi câu 2 điểm, các task còn lại mỗi câu 1 điểm.</p>
</section>
"""

src=open('/home/hatch/workspace/destination-b2-unit2/index.html',encoding='utf-8').read()
_a=src.index('<style>\n.fc-controls');_b=src.index('</script>',_a)+len('</script>')
theory=theory+src[_a:_b]
html=src
html=html.replace('Destination B2 — Unit 2 Vocabulary','Destination B2 — Review 1 (Units 1 and 2)')
# replace theory section up to tasks container
start=html.index('<section class="theory">')
end=html.index('<div id="tasks">')
html=html[:start]+theory+html[end:]
# replace TASKS data
html=re.sub(r'const TASKS=\[.*?\];const TOTAL=\d+;', 'const TASKS='+json.dumps(tasks,ensure_ascii=False)+';const TOTAL=50;', html, count=1, flags=re.S)
# flashcard sets per vocab task; D (grammar) has none
html=re.sub(r'const FCSETS=\{.*?\};', 'const FCSETS={"A":[13,20,29,9],"B":[40,38,42,36,41],"C":[19,33,34,20],"E":[7,8,14,31,1,28]};', html, count=1)
html=html.replace("let h=fcSetHTML(t.id)+", "let h=(FCSETS[t.id]?fcSetHTML(t.id):'')+")
# continuous numbering like the book + marks note
html=html.replace("'<p class=\"taskhead\"><b>'+t.id+'</b><span>'+t.title+'</span></p>'",
                  "'<p class=\"taskhead\"><b>'+t.id+'</b><span>'+t.title+'</span></p>'")
html=html.replace("h+='<button id=\"btn-'+ti+'\"",
                  "if(t.marks)h+='<p style=\"text-align:right\">'+t.marks+'</p>';h+='<button id=\"btn-'+ti+'\"")
# numbering: replace (ii+1) in item numbers with (t.start+ii)
html=html.replace("'<div class=\"num\">'+(ii+1)+'</div>'", "'<div class=\"num\">'+(t.start+ii)+'</div>'")
# scoring with marks
html=html.replace("if(ok)score++;", "if(ok)score+=(t.mark||1);")
html=html.replace("lines.push('<li>'+(ok?'✅':'❌')+' <b>'+(ii+1)+'.</b>",
                  "lines.push('<li>'+(ok?'✅':'❌')+' <b>'+(t.start+ii)+'.</b>")
html=html.replace("fb.innerHTML='<p class=\"taskscore\">Task '+t.id+': '+score+'/'+t.items.length+'</p>'",
                  "fb.innerHTML='<p class=\"taskscore\">Task '+t.id+': '+score+'/'+(t.items.length*(t.mark||1))+'</p>'")
html=html.replace("b.textContent='Checked — Task '+t.id+' ('+score+'/'+t.items.length+')';",
                  "b.textContent='Checked — Task '+t.id+' ('+score+'/'+(t.items.length*(t.mark||1))+')';")
html=html.replace("TASKS.map(x=>'Task '+x.id+': '+taskScores[x.id]+'/'+x.items.length)",
                  "TASKS.map(x=>'Task '+x.id+': '+taskScores[x.id]+'/'+(x.items.length*(x.mark||1)))")
os.makedirs('/home/hatch/workspace/destination-b2-review1',exist_ok=True)
open('/home/hatch/workspace/destination-b2-review1/index.html','w',encoding='utf-8').write(html)
print([(t['id'],len(t['items']),t['mark']) for t in tasks],'items',sum(len(t['items']) for t in tasks),'marks',sum(len(t['items'])*t['mark'] for t in tasks),len(html.encode()))
