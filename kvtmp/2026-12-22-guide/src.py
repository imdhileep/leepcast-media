import json,sys
IMG=sys.argv[1]; OUT=sys.argv[2]; VOICE=sys.argv[3] if len(sys.argv)>3 else None
def im(n,label=None,fit="cover"):
    d={"src":f"{IMG}/{n}","fit":fit}
    if label: d["label"]=label
    return d
S=[]
S.append({"kind":"hero","kicker":"BUYING GUIDE · INDIA · DEC 22, 2026","title":"₹30,000 లోపు **ఏ phone?**",
 "images":[im("v_banner.jpg","vivo T5x"),im("p_white.jpg","POCO X8"),im("r_kv.jpg","realme P4 Power"),im("n_trio.jpg","Nothing Phone (4b)")],
 "items":["Flipkart prices · Dec 22","5 phones","1 trap"],
 "beats":[
  {"say":"March లో ₹18,999 కి launch అయిన phone, ఈ రోజు Flipkart లో ₹27,999. అంటే, తొమ్మిది నెలల్లో ₹9,000 ఎక్కువ.","show":1,"mood":"wow","gesture":"open"},
  {"say":"₹30,000 లోపు phone కొనాలనుకుంటే, ఈ video పూర్తిగా చూడండి. ఈ రోజు ధరలతో, ఐదు phones.","show":2,"mood":"point"},
  {"say":"ఈ ఐదిట్లో ఒకటి, ఈ ధరకి అస్సలు కొనకూడదు. ఇంకొకటి, ధర తగ్గిన అరుదైన phone. చివర్లో, నేను అయితే ఏది కొంటానో చెప్తాను.","show":3,"mood":"happy"}]})
S.append({"kind":"bars","kicker":"LAUNCH PRICE vs TODAY · BASE VARIANT","title":"ధరలు **ఎటు వెళ్ళాయి?**","fmt":"inr",
 "bars":[["vivo T5x · launch Mar 2026",18999],["vivo T5x · today",27999],["realme P4 Power · launch Jan 2026",25999],["realme P4 Power · today",29999],["POCO X8 · launch Sep 2026",29999],["POCO X8 · today",27999]],
 "note":"Launch: Beebom, ETV Bharat, Business Today, Smartprix · Today: Flipkart product pages, Dec 22, 2026",
 "beats":[
  {"say":"ఈ సంవత్సరం ఏం జరిగిందో, ముందు చూడండి. ఇవి launch రోజు ధరలు, ఈ రోజు Flipkart ధరలు. అన్నీ base variant.","mood":"point"},
  {"say":"vivo T5x, launch లో ₹18,999. ఈ రోజు, ₹27,999.","show":2,"mood":"wow"},
  {"say":"realme P4 Power, January లో ₹25,999. ఈ రోజు, ₹29,999. అంటే, ₹4,000 ఎక్కువ.","show":4,"mood":"oops"},
  {"say":"కానీ POCO X8 మాత్రం, September లో ₹29,999 కి వచ్చింది. ఈ రోజు, ₹27,999. ₹2,000 తక్కువ. ఈ సంవత్సరం, ఇది చాలా అరుదు.","show":6,"mood":"happy"},
  {"say":"ఈ సంవత్సరం, memory chips ధరలు పెరగడంతో, చాలా phones ధరలు పెరిగాయి. అందుకే, launch రోజు review చూసి కొంటే, మోసపోతారు. ఈ రోజు ధర చూడాలి.","mood":"think"}]})
S.append({"kind":"flip","kicker":"BEFORE YOU BUY","title":"కొనే ముందు **ఈ 3 traps**",
 "items":[{"bad":"MRP ₹64,999, 57% off!","good":"Launch price తో పోల్చండి"},{"bad":"₹25,000, పెద్ద 6.9\" screen","good":"HD+ అయితే, 720p మాత్రమే"},{"bad":"₹27,999 అని ad లో ఉంది","good":"ఆ ధర 6 GB variant కేనా?"}],
 "beats":[
  {"say":"phones చూసే ముందు, ఈ budget లో, మూడు traps.","mood":"oops"},
  {"say":"మొదటిది, MRP. Flipkart లో, ₹27,999 phone కి, MRP ₹64,999, 57 percent off అని చూపిస్తారు. ఆ MRP కి, ఎవరూ అమ్మలేదు. launch ధరతో పోల్చండి.","show":1,"mood":"point"},
  {"say":"రెండోది, screen. పెద్ద screen అని ఉన్నా, HD plus అంటే, 720p మాత్రమే. ఈ budget లో, Full HD plus, లేదా 1.5K AMOLED చూడండి.","show":2,"mood":"think"},
  {"say":"మూడోది, RAM. ఈ రోజు, చాలా phones ₹27,999 base ధర, 6 GB RAM variant కి మాత్రమే. 8 GB కావాలంటే, ₹30,000 దాటుతుంది.","show":3,"mood":"point"}]})
S.append({"kind":"chapter","num":"01","title":"POCO X8","sub":"₹27,999 · 6 GB + 128 GB · Flipkart, Dec 22",
 "beats":[{"say":"సరే, మొదటి phone. ధర తగ్గిన ఆ అరుదైన phone. POCO X8.","mood":"happy"}]})
S.append({"kind":"story","kicker":"POCO X8 · INDIA LAUNCH SPECS","title":"**1.5K AMOLED** · Snapdragon 6s Gen 4","meta":"01 / 05 · Source: Flipkart listing + Beebom, Smartprix (India launch, Sep 4)",
 "images":[im("p_front.jpg","6.83\" 1.5K AMOLED"),im("p_white.jpg","Frost White"),im("p_chip.jpg","Snapdragon 6s Gen 4")],
 "beats":[
  {"say":"Screen, 6.83 inch, 1.5K AMOLED, 120 హెర్ట్జ్. peak brightness, 3,500 nits అని POCO చెప్తోంది.","show":1,"mood":"point"},
  {"say":"లోపల ఉన్న chip, Snapdragon 6s, Gen 4. రోజువారీ వాడకానికి, social media, YouTube, light gaming కి, సరిపోతుంది.","show":2,"mood":"point"},
  {"say":"కెమెరా, 50 మెగాపిక్సెల్ main, OIS తో. కానీ పక్కన ఉండేది, 2 మెగాపిక్సెల్ depth camera మాత్రమే. ultra wide లేదు.","show":3,"mood":"think"}]})
S.append({"kind":"big","kicker":"POCO X8 · BATTERY + DURABILITY","title":"**9,000 mAh** · IP69K","items":[["9,000 mAh","67W charging"],["IP66 · 68 · 69 · 69K","dust + water"]],
 "image":im("p_water.jpg"),
 "beats":[
  {"say":"అసలు highlight, battery. 9,000 mAh, 67 watt charging.","show":1,"mood":"wow"},
  {"say":"IP66, IP68, IP69, IP69K ratings కూడా. వర్షంలో, bike మీద, పెద్ద tension ఉండదు. కానీ ఏ phone అయినా, నీళ్ళలో వాడకండి, warranty రాదు.","show":2,"mood":"point"},
  {"say":"Updates, నాలుగు సంవత్సరాలు Android, ఆరు సంవత్సరాలు security అని, launch లో POCO చెప్పింది.","mood":"happy"},
  {"say":"catch ఏంటంటే, ₹27,999 variant లో, 6 GB RAM. 8 GB variant, ₹30,999. budget దాటుతుంది.","mood":"oops"}]})
S.append({"kind":"chapter","num":"02","title":"realme P4 Power","sub":"₹29,999 · 8 GB + 128 GB · charger in box",
 "beats":[{"say":"రెండో phone, battery అంటే పిచ్చి ఉన్నవాళ్ళ కోసం. realme P4 Power.","mood":"wow"}]})
S.append({"kind":"story","kicker":"REALME P4 POWER · REALME.COM/IN SPECS","title":"Dimensity 7400 Ultra · **144Hz AMOLED**","meta":"02 / 05 · Source: realme India official spec sheet",
 "images":[im("r_backs.jpg","TransOrange · TransSilver"),im("r_disp.jpg","144Hz AMOLED"),im("r_chip.jpg","Dimensity 7400 Ultra")],
 "beats":[
  {"say":"realme official spec sheet ప్రకారం, 6.8 inch AMOLED screen, 144 హెర్ట్జ్ వరకు, Gorilla Glass 7i.","show":2,"mood":"point"},
  {"say":"chip, MediaTek Dimensity 7400 Ultra. ₹29,999 కి, 8 GB RAM, 128 GB storage.","show":3,"mood":"point"},
  {"say":"కెమెరా, 50 మెగాపిక్సెల్ main, OIS తో. దీనిలో, 8 మెగాపిక్సెల్ ultra wide కూడా ఉంది. POCO X8 లో అది లేదు.","show":1,"mood":"happy"}]})
S.append({"kind":"big","kicker":"REALME P4 POWER · OFFICIAL","title":"**10,001 mAh** battery","items":[["10,001 mAh","80W charging"],["Charger","box లోనే"]],
 "image":im("r_batt.jpg","10,001 mAh","contain"),
 "beats":[
  {"say":"ఇప్పుడు అసలు విషయం. battery, 10,001 mAh. ఈ list లో, అతి పెద్దది.","show":1,"mood":"wow"},
  {"say":"80 watt charging, charger box లోనే ఇస్తారు. case కూడా box లో ఉంది.","show":2,"mood":"happy"},
  {"say":"కానీ, బరువు రెండు వందల పంతొమ్మిది గ్రాములు. NFC లేదు. Updates, మూడు సంవత్సరాలు OS, నాలుగు సంవత్సరాలు security అని, launch లో realme చెప్పింది.","mood":"think"},
  {"say":"ఇంకా, launch కంటే ₹4,000 ఎక్కువ. అయినా, ₹30,000 లోపు, ఇంత battery ఇంకెక్కడా లేదు.","mood":"point"}]})
S.append({"kind":"compare","kicker":"THE ₹2,000 QUESTION","title":"POCO X8 vs **realme P4 Power**",
 "left":{"title":"POCO X8 · ₹27,999","items":["6 GB RAM","9,000 mAh · 67W","IP69K","2 MP depth (no ultra wide)","4 OS + 6 security"],"mark":"check"},
 "right":{"title":"P4 Power · ₹29,999","items":["8 GB RAM","10,001 mAh · 80W","Charger in box","8 MP ultra wide","3 OS + 4 security"],"mark":"check"},
 "note":"Flipkart prices, Dec 22 · updates as promised at launch",
 "beats":[
  {"say":"ఇప్పుడు చాలామంది అడిగే ప్రశ్న. ఈ రెండు battery phones లో, ఏది?","mood":"think"},
  {"say":"POCO X8, ₹2,000 తక్కువ. IP69K, ఎక్కువ సంవత్సరాల updates.","show":1,"mood":"point"},
  {"say":"realme P4 Power లో, 8 GB RAM, పెద్ద battery, ultra wide camera, charger box లోనే.","show":2,"mood":"point"},
  {"say":"నా లెక్క. phone ని నాలుగైదు సంవత్సరాలు వాడతారు అంటే, POCO X8. ఇప్పుడే ఎక్కువ RAM, ultra wide కావాలంటే, realme.","show":3,"mood":"happy"}]})
S.append({"kind":"chapter","num":"03","title":"Nothing Phone (4b)","sub":"₹27,999 · 6 GB + 128 GB · clean software",
 "beats":[{"say":"మూడో phone, battery కాదు, design, clean software కావాలనుకునే వాళ్ళ కోసం. Nothing Phone 4b.","mood":"happy"}]})
S.append({"kind":"story","kicker":"NOTHING PHONE (4B) · OFFICIAL + FLIPKART LISTING","title":"Snapdragon 6 Gen 4 · **Glyph Bar**","meta":"03 / 05 · Source: nothing.tech + Flipkart listing + Trak, Smartprix (India launch, Jul 2026)",
 "images":[im("n_cam.jpg","50 MP main · 4K video"),im("n_ui.jpg","Nothing OS"),im("n_box.jpg","Blue · in the box")],
 "beats":[
  {"say":"Flipkart లో, 6 GB, 128 GB variant, ఈ రోజు ₹27,999.","mood":"point"},
  {"say":"chip, Snapdragon 6 Gen 4. screen, 6.77 inch AMOLED, 120 హెర్ట్జ్. కెమెరా, 50 మెగాపిక్సెల్ main, OIS తో, 4K video.","show":1,"mood":"point"},
  {"say":"దీని అసలు బలం, software. Nothing OS, ads లేని clean interface, Glyph Bar, Essential AI tools.","show":2,"mood":"happy"},
  {"say":"Updates, మూడు సంవత్సరాలు Android, ఆరు సంవత్సరాలు security అని, launch లో Nothing చెప్పింది.","show":3,"mood":"point"}]})
S.append({"kind":"flip","kicker":"HONEST CATCH · PHONE (4B)","title":"₹27,999 కి **ఈ compromises**",
 "items":[{"bad":"Nothing అంటే premium","good":"6,000 mAh · 33W మాత్రమే"},{"bad":"ధర fix","good":"ఈ సంవత్సరం ధరలు చాలాసార్లు మారాయి"}],
 "beats":[
  {"say":"కానీ, battery 6,000 mAh, 33 watt charging. POCO, realme తో పోలిస్తే, చాలా తక్కువ.","show":1,"mood":"oops"},
  {"say":"ఇంకా, Nothing ధరలు ఈ సంవత్సరం చాలాసార్లు మారాయి. 8 GB variant, ఈ రోజు ₹32,999. కొనే రోజు, ధర మళ్ళీ check చేయండి.","show":2,"mood":"think"},
  {"say":"ఎవరికి అంటే, రోజంతా charger దగ్గరే ఉంటారు, look, clean software ముఖ్యం. అలాంటి వాళ్ళకి, ఇది సరైనది.","mood":"point"}]})
S.append({"kind":"chapter","num":"04","title":"vivo T5x","sub":"₹27,999 · hook లో చెప్పిన phone",
 "beats":[{"say":"నాలుగో phone, hook లో చెప్పిన phone. vivo T5x.","mood":"oops"}]})
S.append({"kind":"story","kicker":"VIVO T5X 5G · VIVO.COM/IN SPECS","title":"**IP68 + IP69** · 7,200 mAh","meta":"04 / 05 · Source: vivo India official spec sheet",
 "images":[im("v_back.jpg","Cosmic Green"),im("v_water.jpg","IP68 · IP69"),im("v_chip.jpg","Dimensity 7400 Turbo")],
 "beats":[
  {"say":"vivo official spec sheet ప్రకారం, MediaTek Dimensity 7400 Turbo chip. 7,200 mAh battery, 44 watt charging.","show":3,"mood":"point"},
  {"say":"IP68, IP69 ratings. బరువు, రెండు వందల పంతొమ్మిది గ్రాములు. కెమెరా, 50 మెగాపిక్సెల్ Sony sensor, పక్కన 2 మెగాపిక్సెల్ bokeh.","show":2,"mood":"point"},
  {"say":"కానీ screen, 6.76 inch LCD. AMOLED కాదు. ఈ ధరలో, POCO, realme, Nothing, అన్నిట్లో AMOLED ఉంది.","show":1,"mood":"think"}]})
S.append({"kind":"big","kicker":"SAME PHONE · LAUNCH vs TODAY","title":"తొమ్మిది నెలల్లో **₹9,000** ఎక్కువ","items":[["₹18,999","launch · Mar 2026 (Beebom, ETV Bharat)"],["₹27,999","today · Flipkart, Dec 22"]],
 "image":im("v_banner.jpg"),
 "beats":[
  {"say":"ఇప్పుడు ఆ shock మళ్ళీ. March లో, 6 GB variant ధర, ₹18,999.","show":1,"mood":"point"},
  {"say":"ఈ రోజు, అదే variant, ₹27,999.","show":2,"mood":"wow"},
  {"say":"phone చెడ్డది కాదు. కానీ ₹28,000 కి, LCD screen, ఎందుకు? అదే ధరకి, AMOLED, 9,000 mAh ఉన్న POCO X8 వస్తుంది. నా verdict, ఈ ధరకి, wait.","mood":"oops","bubble":"ఈ ధరకి: WAIT"}]})
S.append({"kind":"chapter","num":"!!","title":"Trap: Redmi 17 5G","sub":"₹24,970 · HD+ screen",
 "beats":[{"say":"ఇప్పుడు trap. తక్కువ ధర అని, చాలామంది కొనే phone. Redmi 17 5G.","mood":"oops"}]})
S.append({"kind":"story","kicker":"REDMI 17 5G · MI.COM/IN","title":"Snapdragon 4 Gen 5 · **HD+ 720p**","meta":"05 / 05 · Source: Xiaomi India + Xiaomi global spec sheet",
 "images":[im("m_colors.jpg","Redmi 17 5G"),im("m_disp.jpg","6.9\" HD+ · 120Hz"),im("m_batt.jpg","7,900 mAh")],
 "beats":[
  {"say":"Flipkart లో, 6 GB, 128 GB variant, ₹24,970.","show":1,"mood":"point"},
  {"say":"chip, Snapdragon 4 Gen 5. ఇది entry level chip. screen, 6.9 inch, కానీ HD plus. అంటే, 720p మాత్రమే.","show":2,"mood":"think"},
  {"say":"battery మాత్రం, India లో 7,900 mAh, 45 watt charger box లోనే. IP64. Updates, నాలుగు సంవత్సరాలు OS, ఆరు సంవత్సరాలు security అని Xiaomi చెప్తోంది.","show":3,"mood":"point"},
  {"say":"కానీ ₹3,000 ఎక్కువ పెడితే, POCO X8 లో, 1.5K AMOLED, బలమైన chip, ఇంకా పెద్ద battery. ₹25,000 కి, HD screen, entry chip, వద్దు.","mood":"oops","bubble":"ఈ ధరకి: VADDA"}]})
S.append({"kind":"bars","kicker":"TODAY'S PRICES · FLIPKART · DEC 22, 2026","title":"ఒక్క చూపులో **ధరలు**","fmt":"inr",
 "bars":[["Redmi 17 5G (6+128)",24970],["POCO X8 (6+128)",27999],["Nothing Phone (4b) (6+128)",27999],["vivo T5x (6+128)",27999],["realme P4 Power (8+128)",29999]],
 "note":"Flipkart.com product pages, checked Dec 22, 2026 · bank offers వేరు · ధరలు రోజూ మారుతాయి",
 "beats":[
  {"say":"సరే, ఐదు phones, ఈ రోజు ధరలు, ఒక్క చూపులో.","mood":"point"},
  {"say":"Redmi 17, ₹24,970. POCO X8, Nothing 4b, vivo T5x, మూడూ ₹27,999.","show":4,"mood":"point"},
  {"say":"realme P4 Power, ₹29,999. bank offers తో ఇంకా తగ్గుతాయి, కానీ అది మీ card మీద ఆధారపడుతుంది.","show":5,"mood":"think"}]})
S.append({"kind":"bullets","kicker":"WHO SHOULD BUY WHAT","title":"మీకు **ఏది?**",
 "items":["4-5 years వాడతారు, value కావాలి → **POCO X8**","Battery, 8 GB RAM, ultra wide → **realme P4 Power**","Design + clean software → **Nothing Phone (4b)**","vivo T5x → ధర తగ్గే వరకు **WAIT**","Redmi 17 5G ₹25k కి → **VADDA**"],
 "beats":[
  {"say":"ఇప్పుడు, మీకు ఏది సరిపోతుందో, ఒక్కొక్క line లో.","mood":"talk"},
  {"say":"phone ని నాలుగైదు సంవత్సరాలు వాడతారు, value కావాలి అంటే, POCO X8.","show":1,"mood":"point"},
  {"say":"రెండు రోజుల battery, ఎక్కువ RAM, ultra wide camera కావాలంటే, realme P4 Power.","show":2,"mood":"point"},
  {"say":"design, clean software ముఖ్యం అంటే, Nothing Phone 4b.","show":3,"mood":"point"},
  {"say":"vivo T5x, ధర తగ్గే వరకు wait. Redmi 17, ఈ ధరకి వద్దు.","show":5,"mood":"oops"}]})
S.append({"kind":"steps","kicker":"ORDER CHECKLIST","title":"Order చేసే ముందు **3 checks**",
 "items":["Variant: 6 GB or 8 GB? ధర ఆ variant దేనా?","Launch price తో పోల్చండి, MRP కాదు","Seller, warranty, Flipkart + Amazon రెండూ"],
 "beats":[
  {"say":"Order చేసే ముందు, మూడు checks.","mood":"talk","cam":"wide"},
  {"say":"మొదటిది, variant. మీరు చూసిన ధర, 6 GB దా, 8 GB దా. cart లో ఒకసారి చూడండి.","show":1,"mood":"point","cam":"wide"},
  {"say":"రెండోది, MRP discount చూసి deal అనుకోకండి. launch ధరతో పోల్చండి.","show":2,"mood":"oops","cam":"wide"},
  {"say":"మూడోది, seller, warranty. ఇవి December 22 ధరలు. రోజూ మారుతాయి, Flipkart, Amazon రెండూ చూసి కొనండి.","show":3,"mood":"think","cam":"wide"}]})
S.append({"kind":"hero","kicker":"KONALA? VADDA? · MY PICK · DEC 2026","title":"నేను అయితే: **POCO X8**",
 "images":[im("p_orange.jpg","₹27,999 · Flipkart, Dec 22"),im("p_glass.jpg","1.5K AMOLED"),im("p_water.jpg","IP69K")],
 "items":["9,000 mAh · 67W","1.5K AMOLED","4 OS + 6 security"],
 "beats":[
  {"say":"ఇప్పుడు నా verdict. కొనాలా, వద్దా?","mood":"wow","gesture":"point"},
  {"say":"₹30,000 లోపు, నేను అయితే, POCO X8 కొంటాను. ₹27,999 కి, 1.5K AMOLED, 9,000 mAh, IP69K, ఎక్కువ సంవత్సరాల updates. ఈ సంవత్సరం, ధర తగ్గిన అరుదైన phone కూడా.","show":1,"mood":"happy","gesture":"thumbs"},
  {"say":"₹2,000 extra పెట్టగలిగితే, 8 GB RAM, పెద్ద battery తో realme P4 Power. vivo T5x, wait. Redmi 17, ఈ ధరకి వద్దు.","show":3,"mood":"point"},
  {"say":"ఇది hands on review కాదు. official specs, ఈ రోజు ధరల మీద, నా లెక్క.","mood":"talk"}]})
S.append({"kind":"outro","title":"మీ phone model ఏంటి? **Comment చేయండి**","sub":"youtube.com/@KonalaVadda",
 "beats":[
  {"say":"అయితే, మీ ఇప్పటి phone model ఏంటి? మీ budget ఎంత? comment లో చెప్పండి. next guide లో, కొన్ని comments కి reply ఇస్తాను.","mood":"happy"},
  {"say":"Links, sources అన్నీ description లో ఉన్నాయి. ధరలు మారుతాయి, కొనే ముందు check చేయండి.","mood":"point"},
  {"say":"budget ఇంకా తక్కువ అంటే, ₹20,000 లోపు best phones video చూడండి. ఇలాంటి guides అన్నీ, Budget Buying Guides playlist లో ఉంటాయి.","mood":"point"},
  {"say":"ఇలాంటి clear verdicts కోసం, Konala Vadda channel ని subscribe చేయండి.","mood":"happy"}]})
V={"out":OUT,"format":"landscape","theme":"konala","cohost":False,"brand":"KONALA VADDA?","segment":"BUYING GUIDE",
 "site":"youtube.com/@KonalaVadda","lid":{"text":"?","color":"#FFC83D"},"lang":"te","tts":"indicf5","captions":True,"music":True,
 "thumb":{"text":"UNDER ₹30,000","text2":"ఏ phone కొనాలి?","tag":"BUYING GUIDE","mood":"wow","pose":"point","image":f"{IMG}/n_blue_cut.png"},
 "scenes":S}
if VOICE: V["voice_files"]=VOICE
import os; json.dump(V,open(os.environ.get('JSON_OUT',OUT.replace('.mp4','.json')),'w'),ensure_ascii=False,indent=1)
print(len(S),'scenes',sum(len(s['beats']) for s in S),'beats', sum(len(b['say']) for s in S for b in s['beats']),'chars')
