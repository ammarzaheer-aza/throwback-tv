import json
# Episodes in the order they should play: show|video id|length|episode   (|start second for the second half of a long one)
# After its last episode a show goes back to its first.
L="""Suite Life on Deck|6rRIF01z-t0|22:46|S1 E1 The Suite Life Sets Sail
Suite Life on Deck|3NN2jkbfP-0|22:34|Can You Dig It?
Wizards of Waverly Place|ShMlaWwLDio|22:34|S1 E1 Crazy Ten Minute Sale
Wizards of Waverly Place|RjiBgXzqNi4|22:31|S1 E2 First Kiss
Wizards of Waverly Place|i2KPhkdJLY4|22:32|S1 E3 Drowned in a Chocolate Fountain
Wizards of Waverly Place|qgvWpLx1qAg|22:34|S1 E4 New Employees
Wizards of Waverly Place|jkgKqkHgyRk|22:34|S1 E5 Disenchanted Evening
Wizards of Waverly Place|isTwx2V_2IM|22:16|S1 E6 Can't Always Get What You Carpet
Wizards of Waverly Place|fnVtCVJGDJ0|22:32|S1 E7 Alex's Choice
Wizards of Waverly Place|3lWIOx5qPEE|21:57|S1 E8 Curb Your Dragon
Wizards of Waverly Place|gJjUtlUPxLQ|22:32|S1 E9 Movies
Wizards of Waverly Place|-6GpD0NFovk|22:33|S1 E10 Pop Me and We Both Go Down
Wizards of Waverly Place|avJ2SBfsUq4|22:32|S1 E11 Potion Commotion
Wizards of Waverly Place|C_7AAINbvro|22:32|S1 E12 Justin's Little Sister
Wizards of Waverly Place|-09dM-lIgtg|22:32|S1 E13 Wizard School, Part 1
Wizards of Waverly Place|b_1xatDoj5c|22:31|S1 E14 Wizard School, Part 2
Wizards of Waverly Place|0QtMljfpM70|22:32|S1 E15 The Supernatural
Wizards of Waverly Place|aKVK6sKP3Eg|22:34|S1 E16 Alex In The Middle
Wizards of Waverly Place|gNRTI7Ft7dU|22:32|S1 E17 Report Card
Wizards of Waverly Place|2UXH4gdXUgQ|22:32|S1 E18 Credit Check
Wizards of Waverly Place|9-XCyWIGfg8|22:32|S1 E19 Alex's Spring Fling
Wizards of Waverly Place|AVS20MjvXFo|22:32|S1 E20 Quinceanera
Wizards of Waverly Place|gP7AlgRKqTA|22:32|S1 E21 Art Museum Piece
Wizards of Waverly Place|Q3PbNGxj4Zk|23:17|S2 E19 Don't Rain on Justin's Parade
Hannah Montana|rM5PVkQIB0M|23:46|S1 E1 Lilly, Do You Want to Know a Secret?
Hannah Montana|xvj-fNOVJbo|22:51|Wherever I Go, Part 1
Hannah Montana|xvj-fNOVJbo|22:52|Wherever I Go, Part 2|1371
iCarly|A8Rqa2-wQeo|22:21|iSaved Your Life
iCarly|oKTEPSD0m0U|21:06|iParty with Victorious
iCarly|NQnH5n2UhNQ|22:32|iGo One Direction
Stuck in the Middle|1WKZtToh-fk|23:33|S1 E1 Stuck in the Middle
Stuck in the Middle|WMha3o0MI5A|21:48|S1 E2 Stuck in the Sweet Seat
Stuck in the Middle|nNDhdHbL518|22:48|S1 E3 Stuck with a Guy on the Couch
Stuck in the Middle|1Xwv1uHa7KA|21:08|S1 E4 Stuck at the Movies
Stuck in the Middle|MNyefF3q6xE|21:33|S1 E5 Stuck in the Block Party
Stuck in the Middle|nPvX0KarghA|23:33|S1 E6 Stuck in the Slushinator
Stuck in the Middle|WHxJikNfhDo|21:48|S1 E7 Stuck in the Mother's Day Gift
Stuck in the Middle|F5aGZG9kRtg|22:33|S1 E8 Stuck in Harley's Comet
Stuck in the Middle|WtKCtzTyBw4|23:03|S1 E9 Stuck with Mom's New Friend
Stuck in the Middle|jMpkc4N1dd8|23:33|S1 E10 Stuck with My Sister's Boyfriend
Stuck in the Middle|T97EKUImjo8|23:03|S1 E11 Stuck with a Winner
Stuck in the Middle|68AW12_Psj0|23:18|S1 E12 Stuck with No Rules
Stuck in the Middle|csrBm9evBBo|23:18|S1 E13 Stuck in the Harley Car
Stuck in the Middle|J6QzqgWC7Po|21:33|S1 E14 Stuck in Lockdown
Stuck in the Middle|5hAD7LSW4RA|23:03|S1 E15 Stuck Without a Ride
Stuck in the Middle|AFpAL33Shfs|22:33|S1 E16 Stuck in the Quinceanera
Stuck in the Middle|k0MVkYEGbUo|22:18|S1 E17 Stuck in the Diaz of Our Lives
Stuck in the Middle|a6K9Vtr24SA|22:03|Stuck in a Merry Scary
Lab Rats|ACP_eDBmIdg|22:03|Commando App
Lab Rats|ju8_YZcaLj4|21:36|S3 E11 Cyborg Shark Attack
Austin & Ally|Gqgh7WQYKDw|26:01|S1 E1 Rockers & Writers
Austin & Ally|yf4by_mdDSM|24:34|Duets & Destiny
Big Time Rush|mIS-7M3nSqs|22:18|S2 E8 Big Time Christmas
Big Time Rush|D38h9yNzkW0|22:23|S2 E27 Big Time Secret
Big Time Rush|ymvXxyPf2aI|21:33|S4 E6 Big Time Tour Bus
Girl Meets World|3lOpF6Sm4nU|22:18|S1 E1 Girl Meets World
Girl Meets World|lPLpihgBUbo|22:48|Girl Meets a Christmas Maya
Liv and Maddie|LDv4SxlAO9k|23:18|S1 E1 Twin-A-Rooney
Liv and Maddie|WuOpfQ9idPs|23:18|Rate-A-Rooney
K.C. Undercover|9KxxI9niey8|29:02|S1 E1 Pilot
K.C. Undercover|WBiRbqfosuk|25:21|The Final Chapter
Dog with a Blog|It-DH5EKpSM|21:15|S1 E1 Stan of the House
Dog with a Blog|5ddlr3bK67g|22:35|Stan's Secret Is Out"""
A="""Phineas and Ferb|fLWBx37eKBM|22:31|S1 E1 Rollercoaster
Phineas and Ferb|NNOkMRw78t8|22:31|S1 E2 The Backyard Beach Episode
Phineas and Ferb|467GFAwZvR4|22:31|S1 E3 S'winter
Phineas and Ferb|fRm09idULbg|22:31|S1 E4 Flop Starz
Phineas and Ferb|lXW1g38ylOw|22:31|S1 E5 Lights, Candace, Action!
Phineas and Ferb|Ov4hnz8Yy8k|22:31|S1 E6 Get That Bigfoot Outa My Face!
Phineas and Ferb|iiTMAYiT4E8|22:30|S1 E7 It's About Time!
Phineas and Ferb|UrU4S7tobGU|22:52|S1 E8 Toy to the World
Phineas and Ferb|YXXuTj1YLfA|22:31|S1 E9 One Good Scare Ought To Do It!
Phineas and Ferb|ww8flWMKTJ8|22:30|S1 E10 Hard Day's Knight
Phineas and Ferb|ezkQfjz7Ltw|22:30|S1 E11 Mom's Birthday Episode
Phineas and Ferb|1gwSbmWjVBY|22:31|S1 E12 Run Away Runway
Phineas and Ferb|24Sh4VDieRE|22:31|S1 E13 It's a Mud, Mud, Mud, Mud World
Phineas and Ferb|3tMaQ18Scy0|22:31|S1 E15 Ready for the Bettys
Phineas and Ferb|FsnDrcXdKUg|22:31|S1 E16 Phineas and Ferb Get Busted
Phineas and Ferb|B5qjkFAXDO8|22:31|S1 E17 Greece Lightning
Phineas and Ferb|h1oUZ24FD2A|22:31|S1 E18 The Best Lazy Day Ever
Phineas and Ferb|uMMoWbnYEIo|22:31|S1 E19 Boyfriend From 27,000 B.C.
Phineas and Ferb|iraPeWP90JQ|22:31|S1 E20 Put that Putter Away
Phineas and Ferb|Hf9SI76pRbQ|22:31|S1 E21 Traffic Cam Caper
Phineas and Ferb|lgyeqcDXarc|22:31|S1 E22 The Monster of Phineas-n-Ferbenstein
Phineas and Ferb|UUSb9XwvX9Y|22:31|S1 E23 Unfair Science Fair
Phineas and Ferb|HsWyHRfNfEM|22:31|S1 E24 Out to Launch
Phineas and Ferb|sVHwavuJ_o0|22:31|S1 E25 Got Game?
Gravity Falls|o2E2wLm_LlY|21:03|S1 E1 Tourist Trapped
Gravity Falls|vvgGISTij8Q|21:32|S1 E2 The Legend of the Gobblewonker
Gravity Falls|RFD_Zh3C7bg|21:54|S1 E3 Headhunters
Gravity Falls|zRxlL8Dx0lI|22:18|S1 E4 The Hand That Rocks the Mabel
Gravity Falls|ZWDASfJxOMk|20:26|S1 E5 The Inconveniencing
Gravity Falls|TNKmB5p8irI|22:33|S1 E6 Dipper vs. Manliness
Gravity Falls|B-3rQ1dL2og|22:33|S1 E7 Double Dipper
Gravity Falls|DEjQK3vU0Hw|21:33|S1 E8 Irrational Treasure
Gravity Falls|b-44BWPa_8k|22:33|S1 E9 The Time Traveler's Pig
Gravity Falls|yv9tsvrZMU4|22:33|S1 E10 Fight Fighters
Gravity Falls|E0jwGBtugK0|22:03|S1 E11 Little Dipper
Gravity Falls|-SNEwiG98SM|22:33|S1 E12 Summerween
Gravity Falls|J7jzSA17skU|21:33|S1 E13 Boss Mabel
Gravity Falls|UdGZf8Xm2qc|22:33|S1 E14 Bottomless Pit!
Gravity Falls|Jt4CsE-gmyQ|21:33|S1 E15 The Deep End
Gravity Falls|Ds4iNL9tlW0|21:33|S1 E16 Carpet Diem
Gravity Falls|yfkp_O9lGY0|21:33|S1 E17 Boyz Crazy
Gravity Falls|k6S8EoLa5Wg|22:18|S1 E18 Land Before Swine
Gravity Falls|DjpXZbF-qrg|22:23|S1 E19 Dreamscaperers
Gravity Falls|VMMhwsHDh00|24:03|S1 E20 Gideon Rises
Ultimate Spider-Man|_879X68fBL4|22:05|S1 E1 Great Power
Ultimate Spider-Man|FP2KOrC9zLU|22:06|S1 E2 Great Responsibility
Ultimate Spider-Man|V1z3u2Gq6Wo|22:07|S1 E3 Doomed
Ultimate Spider-Man|IF7u_LMiuhQ|22:06|S1 E4 Venom
Ultimate Spider-Man|JplmRiaKCvU|22:06|S1 E5 Flight of the Iron Spider
Ultimate Spider-Man|noJfvPoP5ks|22:06|S1 E6 Why I Hate the Gym
Ultimate Spider-Man|eA58tCNuIiA|22:07|S1 E7 Exclusive
Ultimate Spider-Man|DhXxStNS3WE|22:07|S1 E9 Field Trip
Ultimate Spider-Man|gPZCk3ZcfHA|22:06|S1 E10 Freaky
Ultimate Spider-Man|S82A5c1K1jI|22:06|S1 E11 Venom Attack
Ultimate Spider-Man|j66SuxLCheQ|22:06|S1 E12 Me Time
Ultimate Spider-Man|W7z2gzH4Vxk|22:06|S1 E14 Awesome
Ultimate Spider-Man|lR0sD_wjmHs|22:07|S1 E15 For Your Eye Only
Ultimate Spider-Man|sXW03N1LY3U|22:06|S1 E17 Snow Day
Ultimate Spider-Man|-8gi1zfjnBE|22:06|S1 E20 Run Pig Run
Ultimate Spider-Man|E1IKIi3zxnA|22:06|S1 E21 I Am Spider-Man
Ultimate Spider-Man|XJZTrvm1Mbs|22:06|S1 E22 The Iron Octopus
Ultimate Spider-Man|UOW5K1agzoI|22:06|S1 E23 Not a Toy
Ultimate Spider-Man|yLcHLBNrdG8|22:07|S1 E26 The Rise of the Goblin
Ultimate Spider-Man|hVzR_Bd7ifo|22:06|S2 E2 Electro
Ultimate Spider-Man|Z7Gf_xcMvwo|22:07|S2 E6 The Sinister Six
Ultimate Spider-Man|ETGFBdolLC4|22:09|S2 E12 Itsy Bitsy Spider-Man
Ultimate Spider-Man|PbM7mQ7S6Gw|22:08|S3 E2 The Avenging Spider-Man: Part One
Ultimate Spider-Man|CmuOWbSocJA|22:08|S3 E4 Agent Venom
Ultimate Spider-Man|-zHgcy9Ga1Q|22:08|S3 E6 The Next Iron Spider
Ultimate Spider-Man|rwp384TLmKs|22:08|S3 E8 The Savage Spider-Man
Ultimate Spider-Man|CK_JRKHLC_s|22:08|S3 E11 Nightmare on Christmas
Ultimate Spider-Man|kuvkIVOYyts|22:08|S3 E12 The Spider-Verse: Part One
Ultimate Spider-Man|cyM6PfeqeFM|22:08|S3 E17 The Rampaging Rhino
Ultimate Spider-Man|UcunaBR2p6Q|22:09|S3 E20 Inhumanity
Ultimate Spider-Man|5DqVA-xzr5o|22:09|S3 E23 Contest of Champions: Part One
Ultimate Spider-Man|3eIuHL5Cwgs|22:08|S4 E2 Hydra Attacks - Part 2
Ultimate Spider-Man|mH0oh9I3q40|22:08|S4 E9 Force of Nature
Ultimate Spider-Man|bPwQLpCtE94|22:08|S4 E12 Agent Web
Ultimate Spider-Man|9n01CNuOu80|22:08|S4 E24 The Moon Knight Before Christmas
Ultimate Spider-Man|a6Rge_XVCz8|22:09|S4 E26 Graduation Day, Part 2
Kick Buttowski|FzcJEXuS_go|22:04|S1 E1
Transformers Prime|dGERPeMDFT0|22:02|S1 E1
Transformers Prime|yDmZzhwbGkE|22:03|S1 E2
Transformers Prime|xQHfpybjX5U|22:05|S1 E3
Transformers Prime|KVmPaETgE_M|22:03|S1 E4
Transformers Prime|ytgXQuVYIdc|22:04|S1 E5
Transformers Prime|Ph1kmgfPcEw|22:02|S1 E6
Transformers Prime|Odf6Si4u-Pw|22:03|S1 E7
Transformers Prime|SZFHhUsmPZY|22:02|S1 E8
Transformers Prime|9BNoDmejVIc|21:57|S1 E10
Transformers Prime|xdTp961BQOY|22:01|S1 E11
Transformers Prime|c4RTt7Y0xFU|22:00|S1 E12
Transformers Prime|878PiwJGWFk|22:02|S1 E13
Transformers Prime|3ciEoRi74IM|22:02|S1 E14
Transformers Prime|pFnoQ5cbpT0|22:02|S1 E15
Transformers Prime|IjCNgXZ-Xvo|22:01|S1 E16
Transformers Prime|RNdAbUSFKQo|22:02|S1 E17
Transformers Prime|LHQQGpAbTKY|22:01|S1 E18
Transformers Prime|_sCXQEuHFig|22:02|S1 E19
Transformers Prime|Zu774bi6z0U|22:02|S1 E20
Transformers Prime|P4u0ipI5qIo|22:02|S1 E21
Transformers Prime|Psx88IBpLi4|22:01|S1 E22
Transformers Prime|tETYBjBajpA|22:01|S1 E23
Transformers Prime|P1_NXQ0WYyQ|22:01|S1 E24
Transformers Prime|rQq2Pso2he0|22:18|S1 E25
Transformers Prime|fSSkRCnoBKA|22:18|S1 E26
Transformers Prime|vAhAhdr7eBM|22:01|S2 E1
Transformers Prime|vxf57NAHhu4|22:03|S2 E2
Transformers Prime|jr-95ohnbnU|22:03|S2 E3
Transformers Prime|O9DbMo0uxwc|22:01|S2 E4
Transformers Prime|RR_DwyQRIkc|22:03|S2 E5
Transformers Prime|itKth8Ac7lY|22:02|S2 E6
Transformers Prime|ECmgR8eEB7s|22:01|S2 E7
Transformers Prime|-jzxW6lALfs|22:04|S2 E8
Transformers Prime|l985DOX524M|22:03|S2 E9
Transformers Prime|3kr9dLdsSBU|22:03|S2 E10
Transformers Prime|WKD9GaH0Pso|22:02|S2 E11
Transformers Prime|_WbvWgHA_Mo|22:04|S2 E12
Transformers Prime|fRGyFzOeR3g|22:03|S2 E13
Transformers Prime|1ZBJe3YsZ_k|22:01|S2 E14
Transformers Prime|zKbBAPlRDIg|22:04|S2 E15
Transformers Prime|XrhW1gMPBKA|22:03|S2 E16
Transformers Prime|I7WdJYoKsLs|22:03|S2 E17
Transformers Prime|PFrkK4ObNEw|22:02|S2 E18
Transformers Prime|HbJOeakYG1Y|22:03|S2 E19
Transformers Prime|ZMdJ_KnD1Dw|22:03|S2 E20
Transformers Prime|MD5jgCMhKfY|22:02|S2 E21
Transformers Prime|BwLm59UmKrw|22:03|S2 E22
Transformers Prime|fJNicZo9mYE|22:03|S2 E23
Transformers Prime|XpEC5I0h8-g|22:03|S2 E24
Transformers Prime|MMbNsEbisjQ|22:03|S2 E25
Transformers Prime|VEl-H0ZAfFg|22:01|S2 E26
American Dragon: Jake Long|X168JZOhZe4|22:34|S1 E1 Old School Training
American Dragon: Jake Long|lVV6M8ZPnoQ|22:34|The Hong Kong Longs
Ben 10|lei5bqds-xQ|22:28|S1 E1 And Then There Were 10
Ben 10|XqqgXszuxDs|21:40|S1 E7 Kevin 11
Ben 10|rgZnPtTz9UA|21:46|S2 E13 Back with a Vengeance
Ben 10|bOqEyprc_KY|21:55|S3 Merry Christmas
SpongeBob|DWcL4yEx2Cs|46:28|Wrecking Homes in Bikini Bottom
SpongeBob|GRauxxvMCEs|46:28|Locked In at the Krusty Krab
SpongeBob|WFgke8t5OyU|47:49|Best Fry Cook Ever
Teen Titans|AoIaElLldhM|22:45|S3 Haunted
Adventure Time|35uAzkqTyp4|21:32|S1 Slumber Party Panic, Trouble in Lumpy Space
Adventure Time|3g2blKKJIPQ|21:16|S3 Conquest of Cuteness, Dad's Dungeon
Adventure Time|aCPs71F7wvM|21:46|S8 Broke His Crown, The Light Cloud
Adventure Time|5YE75jIeeII|24:06|S10 The Wild Hunt, Gumbaldia"""
# The order the shows come on, over and over. Each time a show comes on it plays its next episode.
LN="""Suite Life on Deck|Wizards of Waverly Place|Hannah Montana|iCarly|Stuck in the Middle|Lab Rats|Austin & Ally|Big Time Rush|Wizards of Waverly Place|Girl Meets World|Liv and Maddie|Stuck in the Middle|K.C. Undercover|Dog with a Blog"""
AN="""Phineas and Ferb|Gravity Falls|Ultimate Spider-Man|Kick Buttowski|Transformers Prime|American Dragon: Jake Long|Ben 10|SpongeBob|Phineas and Ferb|Gravity Falls|Ultimate Spider-Man|Teen Titans|Transformers Prime|Adventure Time"""
def secs(t):
    m,s=map(int,t.split(":"));return m*60+s
def parse(block):
    out=[]
    for line in block.split("\n"):
        f=line.split("|");out.append([f[0],f[1],secs(f[2]),int(f[4]) if len(f)>4 else 0,f[3]])
    return out
# Single ads cut from the four videos below, one per mid-episode break: name|video id|start|end (seconds)
C="""Beethoven's 3rd|m-xaEYyszgs|5.5|35
Suite Life on Deck website|m-xaEYyszgs|170.5|215
Brian O'Brian|m-xaEYyszgs|248|277
Radio Disney: Camp Rock, Tuesday|m-xaEYyszgs|277.5|292
My Date with the President's Daughter|m-xaEYyszgs|302.5|332
Totally New Year|m-xaEYyszgs|332.5|362
Hannah Montana, Next Monday|rIfw32Rpieo|15.5|60
Phineas and Ferb, Fridays|rIfw32Rpieo|165.5|180
Wizards on mobile|rIfw32Rpieo|181|225
Zack and Cody website|rIfw32Rpieo|236|280.5
Radio Disney: Camp Rock, Tomorrow|rIfw32Rpieo|411|425.5
Beethoven's Big Break|rIfw32Rpieo|426|455.5
Suite Life on Deck, Friday|SJVFOyMG9oM|15.5|45
Minutemen|SJVFOyMG9oM|165.5|180
Sonny with a Chance premiere|SJVFOyMG9oM|180.5|225
Dadnapped website|SJVFOyMG9oM|236|265.5
Toon Disney Big Movie Weekend|SJVFOyMG9oM|396|410.5
Hannah Montana, Every Day|SJVFOyMG9oM|411|440.5
Disney Channel photos|SJVFOyMG9oM|446|455.5
Triple Crown of Comedy|qWchYUPlibA|15.5|60
Aaron Stone|qWchYUPlibA|150.5|180
Wizards of Waverly Place, Next Sunday|qWchYUPlibA|190.5|220
Sonny with a Chance, Sundays|qWchYUPlibA|231|275
Hannah Montana, February 16|qWchYUPlibA|276|305.5
Jonas Brothers 3D|qWchYUPlibA|306|365.5
State Farm|qWchYUPlibA|406|420.5
Night of Stars|qWchYUPlibA|421|450.5
Phineas and Ferb: Perry|qWchYUPlibA|583|627.5
Narnia on Disney XD|qWchYUPlibA|628|657.5
Princess Diaries 2|qWchYUPlibA|658|687.5
Sonny with a Chance, Next Sunday|qWchYUPlibA|698.5|728
Hatching Pete|qWchYUPlibA|728.5|758"""
def num(t):
    return float(t) if "." in t else int(t)
def clips(block):
    return [[f[1],num(f[2]),num(f[3])] for f in (line.split("|") for line in block.split("\n"))]
ADS=[["m-xaEYyszgs",368],["rIfw32Rpieo",461],["SJVFOyMG9oM",457],["qWchYUPlibA",930]]
html='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="referrer" content="strict-origin-when-cross-origin"><meta name="robots" content="noindex"><meta name="theme-color" content="#123a9c"><title>Throwback TV</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Asap+Condensed:wght@500;700&family=Passion+One:wght@400;700&display=swap">
<style>
/* --bg and --rib change with the show, the way each 2009 bumper had its own card and ribbon colour. */
:root{--bg:#123a9c;--rib:#ffd21f;--title:"Passion One",Impact,"Arial Narrow Bold",sans-serif;--text:"Asap Condensed","Arial Narrow","Segoe UI",sans-serif;
--toys:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='260' height='260' fill='none' stroke='%23fff' stroke-width='5' stroke-linecap='round' stroke-linejoin='round' opacity='.09'%3E%3Cg transform='rotate(-12 60 70)'%3E%3Crect x='28' y='52' width='66' height='46' rx='10'/%3E%3Cpath d='M61 52 44 26M61 52 84 22'/%3E%3C/g%3E%3Cpath d='m190 34 8 17 19 2-14 13 4 19-17-10-17 10 4-19-14-13 19-2z'/%3E%3Ccircle cx='206' cy='172' r='30'/%3E%3Ccircle cx='206' cy='172' r='11'/%3E%3Cpath d='M24 196c18-26 34 22 52-4s34 22 52-4'/%3E%3Cpath d='m122 130 5 10 11 1-8 8 2 11-10-6-10 6 2-11-8-8 11-1z'/%3E%3C/svg%3E")}
*{box-sizing:border-box}[hidden]{display:none!important}
html{background:var(--bg)}
body{margin:0;min-height:100dvh;background:var(--toys) var(--bg);color:#fff;font:500 17px/1.3 var(--text);transition:background-color .7s;-webkit-text-size-adjust:100%}
h1,p,ol{margin:0;padding:0}
#tv{display:grid;--v:clamp(54vw,(100dvh - 262px)*16/9,100vw - 330px);grid-template-columns:var(--v) minmax(0,1fr)}
#screen{position:relative;overflow:hidden;aspect-ratio:16/9;background:#000}
#screen iframe,#player{display:block;width:100%;height:100%;border:0}
/* Bumper */
#off{position:absolute;inset:0;overflow:hidden;container-type:size;background:var(--toys) var(--bg)}
#off svg{position:absolute;left:0;bottom:0;width:100%;height:100%;overflow:visible}
#words{position:absolute;right:6cqw;top:9cqh;width:62cqw;text-align:right}
#small{font:400 7.5cqh/1 var(--title);color:var(--rib)}
#big{font:700 17cqh/.88 var(--title);text-wrap:balance}
.rib{fill:none;stroke:var(--rib);stroke-width:21;stroke-linecap:round;stroke-linejoin:round}
.fold{fill:none;stroke:#0003;stroke-width:5;stroke-linecap:round;stroke-linejoin:round;transform:translateY(5px)}
.go .fly{stroke-dasharray:1;animation:draw 1.15s cubic-bezier(.5,.1,.3,1) both}
.go .ear{stroke-dasharray:1;animation:draw .3s 1s ease-out both}
.go .knob{animation:pop .3s 1.2s cubic-bezier(.3,1.8,.5,1) both;transform-box:fill-box;transform-origin:center}
.go #words{animation:toss .55s .5s cubic-bezier(.2,1.3,.4,1) both}
@keyframes draw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}
@keyframes pop{from{transform:scale(0)}}
@keyframes toss{from{transform:translateX(75cqw) rotate(5deg)}}
@media(prefers-reduced-motion:reduce){#off *{animation:none!important}body{transition:none}}
/* Card beside the picture */
#card{display:flex;flex-direction:column;min-width:0;padding:16px clamp(18px,2vw,34px) 18px}
#brand{display:flex;margin-bottom:10px;align-items:center;gap:9px;font:400 23px/1 var(--title)}#brand svg{width:38px;height:36px;overflow:visible}
#tag{margin-top:auto;font:400 27px/1 var(--title);color:var(--rib)}
#now{font:700 clamp(40px,4.3vw,76px)/.88 var(--title);text-wrap:balance;overflow-wrap:break-word}
#ep{margin-top:9px;font-size:19px;line-height:1.15}#track{height:9px;margin:14px 0 8px;border-radius:9px;background:#0004;overflow:hidden}#fill{height:100%;width:0;border-radius:9px;background:var(--rib)}
#soon{margin-top:10px;font:400 27px/1 var(--title);color:var(--rib)}.tuned #next:not(.say){display:none}#later{list-style:none;margin:4px 0 auto}#later li{display:flex;gap:12px;align-items:baseline;padding:3px 0;font:400 23px/1.05 var(--title)}
#later b{flex:none;width:78px;font:700 17px/1 var(--text);color:var(--rib)}
#keys{display:grid;grid-template-columns:1fr 1fr;gap:9px;margin-top:14px}
button{font:inherit;color:inherit;cursor:pointer;-webkit-tap-highlight-color:transparent}
#keys button{min-height:50px;padding:8px 12px;border:0;border-radius:14px;background:#0004;font:400 23px/1 var(--title)}
#keys button:hover{background:#0006}
#keys button[aria-pressed=true]{background:var(--rib);color:#14143c}
#keys #full{grid-column:1/-1;min-height:36px;background:none;box-shadow:inset 0 0 0 2px #fff6;font-size:19px}
:focus-visible{outline:3px solid #fff;outline-offset:3px}
/* Guide */
#guide{grid-column:1/-1;min-width:0;padding:10px 0 14px;background:#0003}
#head{display:flex;align-items:center;justify-content:space-between;padding:0 18px 6px}#head h2{margin:0;font:400 25px/1 var(--title)}
#head button{width:44px;height:36px;margin-left:8px;border:0;border-radius:11px;background:#0004;font-size:17px}#head button:hover{background:#0006}
#scroll{overflow-x:auto;scrollbar-color:#fff8 transparent;scrollbar-width:thin}
.row{display:flex;width:max-content;margin-bottom:5px}
.ch{position:sticky;left:0;z-index:2;flex:none;width:112px;margin:0;padding:0 8px 0 18px;border:0;background:linear-gradient(#0003,#0003) var(--bg);text-align:left;font:400 20px/1 var(--title)}
button.ch[aria-pressed=true]{color:var(--rib)}
.line{position:relative;flex:none;height:60px}.axis .line{height:22px}
.tick{position:absolute;top:0;font:700 15px/1.3 var(--text);white-space:nowrap}
.show{position:absolute;top:0;bottom:0;overflow:hidden;padding:10px 11px;border-radius:12px;background:var(--b);font:400 19px/1.15 var(--title);white-space:nowrap;text-overflow:ellipsis}
.show span{display:block;margin-bottom:2px;font:700 15px/1.1 var(--text);color:var(--r)}
.show.on{box-shadow:inset 0 0 0 3px var(--r)}
.mark{position:absolute;bottom:-3px;margin-left:-8px;border:8px solid transparent;border-top:11px solid #fff;border-bottom:0}
#list{display:none}
/* Phone, upright: picture stays on top, everything else scrolls under it */
@media(max-width:760px),(orientation:portrait) and (max-width:1100px){
 #tv{display:block}
 #screen{position:sticky;top:0;z-index:5}
 #small{font-size:9cqh}#big{font-size:19cqh}#words{width:66cqw}
 #card{padding:16px 16px 18px}#brand,#soon,#later{display:none}#keys #full{min-height:48px}.tuned #next:not(.say){display:block}
 #tag{margin:0;font-size:24px}#now{font-size:clamp(34px,11.6vw,64px)}.tuned #now{font-size:clamp(42px,13.5vw,76px)}
 #next{font-size:18px}#keys{margin-top:16px}#keys button{min-height:60px;font-size:26px}
 #guide{padding:18px 16px calc(24px + env(safe-area-inset-bottom))}#head{padding:0 0 10px}#head h2{font-size:30px}#head div,#scroll{display:none}
 #list{display:block;list-style:none}
 #list li{display:flex;align-items:center;gap:14px;min-height:58px;margin-bottom:6px;padding:9px 14px;border-radius:14px;background:var(--b);font:400 25px/.95 var(--title)}
 #list small{display:block;margin-top:4px;font:500 16px/1.15 var(--text)}#list b{flex:none;width:74px;font:700 17px/1 var(--text);color:var(--r)}#list li.on{box-shadow:inset 0 0 0 3px var(--r)}
 #list li.day{min-height:0;padding:12px 0 4px;background:none}
}
/* Phone on its side, and full screen: just the picture */
@media(orientation:landscape) and (max-height:500px){#tv{display:block}#screen{position:relative;width:100%;height:100dvh;aspect-ratio:auto}}
:fullscreen #screen{position:fixed;inset:0;z-index:9;width:100%;height:100%;aspect-ratio:auto}:fullscreen #card,:fullscreen #guide{visibility:hidden}
</style></head><body>
<main id="tv">
<div id="screen"><div id="player"></div><div id="off" class="go"><svg viewBox="0 0 800 450" preserveAspectRatio="xMinYMax meet" aria-hidden="true">
<path class="rib fly" pathLength="1" d="M-60 60C60 20 120 100 60 190C10 265 -30 400 112 400H238Q262 400 262 376V300Q262 276 238 276H112Q88 276 88 300V376Q88 400 112 400H150"/>
<path class="fold fly" pathLength="1" d="M-60 60C60 20 120 100 60 190C10 265 -30 400 112 400H238Q262 400 262 376V300Q262 276 238 276H112Q88 276 88 300V376Q88 400 112 400H150"/>
<path class="rib ear" pathLength="1" d="M175 272 128 202"/><path class="rib ear" pathLength="1" d="M175 272 236 188"/>
<circle class="knob" cx="126" cy="198" r="17" fill="#fff"/><circle class="knob" cx="239" cy="184" r="17" fill="#fff"/></svg>
<div id="words"><p id="small">pick a channel</p><p id="big">Throwback TV</p></div></div></div>
<section id="card" aria-label="On now"><div id="brand"><svg viewBox="60 170 230 250" aria-hidden="true"><path class="rib" stroke-width="26" d="M112 276H238Q262 276 262 300V376Q262 400 238 400H112Q88 400 88 376V300Q88 276 112 276M175 272 128 202M175 272 236 188"/></svg>Throwback TV</div>
<p id="tag">always on</p><h1 id="now">Two channels,<br>no remote fights</h1><p id="ep" hidden></p><div id="track"><div id="fill"></div></div><p id="next">Pick a channel and you join whatever is on.</p><p id="soon" hidden>next</p><ol id="later"></ol>
<div id="keys"><button id="ch-live" aria-pressed="false" onclick="tune('live')">Live action</button><button id="ch-toon" aria-pressed="false" onclick="tune('toon')">Cartoons</button><button id="full" onclick="fullScreen()">Full screen</button></div></section>
<section id="guide" aria-label="TV guide"><div id="head"><h2 id="guide-title">What's on</h2><div><button aria-label="Earlier" onclick="page(-1)">&#9664;</button><button aria-label="Later" onclick="page(1)">&#9654;</button></div></div>
<div id="scroll" tabindex="0"></div><ol id="list"></ol></section>
</main>
<script>
const CHANNELS={live:__L__,toon:__A__},ORDER={live:__LN__,toon:__AN__},ADS=__ADS__,CLIPS=__CLIPS__,SLOT=1800,PART=600,LEAD=3,EPOCH=Date.UTC(2026,11,27,16,30)/1000;
// The schedule depends only on the clock, so everyone sees the same thing at once.
// Shows come on in ORDER, over and over, each on the hour or half hour. Every time a show comes on it plays its next
// episode in CHANNELS; after the last one it goes back to the first. EPOCH is when every show started at its first.
// An episode is split into parts of about PART seconds with one ad between them, and ads fill the rest of its slot.
// Every piece starts with LEAD spare seconds for the bumper, so no part of an episode or ad is skipped.
const plans={},made={},wrap=(a,b)=>(a%b+b)%b;
function plan(key){if(plans[key])return plans[key];const eps={},times={},rows=[];let at=0;
 for(const e of CHANNELS[key])(eps[e[0]]||(eps[e[0]]=[])).push(e);
 for(const name of ORDER[key]){const slots=Math.ceil((Math.max(...eps[name].map(e=>e[2]))+40)/SLOT);
  times[name]=(times[name]||0)+1;rows.push({name,at,slots,turn:times[name]-1});at+=slots}
 return plans[key]={eps,times,rows,round:at}}
// Programme number n since EPOCH, with its episode, ads and closing break.
function programme(key,n){if(made[key+n])return made[key+n];const p=plan(key),L=p.rows.length,round=Math.floor(n/L),row=p.rows[wrap(n,L)],
  all=p.eps[row.name],[name,id,len,start,ep]=all[wrap(round*p.times[row.name]+row.turn,all.length)],total=row.slots*SLOT,s=[];
 const c=wrap(n*3+(key==="toon"?CLIPS.length/2|0:0),CLIPS.length);let f=wrap(n,997);
 // A filler starts at the beginning of an ad in a video long enough to run without stopping.
 const filler=len=>{const fit=ADS.filter(x=>x[1]>=len),[id,max]=fit[f%fit.length],starts=[0,...CLIPS.filter(x=>x[0]===id&&x[1]+len<=max).map(x=>x[1])];
  return{name:"Commercial break",id,len,start:starts[f++*5%starts.length],ad:true}};
 let parts=Math.max(1,Math.round(len/PART)),ads;const need=()=>ads.reduce((a,x)=>a+x[2]-x[1]+LEAD,0)+len+LEAD*parts;
 // Fewer ads if the episode nearly fills its slot; then the shortest one.
 for(;;parts--){ads=[];for(let k=1;k<parts;k++)ads.push(CLIPS[(c+k-1)%CLIPS.length]);if(parts===1||need()+15<=total)break;
  if(parts===2){ads=[CLIPS.find(x=>x[2]-x[1]<15)];if(need()+15<=total)break}}
 let left=total-need();const half=left>600?parts>>1:0,mid=half?Math.floor(left/2):0;left-=mid;let from=0;
 const cut=k=>Math.round(len*k/parts),put=x=>{s.push({...x,len:x.len+LEAD,from,span:total-left});from+=x.len+LEAD};
 for(let k=0;k<parts;k++){put({name,ep,id,len:cut(k+1)-cut(k),start:start+cut(k),part:k});
  if(k<parts-1){const [ad,a,b]=ads[k];put({name:"Commercial break",id:ad,len:b-a,start:a,ad:true,mid:name});if(k+1===half)put({...filler(mid-LEAD),mid:name})}}
 from=0;put({...filler(left-LEAD)});s[s.length-1].span=left;
 return made[key+n]={n,name,ep,parts:s,start:EPOCH+(round*p.round+row.at)*SLOT,end:EPOCH+(round*p.round+row.at+row.slots)*SLOT}}
function numberAt(key,t){const p=plan(key),h=Math.floor((t-EPOCH)/SLOT),r=wrap(h,p.round);let k=p.rows.length-1;while(p.rows[k].at>r)k--;return Math.floor(h/p.round)*p.rows.length+k}
// Every piece has its own number: 50 for each programme, plus its place in it.
function onAir(key,t){const g=programme(key,numberAt(key,t));let p=t-g.start,i=0;while(i<g.parts.length-1&&p>=g.parts[i].len)p-=g.parts[i++].len;
 return{slot:g.parts[i],index:g.n*50+i,offset:p,next:programme(key,g.n+1).parts[0]}}
function after(key,index){const n=Math.floor(index/50);return index-n*50+1<programme(key,n).parts.length?index+1:(n+1)*50}
// Shows from the one on air at t until hours later. Each entry includes its ads and the break after it.
function guide(key,t,hours){const out=[];for(let n=numberAt(key,t);;n++){const g=programme(key,n);if(g.start>=t+hours*3600)return out;out.push(g)}}
// Card and ribbon colour for each show, after the bumpers.
const LOOK={"Suite Life on Deck":["#143a8c","#ffd21f"],"Hannah Montana":["#7b2a8f","#ffcf2e"],"Wizards of Waverly Place":["#3f2a88","#6fe6c8"],"iCarly":["#0a557a","#ffc4dd"],"Lab Rats":["#1d5a3f","#b6f23c"],"Austin & Ally":["#ad2c18","#ffd23f"],"Big Time Rush":["#1450b8","#ffc06e"],"Girl Meets World":["#0b625f","#ffe48a"],"Liv and Maddie":["#a5245e","#a8e6ff"],"K.C. Undercover":["#2b2458","#ff9d8f"],"Dog with a Blog":["#185f2c","#ffd97e"],"Stuck in the Middle":["#ab420e","#fff06a"],
"Phineas and Ferb":["#5a2b9a","#ffc81e"],"Gravity Falls":["#1f5c4a","#ffc05a"],"Ultimate Spider-Man":["#a8141a","#b5e0ff"],"Kick Buttowski":["#a43a0b","#ffe14a"],"Transformers Prime":["#1b3a6b","#ffa594"],"American Dragon: Jake Long":["#8f1c2a","#9bf57e"],"Ben 10":["#17652a","#b4ff52"],"Teen Titans":["#3b2f8f","#ffb765"],"Adventure Time":["#0a6a94","#ffe04a"],"SpongeBob":["#0a6c86","#ffe85a"]},HOUSE=["#123a9c","#ffd21f"];
const look=name=>LOOK[name]||HOUSE,$=id=>document.getElementById(id),nowSecs=()=>Date.now()/1000,PX=7;
const clock=t=>new Date(t*1000).toLocaleTimeString([],{hour:"numeric",minute:"2-digit"});
let channel=null,player=null,loaded="",bumped="",timer=0,ready=false,drawn=0,still=0,spotAt=0;const dead=new Set();
function paint(name){const [b,r]=look(name),s=document.documentElement.style;s.setProperty("--bg",b);s.setProperty("--rib",r);document.querySelector("meta[name=theme-color]").content=b}
// This viewer's clock. It falls behind the schedule while YouTube shows its own ads, so an episode is never
// cut into or skipped ahead; the longer break between shows is shortened to catch up again.
let lag=0,tick=0,at0=null;const MAXLAG=900,view=()=>nowSecs()-lag;
function current(){const a=onAir(channel,view());
 if(dead.has(a.slot.id)){const ok=ADS.filter(x=>!dead.has(x[0])),[id,len]=(ok.length?ok:ADS)[wrap(a.index,ok.length||ADS.length)];
  a.slot={...a.slot,name:a.slot.name+(a.slot.ad?"":" (unavailable, showing ads)"),id,start:0};a.wrap=len}return a}
// Playback can only fall behind by the time since the last check. Right after YouTube's own ad the player can report
// a wrong time; then hold this viewer's place, and sync() moves the player back to it.
function follow(state,gap){if(at0.wrap)return;
 if(state===1){const behind=view()-at0.begin-LEAD-(player.getCurrentTime()-at0.start);if(behind>1)lag+=behind<=gap+2?behind:gap}
 else if(state!==0)lag+=Math.min(gap,2);
 if(lag>MAXLAG)lag=0}
function sync(){if(nowSecs()-drawn>30)drawGuide();
 if(!ready||!channel)return;const now=nowSecs(),gap=now-tick;tick=now;
 const state=player.getPlayerState();if(loaded&&at0)follow(state,gap);
 let a=current();const spot=channel+a.index;
 if(spot!==bumped&&at0&&at0.channel===channel&&a.index===after(channel,at0.index)){
  if(a.slot.ad&&!a.slot.mid)lag-=Math.max(0,Math.min(lag,a.slot.len-a.offset-15));else lag+=a.offset;
  if(lag>MAXLAG)lag=0;a=current()}
 const run=Math.max(0,a.offset-LEAD),at=a.slot.start+(a.wrap?run%a.wrap:run),key=channel+a.index+a.slot.id,coming=guide(channel,view(),3).slice(1,4);
 // A phone may refuse to start by itself. YouTube's own ads also report "not started", but their time moves.
 const pos=player.getCurrentTime();if(state===1||state===2||pos!==spotAt||timer){still=now;spotAt=pos}
 $("tag").textContent=a.slot.ad?"we'll be right back":"now";$("now").textContent=a.slot.name;$("ep").textContent=a.slot.ep||"";$("ep").hidden=!a.slot.ep;$("fill").style.width=Math.min(100,(a.slot.from+a.offset)/a.slot.span*100)+"%";
 $("card").className="tuned";$("soon").hidden=false;$("next").className=now-still>8||a.slot.mid?"say":"";$("next").textContent=now-still>8?"Tap the picture to start playing":a.slot.mid?"Back in a moment: "+a.slot.mid:coming[0].name+" is next, at "+clock(coming[0].start);
 const sum=coming.map(x=>x.name+x.start).join();if($("later").sum!==sum){$("later").sum=sum;$("later").replaceChildren();coming.forEach(x=>{const li=add($("later"),"li","");add(li,"b","",clock(x.start));li.append(x.name)})}
 let go=!timer;
 if(channel+a.index!==bumped){const first=!bumped;paint(a.slot.mid||a.slot.name);
  bump(first?"you're watching":a.slot.ad?"":a.slot.part?"now back to":"now",a.slot.ad?"We'll be right back":a.slot.name,first);bumped=channel+a.index;
  at0={channel,index:a.index};loaded="";go=first}
 if(!go)return;
 if(key!==loaded||(state===0&&a.slot.len-a.offset>15)){loaded=key;at0={channel,index:a.index,id:a.slot.id,start:a.slot.start,begin:view()-a.offset,wrap:a.wrap};
  player.loadVideoById({videoId:a.slot.id,startSeconds:at})}
 else if(state===1&&Math.abs(player.getCurrentTime()-at)>5)player.seekTo(at,true)}
// A short bumper between programmes. The video is paused behind it and loads when it ends. After a tap the video
// loads at once instead, because phones only allow sound to start from the tap itself.
function bump(small,big,tapped){const o=$("off");$("small").textContent=small;$("big").textContent=big;if(!tapped)player.pauseVideo();
 o.hidden=false;o.className="";void o.offsetWidth;o.className="go";
 clearTimeout(timer);timer=setTimeout(()=>{timer=0;o.hidden=true;sync()},2600)}
function tune(c){if(c===channel)return;channel=c;loaded=bumped="";lag=0;at0=null;still=nowSecs();clearTimeout(timer);timer=0;
 for(const k in CHANNELS)$("ch-"+k).setAttribute("aria-pressed",k===c);
 drawGuide();sync()}
function add(parent,tag,cls,text){const e=document.createElement(tag);e.className=cls;if(text)e.textContent=text;parent.append(e);return e}
function tint(e,name){const [b,r]=look(name);e.style.setProperty("--b",b);e.style.setProperty("--r",r)}
const short=ep=>{const m=ep.match(/^S[0-9]+ E[0-9]+/);return m?", "+m[0]:""};
function drawGuide(){const box=$("scroll"),left=box.scrollLeft,t=nowSecs(),d=new Date(t*1000);d.setMinutes(d.getMinutes()<30?0:30,0,0);
 const base=d/1000,end=t+86400,x=s=>(s-base)/60*PX;drawn=t;box.replaceChildren();
 const axis=add(box,"div","row axis");add(axis,"div","ch");const ticks=add(axis,"div","line");ticks.style.width=x(end)+"px";add(ticks,"div","mark").style.left=x(t)+"px";
 for(let s=base;s<end-900;s+=1800){const h=new Date(s*1000),day=h.getHours()+h.getMinutes()===0?h.toLocaleDateString([],{weekday:"long"})+" ":"";
  add(ticks,"div","tick",day+clock(s)).style.left=x(s)+"px"}
 for(const k in CHANNELS){const row=add(box,"div","row"),b=add(row,"button","ch",k==="live"?"Live action":"Cartoons");
  b.onclick=()=>tune(k);b.setAttribute("aria-pressed",k===channel);
  const line=add(row,"div","line");line.style.width=x(end)+"px";
  guide(k,t,24).forEach((g,i)=>{const from=Math.max(g.start,base),e=add(line,"div","show"+(i?"":" on"));tint(e,g.name);
   e.style.left=x(from)+"px";e.style.width=x(Math.min(g.end,end))-x(from)-5+"px";
   add(e,"span","",(i?clock(g.start):"On now")+short(g.ep));e.append(g.name);e.title=g.name+", "+g.ep+", "+clock(g.start)})}
 box.scrollLeft=left;
 // Phones get a plain list of the chosen channel instead of the sideways grid.
 const list=$("list"),k=channel||"live";$("guide-title").textContent="What's on";list.replaceChildren();let day="";
 guide(k,t,24).forEach((g,i)=>{const today=new Date(g.start*1000).toLocaleDateString([],{weekday:"long"});if(i&&day&&today!==day)add(list,"li","day",today);day=today;
  const li=add(list,"li",i?"":"on");tint(li,g.name);add(li,"b","",i?clock(g.start):"On now");const d=add(li,"div","",g.name);add(d,"small","",g.ep)})}
function page(dir){const b=$("scroll");b.scrollBy({left:dir*b.clientWidth*.7,behavior:"smooth"})}
function fullScreen(){document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen().then(()=>screen.orientation.lock("landscape")).catch(()=>{})}
$("full").hidden=!document.documentElement.requestFullscreen;
document.onkeydown=e=>{if(e.ctrlKey||e.metaKey||e.altKey)return;if(e.key==="1")tune("live");if(e.key==="2")tune("toon");if(e.key==="f"&&!$("full").hidden)fullScreen()};
function onYouTubeIframeAPIReady(){player=new YT.Player("player",{playerVars:{controls:0,disablekb:1,rel:0,playsinline:1},
 events:{onReady:()=>{ready=true;sync()},onError:()=>{if(!channel)return;dead.add(current().slot.id);loaded="";sync()}}})}
drawGuide();setInterval(sync,500);
</script><script src="https://www.youtube.com/iframe_api"></script></body></html>'''
html=html.replace("__LN__",json.dumps(LN.split("|"))).replace("__AN__",json.dumps(AN.split("|"))).replace("__L__",json.dumps(parse(L))).replace("__A__",json.dumps(parse(A))).replace("__ADS__",json.dumps(ADS)).replace("__CLIPS__",json.dumps(clips(C)))
open("index.html","w",encoding="utf-8",newline="\n").write(html)
