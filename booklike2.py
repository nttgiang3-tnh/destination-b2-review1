import pathlib
p=pathlib.Path('/home/hatch/workspace/destination-b2-review1/index.html')
h=p.read_text(encoding='utf-8')

css='''
<style>
/* booklike2 2026-12-19: match Review 1 book pages 16-17 layout */
body{background:linear-gradient(180deg,#1b4fc0,#123a96 60%,#0f3384);font-family:Arial,Helvetica,sans-serif}
main{max-width:1140px;padding:26px 22px 10px}
section{background:#fff;border:0;border-radius:0;box-shadow:16px 0 0 #b7d0e9;margin:0 auto;padding:30px 56px}
section.theory{padding-top:0}
.banner{margin:0 -56px 28px;background:linear-gradient(180deg,#2a63cf,#1746b4);padding:36px 30px 0}
.banner-top{display:none}
.banner-band{background:linear-gradient(180deg,#dedede,#bdbdbd);padding:0 20px;border-bottom:6px solid #111;align-items:flex-end}
.banner-band .units{font-size:44px;font-weight:900;font-style:italic;color:#173f9e;line-height:1.25}
.banner-band .review{font-size:78px;font-weight:900;font-style:italic;color:#173f9e;line-height:.92;-webkit-text-stroke:2.5px #fff;text-shadow:3px 0 0 #fff,-2px 0 0 #fff,0 2px 0 #fff}
.taskhead{font-size:21px;margin:8px 0 20px;gap:18px}
.taskhead b{font-size:29px;color:#1d3fae}
.taskhead span{color:#1d3fae;font-weight:600}
.marksnote{text-align:right;font-size:18px;margin:14px 0 0;color:#111}
.passage{border:1.5px solid #1d3fae;border-radius:20px;padding:36px 32px 22px;margin:40px 0 10px;font-size:20px;line-height:1.62}
.passage h4{top:-23px;left:36px;background:#2456c4;font-size:23px;padding:8px 28px;border-radius:10px 10px 0 0;letter-spacing:.3px}
.passage p{margin:0 0 16px}
input[type=text]{border-bottom:2px dotted #333;padding:2px 8px;font-size:20px}
.passage input{width:158px;min-width:140px}
.item{margin:13px 0;gap:18px}
.num{min-width:36px}
.body{line-height:1.52}
.keyword{float:none;margin-left:20px}
.cap{font-weight:800}
.gapdots{letter-spacing:1px}
.grid2{gap:6px 64px}
.mcq label{margin:2px 0 2px 4px}
.optsE{display:grid;grid-template-rows:repeat(2,auto);grid-auto-flow:column;column-gap:28px;max-width:430px}
.totalmark{text-align:center;font-weight:800;letter-spacing:4px;font-size:21px;margin:26px 0 4px}
footer{color:#eaf1ff}
.namebar{background:#fff;box-shadow:16px 0 0 #b7d0e9;margin:0 auto;padding:16px 56px;text-align:left}
#report{margin-top:0}
@media(max-width:760px){section{padding:22px 20px;box-shadow:8px 0 0 #b7d0e9}.banner{margin:0 -20px 22px;padding:24px 12px 0}.banner-band .units{font-size:27px}.banner-band .review{font-size:44px}.passage{padding:34px 18px 16px}.passage h4{left:16px;font-size:18px;padding:7px 16px}.namebar{padding:14px 20px}}
</style></head>'''
assert 'booklike2' not in h
h=h.replace('</style></head>', '</style>'+css, 1)
h=h.replace('<span class="review">Review</span>', '<span class="review">Review 1</span>')

# marks note: move from task head to after task content (book position)
h=h.replace("+(t.marks?'<em class=\"marks\">'+t.marks+'</em>':'')", "")
h=h.replace("h+='<button id=\"btn-'+ti+'\"",
            "if(t.marks)h+='<p class=\"marksnote\">'+t.marks+'</p>';if(ti===TASKS.length-1)h+='<p class=\"totalmark\">Total mark: &nbsp;...... / 50</p>';h+='<button id=\"btn-'+ti+'\"")

# Task B: capitals stay right after the gap, bold, like the book
old_b="""t.items.forEach((it,ii)=>{let q=it.q;if(t.id==='B'){const mm=q.match(/___ \\(([A-Z]+)\\)/);if(mm){q=q.replace(mm[0],'___').replace(/([.?!])\\s*$/,'$1 <b class="cap">'+mm[1]+'</b>');}}h+='<div class="item"><div class="num">'+(t.start+ii)+'</div><div class="body">'+q.replace('___',inp(ti,ii))+'</div></div>';});"""
new_b="""t.items.forEach((it,ii)=>{let q=it.q;if(t.id==='B'){q=q.replace(/\\(([A-Z]+)\\)/,'<b class="cap">($1)</b>');}h+='<div class="item"><div class="num">'+(t.start+ii)+'</div><div class="body">'+q.replace('___',inp(ti,ii))+'</div></div>';});"""
assert old_b in h, 'B render not found'
h=h.replace(old_b,new_b)

# MCQ: dotted gap in stem; Task E options in 2x2 (A C / B D) like the book
old_m="""h+='<div class="item mcq"><div class="num">'+(t.start+ii)+'</div><div class="body">'+it.q;
    it.opts.forEach((o,oi)=>{h+='<label><input type="radio" name="r-'+ti+'-'+ii+'" value="'+'ABCD'[oi]+'"> '+'ABCD'[oi]+' &nbsp;'+o+'</label>';});
    h+='</div></div>';"""
new_m="""h+='<div class="item mcq"><div class="num">'+(t.start+ii)+'</div><div class="body">'+it.q.replace('___','<span class="gapdots">............</span>')+'<div class="'+(t.id==='E'?'optsE':'opts')+'">';
    it.opts.forEach((o,oi)=>{h+='<label><input type="radio" name="r-'+ti+'-'+ii+'" value="'+'ABCD'[oi]+'"> '+'ABCD'[oi]+' &nbsp;'+o+'</label>';});
    h+='</div></div></div>';"""
assert old_m in h, 'mcq render not found'
h=h.replace(old_m,new_m)

# feedback denominator uses marks (Task C = /16)
h=h.replace("fb.innerHTML='<p class=\"taskscore\">Task '+t.id+': '+score+'/'+t.items.length+'</p>'",
            "fb.innerHTML='<p class=\"taskscore\">Task '+t.id+': '+score+'/'+(t.items.length*(t.mark||1))+'</p>'")

p.write_text(h,encoding='utf-8')
print('patched',len(h.encode()))
