import html,re
Z={2:1.32,3:1.13,4:1.24,5:1.14,6:1.17,7:1.1,8:1.04,9:1.04,10:1.1,11:1.1,12:1.14,13:1.14,15:1.05}
def curl(h):
    out=[];pre=False;prev=' '
    for t in re.split(r'(<[^>]+>)',h):
        if t.startswith('<'):
            if t=='<pre>':pre=True
            if t=='</pre>':pre=False
            if re.match(r'</?(p|td|th|h\d|div|li|br|small|b)\b',t) and not re.match(r'</?b>',t):prev=' '
            if t=='</b>' and out and out[-1] in('Us','Not us'):prev=' '
            out.append(t);continue
        if not pre:
            n=''
            for c in t:
                if c=='"':c='\u201c' if prev in ' ([\n' else '\u201d'
                elif c=="'":c='\u2018' if prev in ' ([\n' else '\u2019'
                n+=c;prev=c
            t=n
        out.append(t)
    return ''.join(out)
P=[]
def page(t,intro,body,cls=''):
    n=len(P)+2
    P.append(f'<section class="pg {cls}"><h2>{t}</h2><p class="intro">{intro}</p><div style="zoom:{Z.get(n,1)}">{body}</div><footer><span>Ruff Cuts voice guide</span><span>{n}</span></footer></section>')
def bub(t): return f'<div class="bub">{t}</div>'
def table(head,rows,cls=''):
    return f'<table class="{cls}"><tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</table>'
def no(t): return f'<div class="no"><b>Not us</b>{t}</div>'
def yes(t): return f'<div class="yes"><b>Us</b>{t}</div>'

page('If you only read one page','You write for Ruff Cuts now. Here is most of the job.',
'''<div class="test"><h3>The Driveway Test</h3><p>Picture Dana in a customer's driveway, leash in hand, van door open. Would she say this sentence out loud to the person in front of her?</p><p>If yes, send it. If she'd feel silly, it's too cute. If she'd sound like a bank, it's too stiff.</p></div>
<ol class="rules"><li><b>Start with the useful part.</b> They're reading this between meetings.</li>
<li><b>Prove you care with a detail.</b> "We gave his back legs a break halfway" beats "we love your dog."</li>
<li><b>Talk to a smart adult.</b> Give the recommendation and the reason, then let them decide.</li>
<li><b>One pun, and it's on the van.</b> The name used up the whole allowance.</li>
<li><b>When we get it wrong, say so.</b> What happened, sorry, what we're doing about it.</li></ol>
<div class="two">'''+no('"Your fur baby had a pawsome spa day! 🐾"')+yes('"Hank\'s all done. He did well. We\'re out front whenever you\'re ready."')+'</div>')

page("Who's talking, and who's listening",'Know these two people and most wording decisions make themselves.',
'''<div class="two top"><div><h3>Dana, and the team</h3><p>Fifteen years as a vet tech. She got tired of watching dogs shake in clinics and figured there had to be a better way. Two years later it's three groomers, three vans and a six-week wait.</p><p>She knows a lot and doesn't show off about it. She's the friend you text a photo to and ask, "Is this normal?"</p></div>
<div><h3>The customer</h3><p>35 to 55, two incomes, a full calendar. Often on a call upstairs while we're parked out front. They pay $95 to $140 because they don't have to leave the house or rearrange the day.</p><p>They aren't buying pampering. They're buying a clean, comfortable dog and an ordinary Tuesday.</p></div></div>
<h3>Facts you can always use</h3>'''+table(['Fact','How we say it'],[
['We come to them','"We come to your house, groom your dog in the van, and leave."'],
['No kennels, no drop-offs','"No kennel, no drop-off, no pickup window."'],
['Dana\'s background','"Dana was a vet tech for 15 years." Say it once. Don\'t lean on it.'],
['Six-week wait','"We\'re booked about six weeks out." It\'s information, so don\'t brag and don\'t grovel.'],
['Price','"Most grooms are $95 to $140." No "starting at just," no "investment."']])+
'''<p class="note"><b>Be careful with "no anxiety."</b> It's why we exist, but we can't promise how a dog will feel. Say what we take away (the car ride, the kennel, the waiting room) and what we do when a dog is nervous.</p>''')

page('The voice','Four traits. Each one goes wrong when you push it too far, so each comes with a limit.',
table(['We are','Sounds like','Too far','Too little'],[
['<b>Warm</b>','"He was nervous for the first few minutes, then he leaned on me for the rest."','"We\'re OBSESSED with this sweet angel!"','"Service was completed without incident."'],
['<b>Expert</b>','"I\'d go shorter on the legs. That\'s where he mats first."','"Per best practice, we advise a full dematting protocol."','"Whatever you want works for us!"'],
['<b>Straight</b>','"We can\'t brush this out without hurting him. I\'d take it short and let it grow back."','"You really should have been brushing him."','"His coat was a little bit of a challenge today."'],
['<b>Easy</b>','"You don\'t need to do anything. Hand us the leash and go back to your call."','"Sit back, relax and let the magic happen."','"Clients must be available for handover."']],'traits')+
'''<h3>Where the lines are</h3><div class="lines"><p><b>Premium, not snobby.</b> We're good at this and we charge for it. We never make anyone feel bad about their dog's coat, their budget or their last groomer.</p><p><b>Professional, not corporate.</b> A person writes and a person signs. "I" and "we" are both fine. "The Ruff Cuts Team" isn't.</p><p><b>Dog people, not weird about it.</b> We love dogs. We can tell you so without baby talk, and we never write as the dog.</p></div>''')

page('Words we use','Not a script. These are the kinds of things we say, so you can hear the rhythm.',
'''<div class="says"><div><h3>Showing up</h3><p>"We're out front."</p><p>"We'll text when he's done."</p><p>"You don't need to do anything."</p><p>"That's it."</p></div><div><h3>Talking about the dog</h3><p>"He did well."</p><p>"She took a minute to settle."</p><p>"Here's what we noticed."</p><p>"He's an easy one."</p></div><div><h3>Giving advice</h3><p>"I'd do this. Here's why."</p><p>"It can wait. Keep an eye on it."</p><p>"Worth having your vet take a look."</p><p>"Your call."</p></div><div><h3>When it's on us</h3><p>"That's on us."</p><p>"You should have heard from us sooner."</p><p>"Here's what we're doing about it."</p><p>"I'm sorry."</p></div></div>
<h3>House style</h3>'''+table(['',''],[
['<b>Names</b>','Use the dog\'s name and the right pronoun. Check both before you send. Getting a dog\'s name wrong undoes everything else.'],
['<b>Length</b>','Texts: under 50 words. Captions: under 60. Emails: one screen on a phone.'],
['<b>Exclamation points</b>','One at most, and only if you\'d raise your voice. Never in an apology.'],
['<b>Emojis</b>','None in email. In captions and texts, rarely, and never a paw print.'],
['<b>Greeting, sign-off</b>','"Hi Priya," and then your first name. No "Dear," no "Warmest regards."'],
['<b>Grooming terms</b>','Fine if you explain them in the same breath: "the undercoat, the soft layer near the skin."']],'plain'))

page('Words we never use','If one of these shows up in a draft, the swap is on the right.',
table(['Never','Why','Instead'],[
['fur baby, fur kid, pet parent','They have a dog. They know it\'s a dog.','"your dog," or his name'],
['pawsitively, pawsome, fur-ever, any pun','We have one already. It\'s on the van.','Say the plain word'],
['doggo, pupper, good boi','Internet voice, not our voice','"dog," "puppy"'],
['"Hi, I\'m Hank and I got a haircut!"','We don\'t write as the dog','"Hank got a haircut."'],
['spa day, pamper, glow-up','It\'s a groom. A good one.','"groom," "bath," "trim"'],
['luxury, bespoke, elevated','People with a premium service don\'t need to say so','Describe what we did'],
['stress-free, guaranteed calm','We can\'t promise that','"No car ride, no kennel. We go at his pace."'],
['valued customer','Nobody has ever felt valued by it','Their name'],
['any inconvenience this may have caused','It did. You know what it was.','Name it: "You waited 40 minutes."'],
['unfortunately, per our policy','Hides behind a rule','"We can\'t do that. Here\'s what we can do."'],
['affordable, great value','We\'re not the cheap option and that\'s fine','The actual price']],'never'))

page('Same voice, different day','The voice stays put. The tone moves with whatever the reader is dealing with.',
table(['Writing a…','They\'re feeling','So be','Humor?'],[
['Caption','Bored, scrolling','Relaxed, specific, a bit dry','One light touch'],
['Booking reply','Busy','Quick and complete','Not needed'],
['"All done" text','Curious how it went','Warm, one real detail','If the dog earned it'],
['Health or coat note','A little worried','Calm and clear','No'],
['Price change','Wary','Direct, no spin','No'],
['Complaint or apology','Let down','Plain, accountable, brief','Never']])+
'''<h3>Same dog, two messages</h3><p>On a good day, Hank gets a caption. On the day we turned up late, his owner gets an email.</p>
<div class="two top"><div class="card"><small>Instagram caption</small><p>Hank doesn't love the dryer. So we turned it down, took a break halfway, and gave him a minute.</p><p>It took longer. That's fine.</p></div><div class="card"><small>Email to Hank's owner</small><p>Hi Priya,</p><p>We were due at 10:00 and got there at 11:40, and nobody called you. I'm sorry. You'd planned your morning around us.</p><p>Today's groom is [on us].</p><p>Dana</p></div></div>
<p class="note"><b>What changed:</b> the caption has room for personality because nothing's at stake. The email gets to the point in one line, because she's still annoyed. <b>What didn't:</b> short sentences, real details, no filler.</p>''')

page('Writing a caption','One dog or one idea per post. If a stock photo could carry the caption, start again.',
'''<p class="recipe"><b>The recipe:</b> something specific we saw or did, then why it matters, then stop. Skip the question at the end unless you want the answer.</p>
<div class="caps"><div class="card"><small>How it works</small><p>What a groom looks like from your side: we park out front. You hand us the leash. You go back to your meeting. We text when we're done.</p><p>That's the whole thing.</p></div>
<div class="card"><small>Teach something</small><p>Your doodle can feel brushed on top and still be matted at the skin. After the brush, go through with a metal comb. Where it catches, that's your spot.</p></div>
<div class="card"><small>Why we exist</small><p>Dana spent 15 years as a vet tech and saw a lot of dogs shake in waiting rooms.</p><p>So: same dog, own driveway, no waiting room.</p></div>
<div class="card"><small>Booking</small><p>We're booked about six weeks out. If you want your dog done before the holidays, this is a good week to get on the calendar. Link's in the bio.</p></div></div>
<h3>Fixing a bad one</h3><div class="two top">'''+no('"OMG look at this pawfect boy!! 😍🐾 Bella came in for some much-needed pampering and left feeling FABULOUS! Does your fur baby deserve a spa day?? Book now! #dogsofaustin #furbabylove"')+yes('"Bella\'s owner wanted to keep the length. We got most of it. The spot behind her ears had to go, which is where almost every long coat mats first."')+'''</div>
<p class="note"><b>Why the second works:</b> it has a real decision in it, it teaches one thing, and it's honest that we didn't save everything. The first could be about any dog at any groomer. It also says Bella "came in." Nobody comes in. We go to them.</p>''')

page('Everyday texts and emails','Answer the question in the first line. Then add the one thing they\'d ask next.',
'<div class="msgs">'+''.join(f'<div><h3>{a}</h3>{bub(b)}</div>' for a,b in [
('On the way','Hi Priya, it\'s Dana from Ruff Cuts. We\'re about 15 minutes out. We\'ll park out front and text when we\'re there.'),
('All done','Hank\'s all done. He did well. His nails were long, so we took them down a little and we\'d go further next time. We\'re out front whenever you\'re ready.'),
('Running late','Hi Priya, we\'re running about 30 minutes behind, so expect us around 10:30. If that wrecks your morning, tell me and we\'ll find another time.'),
('"How much is it?"','Most grooms are $95 to $140, depending on size and coat. What kind of dog do you have, and when was the last groom? I\'ll give you a real number.'),
('"Can you come this week?"','We\'re booked about six weeks out, so not this week. I can put you down for [date] and text you if something opens sooner. Want me to?'),
('"He\'s really nervous"','Thanks for telling me. There\'s no car ride and no kennel, which helps a lot of dogs. We\'ll go slowly and stop if he needs it. What sets him off?')])+'</div>'+
'''<h3>Raising prices</h3><div class="card mail"><small>Subject: Our prices are changing on [date]</small><p>Hi Priya,</p><p>Starting [date], Hank's groom will be [new price]. It's [current price] now.</p><p>[One true sentence on why.] Anything you've already booked stays at the old price. [Confirm with Dana.]</p><p>Questions, just reply. It comes to me.</p><p>Dana</p></div>''')

page('Talking about other groomers','We\'re clearly different. We can say how without saying a word against anyone.',
'''<div class="big">Describe the difference.<br>Leave the other guy out of it.</div>
<p>Plenty of groomers in Austin do good work. Most of them need you to bring the dog in. We come to you. That's the whole comparison, and it's enough. The same goes for vet clinics: Dana worked in them for 15 years, and the people there work hard. It's the setting that was tough on dogs.</p>'''+
table(['They say','We say'],[
['"Why are you more than the shop near me?"','"You\'re paying for us to come to you. No drive, no drop-off, no kennel. If the shop\'s working and your dog\'s happy there, that\'s a good setup too."'],
['"My last groomer was awful."','"I\'m sorry that went badly. What did he not like about it? We\'ll plan around that."'],
['"Is [name] any good?"','"I can\'t speak to how they work. I can tell you how we do it."'],
['"The other van quoted me less."','"That may be a good fit. Ours would be [price], and here\'s what that covers."'],
['"Are you better than a salon?"','"Different. Some dogs do fine in a salon. If yours hates the car or the kennel, we\'re probably the easier option."']])+
'''<div class="two">'''+no('"Unlike those big chain salons that cage your dog for hours…"')+yes('"No kennel. He goes from your door to the van and back."')+'''</div>
<p class="note"><b>In public, never:</b> name a competitor, share someone's bad-groom photo from another shop, or join in when a commenter does.</p>''')

page('Handling complaints','Someone who complains is giving us a chance to fix it. Write like you\'re glad they told us.',
'''<ol class="rules"><li><b>Reply the same day,</b> even if it's only "I've seen this. I'm finding out what happened and I'll call you by 5."</li>
<li><b>Say what happened</b> in their terms, so they know you read it.</li>
<li><b>Own our part.</b> No "if you felt." No "but."</li>
<li><b>Say what we'll do,</b> and by when.</li>
<li><b>Stop.</b> Every extra sentence sounds like a defense.</li></ol>
<div class="two top"><div><h3>"This is way shorter than I asked for."</h3>'''+bub('You asked for two inches and he\'s shorter than that. I\'m sorry. We should have checked with you before going shorter. It\'ll take a few weeks to grow in, and I\'d like to [offer]. Can I call you this afternoon?')+
'''<h3>When it isn't our fault</h3>'''+bub('I can see why that was a surprise. The coat was matted to the skin behind his legs, and brushing it out would have hurt him. We should talk about how to keep it longer next time. I\'ve attached a photo.')+
'''</div><div><h3>A one-star review</h3><div class="card"><small>Public reply</small><p>Hi Mark, we were late and we didn't let you know. That's on us, and I'm sorry. I've sent you a message so we can put it right. Dana</p></div><p>Two or three sentences. Never argue, never share details about the dog or the visit, never offer money in public. Everyone else reading is deciding whether to trust us.</p></div></div>
<div class="stop"><b>If a dog is hurt or sick, stop writing.</b> Get Dana. She calls the owner, right away, by phone. Nothing goes out in writing until she's done that.</div>''')

page('Writing an apology email','What happened, sorry, what we\'re doing. In that order, on one phone screen.',
'''<div class="ann"><div class="card mail"><small>Subject: This morning's appointment</small>
<p>Hi Priya,</p><p>We were supposed to be at your house at 10:00 and we didn't get there until 11:40. Nobody called to tell you. You'd planned your morning around us, and I'm sorry.</p>
<p>The groom before yours ran long. That happens. You should still have heard from us before 10:00, and that part is on us.</p>
<p>Today's groom is [on us]. And from now on, if we're running more than [15 minutes] behind, you'll get a text before your start time, not after.</p>
<p>If you'd rather talk it through, my number's [number].</p><p>Dana</p></div>
<div class="side"><p><b>The subject says what it's about.</b> Not "Our sincerest apologies."</p><p><b>Facts first, with times.</b> She knows how late we were. Show her that we do too.</p><p><b>One "sorry," in the right place.</b> Next to what it cost her.</p><p><b>A reason, not an excuse.</b> It takes one line, then we take the blame.</p><p><b>A fix she can check.</b> "We'll do better" isn't one.</p><p><b>Signed by a person.</b></p></div></div>'''+
no('"Dear Valued Customer, We sincerely apologize for any inconvenience you may have experienced. At Ruff Cuts, we pride ourselves on exceptional service. Due to unforeseen circumstances, your appointment was delayed. We appreciate your patience and look forward to serving you and your fur baby again soon!"')+
'''<p class="note"><b>Count the problems:</b> no name, no facts, no owner, a compliment to ourselves, and thanks for patience she didn't have. It also never says we were late.</p>''')

page('The awkward ones','Bad news about a dog. Go calm, plain and kind, and leave out the blame.',
'''<h3>The coat's too matted to save</h3>'''+bub('Hi Priya, Hank\'s coat is matted close to the skin on his legs and belly. Brushing it out would hurt, so I\'d like to take those areas short. It\'ll look different for a couple of months and he\'ll be more comfortable today. OK to go ahead?')+
'''<h3>We noticed something</h3>'''+bub('One thing to mention: there\'s a small lump on Hank\'s left side, about the size of a pea. I don\'t know what it is. It\'s worth having your vet take a look. I took a photo so you can show them.')+
'''<p>Dana's background makes people ask us for a diagnosis. We say what we saw, where it was, and who should look at it. We don't guess, and we don't say "I'm sure it's nothing."</p>
<h3>We had to stop</h3>'''+bub('We stopped before finishing today. Hank was panicking with the clippers and I didn\'t want to push him through it. He\'s bathed and brushed, and the trim isn\'t done. I have an idea for next time. Can I call you?')+
'''<h3>The dog has died</h3>'''+bub('Hi Priya, I\'m so sorry about Hank. He used to lean on whoever was holding the brush, and we\'ll miss him. I\'ve cancelled his appointments, so there\'s nothing you need to do.')+
'''<p>Take the dog off every reminder list first. Then write, with one real memory. If you don't have one, ask whoever groomed him. No "rainbow bridge."</p>''')

prompt=open('ruff-cuts-ai-prompt.txt').read()
page('Getting AI to sound like us','AI is fine for a first draft. Left alone, it writes "pawsome." Paste this in first, fill in the last line, and check every fact about the dog before you send. AI will happily invent a bath.',
'<pre>'+html.escape(prompt)+'</pre>','ai')

page('Before you hit send','Thirty seconds, every time.',
'''<ul class="check"><li>Would Dana say this out loud in the driveway?</li><li>Is the useful part in the first line?</li><li>Is there one detail that could only be about this dog?</li><li>Are the dog's name, pronoun, time and price right?</li><li>Did I promise anything I'm not allowed to promise?</li><li>Can I cut the last sentence? (Usually, yes.)</li></ul>
<h3>Try it: a test for new writers</h3><p>Write these three before you get the logins. Dana reads them next to this guide.</p>
<ol class="tight"><li>A caption for a photo of a wet, unimpressed schnauzer.</li><li>A reply to: "$140 for a haircut? Seriously?"</li><li>An email to someone whose appointment we forgot completely.</li></ol>
<h3>For Dana to fill in</h3><p>The brief didn't cover these, so nothing here should be treated as policy until you've decided.</p>'''+
table(['Decision','Your answer'],[['What a writer can offer without asking (free groom, credit, refund)',''],['How late is late enough to text the customer',''],['Who covers complaints and emergencies when you\'re in a van',''],['How we get permission to post a customer\'s dog',''],['What we say if a price goes up at the door','']],'fill')+'<svg class="leash" viewBox="0 0 700 60"><path d="M0 14 C160 80 330 -10 520 34 S640 40 652 30"/><circle cx="668" cy="28" r="15"/></svg>')

css='''@page{size:8.5in 11in;margin:0}*{box-sizing:border-box}
:root{--ink:#14233b;--sky:#bfe0f3;--pale:#eaf5fb;--red:#d93a26;--mid:#52627a}
body{margin:0;color:var(--ink);font:10.6pt/1.45 "Avenir Next",Avenir,sans-serif;-webkit-print-color-adjust:exact}
.pg{width:8.5in;height:11in;padding:.65in .75in .7in;position:relative;overflow:hidden;break-after:page}
.pg:last-child{break-after:auto}
h1,h2,.big{font-family:"Avenir Next Condensed","Avenir Next",sans-serif;font-weight:800;line-height:1;margin:0;text-wrap:balance}
h2{font-size:35pt}h3{font-size:12pt;margin:15pt 0 5pt;line-height:1.25}
.intro{font-size:13pt;line-height:1.4;color:var(--mid);margin:8pt 0 16pt;text-wrap:balance}
p{margin:0 0 7pt}footer{position:absolute;left:.75in;right:.75in;bottom:.38in;display:flex;justify-content:space-between;font-size:8.5pt;color:var(--mid)}
.test{background:var(--sky);border-radius:14pt;padding:18pt 22pt 13pt;font-size:13pt}.test h3{font-size:19pt;margin:0 0 6pt}
.rules{padding-left:20pt;margin:16pt 0}.rules li{margin-bottom:8pt;padding-left:5pt}.rules li::marker{color:var(--red);font-weight:700}
.two{display:grid;grid-template-columns:1fr 1fr;gap:14pt;margin:12pt 0}.two.top{align-items:start}.two h3:first-child{margin-top:0}
.no,.yes{border-radius:10pt;padding:11pt 14pt}.no b,.yes b{display:block;font-size:9pt;margin-bottom:3pt}
.no{border:1pt solid #c9d1dc;color:var(--mid)}.no b{color:var(--red)}.yes{background:var(--ink);color:#fff}.yes b{color:var(--sky)}
table{border-collapse:collapse;width:100%;margin:6pt 0 12pt;font-size:10pt;line-height:1.38}th{text-align:left;font-size:9pt;color:var(--mid);font-weight:600;padding:0 10pt 5pt 0;border-bottom:1.2pt solid var(--ink)}
td{vertical-align:top;padding:7pt 10pt 7pt 0;border-bottom:.6pt solid #d5dce5}
.plain tr:first-child{display:none}.plain td:first-child{width:1.5in}
.traits td:first-child{font-size:13pt;width:.95in}.traits td:nth-child(n+3){color:var(--mid)}
.never td{padding-top:8pt;padding-bottom:8pt}.never td:first-child{color:var(--red);font-weight:600;width:2.3in}.never td:last-child{font-weight:600}
.note{background:var(--pale);border-radius:10pt;padding:10pt 14pt;margin:12pt 0 0}
.card+p{margin-top:9pt}.lines p{margin-bottom:9pt}
.says{display:grid;grid-template-columns:1fr 1fr;gap:4pt 28pt}.says p{margin:0 0 4pt;font-size:11.5pt}.says h3{margin-top:6pt;color:var(--red)}
.card{border:1pt solid #c9d1dc;border-radius:10pt;padding:12pt 15pt 7pt}.card small{display:block;color:var(--mid);font-size:9pt;font-weight:600;margin-bottom:6pt}
.caps{display:grid;grid-template-columns:1fr 1fr;gap:12pt}.recipe{font-size:11.5pt;margin-bottom:12pt}
.bub{background:var(--sky);border-radius:14pt 14pt 14pt 3pt;padding:10pt 14pt;margin-bottom:8pt;max-width:5.9in}
.msgs{display:grid;grid-template-columns:1fr 1fr;gap:0 18pt}.msgs h3{margin-top:6pt}
.big{font-size:27pt;line-height:1.08;color:var(--red);margin:4pt 0 14pt}
.stop{background:var(--red);color:#fff;border-radius:10pt;padding:13pt 17pt;font-size:11.5pt;margin-top:12pt}
.ann{display:grid;grid-template-columns:1.55fr 1fr;gap:20pt;margin-bottom:16pt}.side p{font-size:9.8pt;margin-bottom:9pt}
.ai h2{font-size:30pt}.ai .intro{font-size:11.5pt;margin-bottom:9pt;max-width:none}
pre{white-space:pre-wrap;font:7.9pt/1.36 "Avenir Next",sans-serif;background:var(--pale);border-radius:10pt;padding:12pt 16pt;margin:0}
.check{list-style:none;padding:0;font-size:13pt;margin:0 0 8pt}.check li{padding:5pt 0 5pt 26pt;position:relative}.check li:before{content:"";position:absolute;left:0;top:8pt;width:11pt;height:11pt;border:1.4pt solid var(--red);border-radius:3pt}
.tight{padding-left:20pt;margin:0}.tight li{margin-bottom:3pt}.fill td:first-child{width:4.2in}
.leash{position:absolute;left:0;bottom:.55in;width:7.2in}.leash *{fill:none;stroke:var(--red);stroke-width:5;stroke-linecap:round}
.cover{background:var(--sky);padding:0}.cover h1{font-size:100pt;line-height:.88;position:absolute;left:.7in;top:.75in;letter-spacing:-.01em}
.cover .sub{position:absolute;left:.75in;top:4.75in;font-size:18pt;line-height:1.3;width:5.6in;font-weight:500}.cover svg{position:absolute;left:0;bottom:0;width:8.5in}
.cover .for{position:absolute;left:.75in;bottom:.5in;color:#fff;font-size:11pt;z-index:2}'''
van='''<svg viewBox="0 0 850 500"><rect y="370" width="850" height="130" fill="#14233b"/>
<path d="M250 342V112q0-32 32-32H640q26 0 42 22l62 88 48 18q22 9 22 34v78q0 22-22 22Z" fill="#fff"/>
<path d="M250 268H814v52q0 22-22 22H250Z" fill="#d93a26"/>
<path d="M618 112h18q12 0 20 11l49 71H618Z" fill="#14233b"/>
<rect x="395" y="112" width="150" height="230" rx="8" fill="#14233b"/><rect x="395" y="322" width="150" height="20" fill="#52627a"/>
<rect x="552" y="112" width="6" height="230" fill="#d5dce5"/>
<text x="322" y="205" text-anchor="middle" font-family="Avenir Next Condensed" font-weight="800" font-size="42" fill="#14233b">RUFF</text><text x="322" y="243" text-anchor="middle" font-family="Avenir Next Condensed" font-weight="800" font-size="42" fill="#14233b">CUTS</text>
<rect x="790" y="232" width="24" height="26" rx="6" fill="#f6c945"/><rect x="330" y="62" width="120" height="20" rx="6" fill="#52627a"/>
<g fill="#14233b" stroke="#bfe0f3" stroke-width="7"><circle cx="335" cy="342" r="45"/><circle cx="700" cy="342" r="45"/></g><g fill="#fff"><circle cx="335" cy="342" r="17"/><circle cx="700" cy="342" r="17"/></g>
<path d="M470 250C470 420 420 425 300 418S130 380 0 430" fill="none" stroke="#d93a26" stroke-width="8" stroke-linecap="round"/><circle cx="470" cy="238" r="14" fill="none" stroke="#d93a26" stroke-width="7"/></svg>'''
cover=f'<section class="pg cover"><h1>How we<br>talk at<br>Ruff Cuts</h1><p class="sub">A voice guide for anyone who writes for us: captions, texts, emails, and the hard ones too.</p>{van}<div class="for">Mobile dog grooming, Austin</div></section>'
open('guide.html','w').write(f'<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>Ruff Cuts Brand Voice Guide</title><style>{css}</style><body>{cover}{curl("".join(P))}</body></html>')
