# -*- coding: utf-8 -*-
# bank -> list of (ids, text). ids: int or (first,last) = paragraph wrapped over the existing rows in that id range
S={} ; P={}
S[0]={1:"PAUSE",2:"Program loaded",3:"Please change the disc",4:"The tray is open",5:"Changing disc...",6:"There is no disc",7:"Disc OK.  HIT ANY BUTTON",
1016:"Drawing Room",1018:"Music Room",1020:"Music Room",1022:"Linen Room",1024:"Storeroom",1026:"Kitchen",1028:"Kitchen",1030:"1F To Basement",
1032:"Dining Room",1034:"Dining Room",1036:"Dining Room",1038:"Cloakroom",1040:"Garage",1042:"Garage",1044:"Basement",1046:"Basement",1048:"B1 Hallway",1050:"B1 Hallway",
1074:"Game Room",1096:"Study",1098:"Study",1100:"Hidden Room",1102:"Bedroom B",1104:"Bathroom",1106:"Bedroom A",1108:"Toilet",1110:"Attic",
1200:"No Data",1300:"/",1301:" ",1302:"h",1303:"m",1304:"s"}
for i in range(1000,1015,2):S[0][i]="1F Hallway"
for i in range(1052,1073,2):S[0][i]="2F Hallway"
for i in range(1076,1095,2):S[0][i]="Library"
for i in range(1126,1145,2):S[0][i]="Air Duct"
for i in range(10):S[0][2000+i]=f"Question {i+1}"
S[0].update({2102:"Music",2103:"Ballet",2106:"The Middle Ages",2107:"The Ice Age",2110:"A chainsaw",2111:"A lawnmower",2114:"Jason",2115:"Freddy",2118:"A fly",2119:"A monkey",
2122:"Telepod",2123:"Puzzle box",2126:"A lobster",2127:"A chicken",2130:"Crystal Lake",2131:"Castle Rock",2134:"The Boogeyman",2135:"Candyman",2138:"Fantasia",2139:"Fangluf",
2202:"Stephen King",2203:"Clive Barker",2206:"A detective",2207:"An actress",2210:"Damien",2211:"Charlie",2214:"Michael",2215:"Chucky",2218:"Hammer",2219:"Amicus",2222:"Pig's blood",2223:"Muddy water",
2226:"A dog",2227:"A bear",2230:"A truck",2231:"A car",2234:"Four",2235:"Three",2238:"New York",2239:"San Francisco",
3000:"VOICE",3001:"Mayumi Uehara",3002:"Natsuki Kato",3003:"Mika Kaneda",3004:"Eri Nomura",3005:"Yukari Fukui",3006:"Shunsuke Matsuoka",3007:"Eihi Shiina",3008:"Hiromi Iwasaki",3009:"Ichirota Miyakawa",3010:"Makoto Inamiya",3011:"Tomomi Morita",3012:"Hatsunori Hasegawa",3013:"Mickey Curtis",
20000:"DEBUG MENU",20100:"Go to Room",20101:"Movie Playback",20102:"Flashback Energy",20103:"Show WT File Names",20104:"BGM Volume",20105:"Scenario Save",20106:"Scenario Load",20107:"Set Scenario Progress",20108:"Get Item",20109:"Discard Item",20110:"Memory Display (Admin)",20111:"CD Status (Admin)",20112:"Poltergeist (Unfinished)",20113:"Change Scenario Source",20114:"Skip PSS Movies",20115:"LOAD-SE",20116:"PLAY-SE",20117:"PLAY-BGM",20118:"Play Off-Screen Lines",20119:"Ending Flags",20200:"PLAY",20201:"Run",
20300:"Music Room Key",20301:"Library Key",20302:"Cloakroom Key",20303:"1F Hidden Room Key",20304:"Attic Key",20305:"Study Key",20306:"Linen Room Key",20307:"Garage Key",20308:"Pantry Key",20309:"Study Hidden Room Key",20310:"Sheet Music",20311:"Moon Plate",20312:"Glass Eye",20313:"Matsumura's Memo",20314:"Unsent Old Letter",20315:"TV Script",20316:"Old Report",20317:"Brainwasher Blueprint",20318:"Ampoule Gun",20319:"Air Duct Map",20320:"Crowbar",20321:"Tan's Memo",20322:"Car Key",20323:"Scrapbook",20324:"Mayumi's Album",20325:"Jewel",20326:"Map",
20400:"1F Hall: Drawing Room",20401:"1F Hall: Front Door",20402:"1F Hall: Stairs",20403:"1F Hall: Cloakroom",20404:"1F Hall: Music Room / Dining Room",20405:"1F Hall: Basement Door",20406:"1F Hall: Linen Room",20407:"1F Hall: Store / Garage / Kitchen",20408:"1F Drawing Room",20409:"1F Music Room: Door",20410:"1F Music Room: Piano",20411:"1F Linen Room",20412:"1F Storeroom",20413:"1F Kitchen",20414:"1F Kitchen: Pantry",20415:"1F To Basement",20416:"1F Dining Room: Door",20417:"1F Dining Room",20418:"1F Dining Room: Rear",20419:"1F Cloakroom",20420:"Garage: Door",20421:"Garage: Air Duct",20422:"B1 Switch Room",20423:"B1 Brainwashing Room",20424:"B1 Hall: Stairs",20425:"B1 Hall: Brainwashing Room",20426:"2F Hall: Game Room",20427:"2F Hall",20428:"2F Hall: Stairs",20429:"2F Hall: Toilet",20430:"2F Hall: Library",20431:"2F Hall: Bedroom A",20432:"2F Hall: Obstacle",20433:"2F Hall: Bathroom",20434:"2F Hall: Bedroom B",20435:"2F Hall: Attic",20436:"2F Hall: Library Back Door",20437:"2F Game Room",20438:"2F Library",20439:"2F Library: Door",20440:"2F Library",20441:"2F Library",20442:"2F Library",20443:"2F Library",20444:"2F Library: Study Door",20445:"2F Library",20446:"2F Library: Back Door",20447:"2F Library",20448:"2F Study: Door",20449:"2F Study: Hidden Room",20450:"2F Hidden Room",20451:"2F Bedroom B",20452:"2F Bathroom",20453:"2F Bedroom A",20454:"2F Toilet",20455:"Attic",20456:"1F-2F Midpoint 1",20457:"1F-2F Midpoint 2",20458:"To Basement: Point 1",20459:"To Basement: Point 2",20460:"To Basement: Point 3",20461:"To Attic: Point 1",20462:"To Attic: Point 2"})
for i in range(10):S[0][20463+i]=f"Maze {i+1}"
P[0]=[((2100,2101),"What kind of school is the setting of \"Suspiria\"?"),
((2104,2105),"In \"Army of Darkness\", to what era does the hero slip through time?"),
((2108,2109),"What weapon does the killer wield in \"The Texas Chain Saw Massacre\"?"),
((2112,2113),"What is the killer's name in \"A Nightmare on Elm Street\"?"),
((2116,2117),"In \"Braindead\", what creature carried the zombie infection?"),
((2120,2121),"In \"The Fly\", what does the hero call the matter-transfer device he invents?"),
((2124,2125),"In \"Eraserhead\", what food suddenly starts moving on the plate?"),
((2128,2129),"What is the name of the camp where \"Friday the 13th\" is set?"),
((2132,2133),"What is the killer in \"Halloween\" called?"),
((2136,2137),"What was \"An American Werewolf in Paris\", the sequel to \"...in London\", titled in Japan?"),
((2200,2201),"Who wrote the original novel of \"The Shining\"?"),
((2204,2205),"In \"The Exorcist\", what is the job of the possessed girl's mother?"),
((2208,2209),"What is the name of the devil's child in \"The Omen\"?"),
((2212,2213),"What is the name of the doll in \"Child's Play\"?"),
((2216,2217),"Which British film company made the \"Dracula\" series starring Christopher Lee?"),
((2220,2221),"What did the bullies pour over \"Carrie\" when she was chosen as prom queen?"),
((2224,2225),"What kind of animal attacks people in \"Cujo\"?"),
((2228,2229),"In \"Christine\", what vehicle has the soul of a demon?"),
((2232,2233),"In \"The Craft\", how many high school girls are in the group that practices black magic?"),
((2236,2237),"In what city is \"Rosemary's Baby\" set?")]
S[5]={11:"(In Japanese syllabary order)"}
S[563]={3:"  must not be removed",4:"  is not inserted",5:"Please select a data file",6:"There is no data",7:"Loading...  Do not remove the ",8:"Saving...  Do not remove the ",9:"Overwrite this data?",10:"Please select a save slot",11:"Formatting...  Do not remove the ",12:"  Do you want to format it?",13:"The memory card was removed",14:"The data is corrupted",15:"  does not have enough space",16:"Load failed",17:"Save failed",18:"  is not formatted",19:"  could not be formatted",20:"  was not recognized",21:"Memory Card (PS2)",22:"Save complete",25:"Memory Card (PS2)",28:"At least 59 KB of free space",29:"  is needed to save data",31:"  is being checked",32:"  has been removed",41:"Start the game anyway?",
45:"Clear data:  ",46:"System data:  ",50:"Loading system data:  ",52:"Saving clear data:  ",53:"Cancel?",54:"loading...",55:"saving...",56:"Save it?",57:"Saving game data:  ",60:"Load:  ",61:"Save:  ",70:"Clear data:  ",71:"Save it?",72:"Quit without saving?",73:"  contains no game data.",74:"Create it?",100:"Yes",101:"No",102:"Confirm",103:"Back",105:"Continue",106:"Cancel",
1000:"View the items you have found",1010:"Read the story so far",1020:"View a map of the mansion",1030:"Read about the characters",1040:"Save your game",1050:"Load a saved game",1060:"Sound and vibration settings",1070:"Leave the menu"}
S[564]={i:"Key" for i in range(1,11)}
S[564].update({11:"Sheet Music",12:"Moon Plate",13:"Glass Eye",14:"Matsumura's Memo",15:"Unsent Old Letter",16:"TV Script",17:"Old Report",18:"Blueprint",19:"Ampoule Gun",20:"Memo",21:"Crowbar",22:"Tan's Memo",23:"Car Key",24:"Higuchi's Memo",25:"Mayumi's Album",26:"Jewel",
100:"Key bearing the sign of Aries",101:"Music Room key",102:"Key bearing the sign of Gemini",103:"Library key",104:"Unused key",105:"Cloakroom key",106:"Key bearing the sign of Scorpio",107:"Hidden staircase key",108:"Key bearing the sign of Taurus",109:"Attic key",110:"Key bearing the sign of Sagittarius",111:"Study key",112:"Unused key",113:"Linen Room key",114:"Unused key",115:"Garage key",116:"Unused key",117:"Pantry key",118:"Unused key",119:"Study (hidden room) key",
120:"Sheet music for some tune,",121:"found in the cloakroom",122:"A moon-shaped plate",123:"found in the music room",124:"An eye-shaped object",125:"found in the library",126:"Notes found on director",127:"Matsumura's body",128:"An old envelope found in the study",130:"The script of an old TV show,",131:"found in the study",132:"An old document found in the study",134:"A drawing of some kind of",135:"machine, found in the study",136:"An oddly shaped pistol",137:"found in the linen room",138:"A note with a diagram",139:"drawn on it",140:"A metal tool",141:"found in the garage",142:"A note received from Tan",144:"A car key that was lying",145:"in the 2F hallway",146:"A notepad found",147:"in the attic",148:"An album of photographs",149:"taken by Mayumi",150:"An extremely finely crafted",151:"ornament"})
def story(b,g,title,text):
    P.setdefault(b,[]).append(((g,g+1),title));P[b].append(((g+2,g+9),text))
story(568,10000,"House of Tragedy","Okuyama and his crew arrive at an old Western-style mansion to shoot a horror TV show. Long ago it was the scene of an unsolved massacre that claimed seven lives. Okuyama hints to the girls that something inhuman still lurks there.")
story(568,10010,"Hidden Camera (Game Room)","Ryoko puts Yukari, who is feeling unwell, to bed. Meanwhile, preparations for the shoot move steadily ahead. By the cameraman's choice, the hidden camera is set up in the makeup room.")
story(568,10020,"Hidden Camera (Bedroom)","Ryoko puts Yukari, who is feeling unwell, to bed. Meanwhile, preparations for the shoot move steadily ahead. By the cameraman's choice, the hidden camera is set up in the bedroom where Yukari is resting.")
story(568,10030,"Strange Powers","The cameraman visits the bedroom to film Yukari. But what he finds there is Yukari's disembodied spirit. She tells him about the mysterious powers she possesses.")
story(568,10040,"Death of a Producer","A girl's scream rings through the mansion. The cameraman hears it and rushes to the drawing room, where he finds Eri and Natsuki terrified. The two sob that they saw Okuyama outside the window, covered in blood. The cameraman heads outside to check.")
story(568,10050,"Birds in a Cage","The instant the cameraman tries to go outside, every door and window in the mansion is sealed shut. Matsumura tries to force the door, but it will not budge. The party is trapped inside the cursed mansion.")
story(568,10060,"Horror on the Monitor (Game Room)","The party splits up to look for a way out, but finds nothing. Then Ryoko notices something wrong on the hidden camera feed. The monitor shows a hideous, inhuman thing moving behind Kirina and the girls!")
story(568,10070,"Horror on the Monitor (Bedroom)","The party splits up to look for a way out, but finds nothing. Then Ryoko notices something wrong on the hidden camera feed. The monitor shows a hideous, inhuman thing closing in on the sleeping Yukari!")
story(568,10080,"The Inhuman Thing","Having seen the trouble on the monitor, the cameraman runs to the second floor. The girls are safe, but the sudden appearance of the inhuman thing has left them frightened and confused.")
story(568,10090,"Apocalypse Murder","Mysterious music suddenly fills the mansion. So out of place is it that it only deepens everyone's dread. Then the forbidden door opens... What meets their eyes is Matsumura, cruelly crucified on the wall.")
story(567,10100,"Poltergeist","To calm the frightened girls, Ryoko moves them to the drawing room. The moment they enter, a poltergeist shakes it like an earthquake. Noticing that something is wrong upstairs again, the cameraman heads for the second floor to investigate.")
story(567,10110,"Corpse in the Bathroom","Kirina warns that the inhuman thing has appeared, and the cameraman hurries upstairs. Finding Mika and Mayumi safe, he sets out with them to look for Aya. Lured to the bathroom by a strange sound, the three find Aya's dead body, cut in two. Only the lower half is there...")
story(567,10120,"The Vanished Corpse","While the girls are reeling from Aya's death, Higuchi tells them Matsumura's body has vanished. Who took it, and why? In the hallway is a trail of blood, as if something had been dragged. Matsumura's body really is gone.")
story(567,10130,"The Piano Calls the Moon (Kirina)","With the mysterious sheet music in hand, the cameraman asks Kirina to play it. Her fingers glide smoothly over the keys. As the piece ends, a curious moon-shaped plate drops out of the piano.")
story(567,10140,"The Piano Calls the Moon (Mika)","With the mysterious sheet music in hand, the cameraman asks Mika to play it. Her fingers stumble over the keys. As the piece ends, a curious moon-shaped plate drops out of the piano.")
story(567,10150,"Led by Sun and Moon","The cameraman sets the Moon Plate on the statue in the dining room. A mechanism in the statue moves, revealing a secret passage. As he goes down the stairs alone, a poltergeist suddenly strikes.")
story(567,10160,"Blood-Soaked Natsuki","Back from the basement, the cameraman hears Natsuki scream. He rushes into the drawing room and finds her drenched in blood. She does not respond to anything he asks. What on earth has happened to her...?")
story(567,10170,"The Death of Kirina","Looking for Kirina, who should have been with Natsuki, the cameraman goes to the kitchen. There he finds something bulky covered with a large flag. With trembling hands he pulls the flag aside. Beneath it lies Kirina, already dead.")
story(567,10180,"Return of the Dead","Ryoko's scream rings through the mansion. The cameraman bursts into the makeup room, and there stands Matsumura, who should already be dead! Bloody and staggering, Matsumura collapses and dies. He has met his second death...")
story(567,10190,"Ryoko's Confession","Shaken by Matsumura's gruesome death, Ryoko confesses that the show was staged from the start. But she cannot hide her confusion: events no longer match the plan. They decide to begin by finding Okuyama, the man who came up with it.")
story(566,10200,"Master of the Attic","Using the key found on Matsumura's body, the cameraman heads for the attic where Okuyama is said to be. But what he finds there is Higuchi, murdered. Then, a sudden blow from behind! The cameraman blacks out...")
story(566,10210,"A Severed Bond","How much time has passed...? When the cameraman comes to, Higuchi's body is gone. All that is left are detailed notes on the staged show. He calls out to Yukari in his mind, but there is no answer.")
story(566,10220,"The Servant Who Came Late","The cameraman makes sure that Yukari is safe, then rejoins Eri and Mayumi. Just then, the sound of water comes from the bathroom again! The nightmare scene flashes through his mind. And the cursed mansion does not betray his foreboding...")
story(566,10230,"The Death of Ryoko","The study at the back of the library... With the sight of Aya's death still burned into their eyes, the three meet another unbelievable scene: Ryoko's body, brutally crammed into a wooden box. It silently tells them that the tragedy is not over yet.")
story(566,10240,"The Inhuman Thing Returns","The cameraman brings Eri and Mayumi to the dining room, where the four girls are joyfully reunited. But their relief is short-lived. The inhuman thing appears again, and their moment of peace is shattered...")
story(566,10250,"The Uninvited Guest","Having found the girls safe, the cameraman heads for the garage. A suspicious man suddenly appears: a homeless man who has been living in the mansion. On his advice, the cameraman crawls into the air duct.")
story(566,10260,"The Opened Door","The duct leads to a room wrapped in darkness. Groping about, the cameraman pulls a lever and the lights come on. Next he works a lever on a suspicious panel, and the sealed door of the next room opens.")
story(566,10270,"Beauty in Crimson","A crimson room hidden underground... Sinister devices and machines stand in rows, as if to welcome visitors. And in one corner lies the body of Kirina... All the cameraman can do is quietly pray for the soul of the beauty in crimson...")
story(566,10280,"The Guilty One","Okuyama, the producer who set this tragedy in motion... The cameraman has found the guilty man at last. To hear the whole story, he takes Okuyama back to the others.")
story(566,10290,"The Truth of the Tragedy","Okuyama is baffled: his staged show has turned into something else entirely. Then the whole truth comes from Tan's own lips. Every part of this tragedy was the work of one man alone: Tan!")
story(565,10300,"A Girl's Prayer","Tan turns Natsuki into a fallen angel, and her hand pierces Okuyama's body. A last confession, and then a spectacular death that leaves nothing behind... The devout girl's prayer never reached God...")
story(565,10310,"The Sad Murderer","Answering Yukari's cry for help, the cameraman heads for the crimson room, where a sinister device is torturing her... Tan looks on with satisfaction, until the homeless man suddenly goes berserk, attacks him, and Tan breathes his last.")
story(565,10320,"The Last Game","The voice of Tan, thought to be dead, echoes through the mansion. \"Let the grand finale begin! You'll all turn into monsters...\" To save the four girls from this devil's curse, the cameraman rises to his feet!")
story(565,10330,"A Faint Hope","A small room was hidden at the back of the study. In it lies the last remaining hope... With the ampoules that can break the girls' curse in hand, the cameraman hurries to their side.")
story(565,10340,"Descent of the Fallen Angels","Just as Tan planned, one by one the girls are reborn as fallen angels. Like a nightmare from which there is no waking, the ordeal keeps closing in on the cameraman...")
story(565,10350,"Kirina at Death's Door","Having found the girls safe, the cameraman heads for the garage, where Kirina lies dying with Tan watching anxiously over her. The truth comes from Kirina's lips... Learning that the four girls are the killers, Tan runs off alone in a rage.")
story(565,10360,"A Bitter Death","The cameraman follows Tan to the second floor. At the end of the hallway at the top of the stairs, he finds Tan covered in blood. His strength gone, Tan entrusts Kirina to the cameraman and dies.")
P[569]=[(100,"Revelation, in Russian"),((101,105),"But in the days of the voice of the seventh angel, when he shall begin to sound, the mystery of God should be finished, as he hath declared to his servants the prophets..")]
P[570]=[(200,"Russian Noble Genealogy"),((201,208),"..Mikhail Higuchinsky, 1889-1950. Soviet ambassador to Japan. Member of the Soviet Physical Society. Doctor of Pathology. Honorably discharged from the Soviet Army. Author of \"The Threshold of Mind and Body\" and \"The Third Human Race\"..")]
P[571]=[(300,"A Study of Angels"),((301,304),"The angels of Olympia.. These seven angels are revered by those who practice summoning magic. Their names and roles are given below..")]
S[571]={}
for i,(n,p) in enumerate((("Aratron","Saturn"),("Bethor","Jupiter"),("Phaleg","Mars"),("Och","the Sun"),("Hagith","Venus"),("Ophiel","Mercury"),("Phul","the Moon"))):
    S[571][305+2*i]=n;S[571][306+2*i]="      ..the angel who rules "+p
P[572]=[(400,"Psychic Phenomena"),((401,410),"..The experiment was conducted upon a splendid conception, one that may truly be called unprecedented in history.. Before the watchful eyes of us men of science, a weird white substance issued from the mouth of Madam Tomita.. The spirit said to possess her borrowed her ectoplasm and appeared before our very eyes..")]
P[573]=[(500,"Grimoire"),((501,505),"..This talisman is called the Talisman of Yhe.. When thou showest it to \"Those from the Abyss\", they shall bow to thy power.. and show thee the way by the power of dreams.. (Fig.)")]
P[574]=[((600,608),"The Red Book (from \"The Third Human Race\").. To pass the threshold I once discussed in my book \"The Threshold of Mind and Body\", that is, the limit of human engineering, will point the way to our nation's future.. It is the first step toward the \"Third Human Race\" that I propose to the state..")]
S[575]={700:"Old Diary",701:"September 21, 1913",710:"Old Diary",711:"September 23, 1913",720:"Old Diary",721:"September 24, 1913"}
P[575]=[((703,704),"When the seventh seal is broken, the mystery of God shall be fulfilled."),((713,714),"The time of harvest has come. Sound the trumpet."),((723,724),"Fill the cup of God's wrath with the blood of sacrifice.")]
P[576]=[((100,110),"\"Last night I, Isaya Magokuro, at last came face to face with the fiend that prowls this mansion. Its form was hideous and strange beyond all words. And yet I cannot be sure that it was real. Perhaps I too have fallen into madness, just as my late wife did. I therefore take up my pen in the hope that you, sir, a leading authority on psychiatry, might favor me with your opinion --\"")]
S[577]={100:"\"Accident > back of study",101:"                       > ampoules",102:"  Even angels ......",103:"  even fallen angels ......\""}
P[577]=[]
S[578]={100:"Midnight Project",101:"      ~ Apocalypse in Blood ~",102:"\"~ SCENE #1 ~",110:"\"~ SCENE #2 ~",120:"\"~ SCENE #3 ~",130:"\"~ SCENE #4 ~",140:"\"~ SCENE #5 ~",150:"\"~ SCENE #6 ~",151:"   Hidden camera prank!",152:"   Just kidding~!",153:"   Will everybody",154:"   forgive me?\""}
P[578]=[((103,108),"Victim: Okuyama\nMethod: Falls to death (fake blood)\nPlace: Outdoors\nNote: Must be seen from drawing room. Have a few girls there in advance.\""),
((111,117),"Victim: Matsumura\nMethod: Nailed to a sea chart\n(fake blood, sea chart)\nPlace: Music room\nNote: BGM (trumpet concerto)\""),
((121,127),"Victim: Higuchi\nMethod: Dissolved in sulfuric acid in the bathtub (fake blood, acid)\nPlace: Bathroom\nNote: Killer appears and lures them to the scene\""),
((131,136),"Victim: Tan\nMethod: Stuck with needles, hung from ceiling (fake blood, many feathers)\nPlace: Dining room\nNote: Ryoko leads them there\""),
((141,145),"Victim: Ryoko\nMethod: Showy slaughter (fake blood)\nPlace: Terrace, outdoors\nNote: Scream\"")]
P[579]=[((100,104),"\"Efficacy of Low-Frequency Waves in Controlling Behavior by Electrical Stimulation of the Brain. Aschenden Chemical Institute, Dept. of Neuroscience\""),
((110,113),"\"Objective.. By electrical stimulation of the periaqueductal gray, programmed behavior is\""),
((120,121),"\"Background.. Electrical stimulation of certain areas of the brain\" ...."),
((122,123),"\"Attack state in various animals, including humans\" ...."),(124,"\"Dr. Schmidt et al.\" .."),
((125,127),"\"Succeeded in control by means of low-frequency wave (LFW) stimulation\""),
((130,131),"\"Method.. Five healthy males were used in this experiment\""),
((132,134),"\"After anesthesia, extract of a South American mushroom was given. Electrodes\""),
(135,"\"LFW stimulation\" ...."),(136,"\"ES\" ...."),((137,138),"\"ECG and brain waves were recorded until surgery ended\" ...."),(140,"\"Results\" ...."),
((141,142),"\"The 'signal' LFW was presented\" ...."),((143,144),"\"Violent attack behavior accompanied by rage\" ...."),
((145,148),"\"On finding other animals, killed all of them within about ten minutes\" ...."),(150,"\"Conclusion.. We\" ...."),(151,"\"Success\" ...."),
((152,155),"\"These techniques are useful for easily controlling programmed behavior in humans\" ....")]
def bio(g,name,text):P.setdefault(580,[]).append((g,name));P[580].append(((g+1,g+9),text))
bio(100,"Yukari Fukui","A girl born with a strong sixth sense. Her power is so great that she sometimes foresees the future whether she wants to or not. She lost consciousness upon arriving at the mansion.")
bio(200,"Mika Kaneda","The big sister of this cast. Her way of speaking is a little blunt, but it shows how seriously she takes everything. She dreams of making it big in show business and is passionate about her work.")
bio(300,"Eri Nomura","Behind her boyish looks, she is a gifted linguist raised abroad who speaks three languages: Japanese, English and Russian. Everyone loves her bright, lively character, and she puts the film crew at ease.")
bio(400,"Mayumi Uehara","Like a little sister to Mika, whom she truly adores. A girl with a style all her own, always taking pictures with the instant camera around her neck. New to show business, she sometimes shows a lack of confidence.")
bio(500,"Natsuki Kato","A student at a Christian mission school. A devout, pure-hearted girl who believes in God with all her heart. A model student who studies her textbooks even between takes. The youngest member of the cast.")
bio(1100,"Takashi Matsumura","The director. He is devoted to his work, but will do anything to make a show more exciting. Usually friendly and kind, but he is said to have a short fuse and to kick people when he snaps.")
bio(1200,"Ryoko Kano","Trains and manages the new talent. She and producer Okuyama go back a long way. Close in age to the girls, she is looked up to like a big sister. But she draws a line between them and herself, so she can seem a little cold.")
bio(1300,"Kirina Miwa","Freelance stylist and hair and makeup artist. She looks cool, but she is caring, and the girls trust her. Always well prepared, she even brought a tea set for breaks. Her brisk, efficient work has earned her the trust of the crew.")
bio(1400,"Kazunari Tan","The sound man. Someone you can count on in a pinch. He is sharp-eyed and notices all sorts of things. Never one to be too keen on work, he seems especially unenthusiastic about this job.")
bio(2100,"Homeless Man","??????????")
bio(2200,"Hideaki Okuyama","A shrewd producer with a lot of pull at the station. He is happy-go-lucky, and you can never quite tell what he is thinking. People who have worked with him say he is rather fond of jokes...")
bio(2300,"Aya Okamoto","The rookie assistant director. She has little experience, but makes up for it with sheer effort. She is confident in her stamina, though a bit of a worrier. Bright and energetic, she is the type everybody likes.")
bio(2400,"Hideo Higuchi","In charge of art. Famous in the business as a special effects makeup artist. For this shoot, too, he seems to have placed props all over the mansion, such as fake hands and death masks, to scare the girls. A horror film fanatic, he also knows a lot about the occult.")
S[581]={11:"      <  STAFF  >"}
for i,r,n in ((31,"Producer","Takatsugu Ariga"),(41,"Director","Masahiro Hirayanagi"),(51,"Asst. Director","Masahiko Mukai"),(61,"","Satoru Sawada"),(71,"Timekeeper","Chiho Okuyama"),(81,"Desk","Takuya Sakurai"),(91,"Video","Shigeo Katayama"),(101,"Camera","Tsuyoshi Miyazaki"),(121,"Lighting","Noriaki Takagi"),(141,"Sound","Shigenari Tan"),(151,"","Akira Imai"),(171,"Art","Hikaru Nishikawa"),(181,"Set Design","Nobuhiro Nakamura"),(191,"Props","Yasuji Okui"),(201,"Costumes","Hanako Sasaki"),(211,"Makeup","Mika Machida"),(221,"Special FX","Noriyoshi Shiotani"),(231,"Production","Ken Ehara"),(251,"Talent Mgmt.","Mitsuko Shibasaki"),(261,"Editing","Takeshi Matsumura")): S[581][i]=r+"\t"+n
S[582]={100:"Yukari Fukui",200:"Mika Kaneda",300:"Eri Nomura",400:"Mayumi Uehara",500:"Natsuki Kato",1100:"Takashi Matsumura",1200:"Ryoko Kano",1300:"Kirina Miwa",1400:"Kazunari Tan",2100:"Homeless Man",2200:"Hideaki Okuyama",2300:"Aya Okamoto",2400:"Hideo Higuchi",3000:"BONUS PHOTO"}
S[583]=dict(zip(range(100,152),"""Opening: On the Location Bus
Opening: Arrival at the Mansion
Okuyama Explains the Show
Yukari's Spirit
Okuyama's Death
The Shutters Close
Attacked by the Thing
Matsumura's Body Crucified
Poltergeist A
Poltergeist B
Finding Aya's Lower Half
Matsumura's Body Vanishes
An Awkward Mood
Kirina and the Girls Make Tea
Mika Plays the Piano
Kirina Plays the Piano
Matsumura Dies a Second Time
Ryoko's Confession
The Cameraman Collapses
Carrying Yukari to the Bedroom
Finding Aya's Upper Half
The Thing Appears
The Thing Returns
The Girls Reunited
Enter the Homeless Man
The Truth of the Tragedy
Stopping Yukari's Brainwashing
The Homeless Man Explodes
Eri Explodes
Mayumi Explodes
Mika Explodes
Yukari Explodes
Escape / Everyone Saved
Escape / Only Yukari Saved
Escape / Only Eri Saved
Escape / Only Mika Saved
Escape / Only Mayumi Saved
Escape / Cameraman Only
Epilogue / Everyone Saved
Epilogue / Only Yukari Saved
Epilogue / Only Eri Saved
Epilogue / Only Mayumi Saved
Epilogue / Only Mika Saved
Epilogue / Cameraman Only
Kirina at Death's Door
The Unexpected Culprit
Yukari Captured
The Ancient Ritual
The Mansion in Flames
Hidden Camera Prank
Happy Birthday
The Blood Ritual""".split('\n')))
