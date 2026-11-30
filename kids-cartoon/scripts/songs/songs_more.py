"""Eight more original Poko & Tiki sing-along songs (song07-song14), same format as songs.py.
"soft": True plays a gentle lullaby band (no drums); "keys" picks the backing instrument colour."""

DANCE = lambda who, x, **k: {"who": who, "x": x, "action": "dance", **k}
FLY = {"who": "tiki", "x": 0.72, "y": 0.42, "action": "fly"}
icons = lambda *pairs: [{"kind": "icons", "items": [{"icon": i, "word": w} for i, w in pairs]}]

MORE = [
    {
        "id": "song07", "title": "The Good Night Song", "bpm": 84, "soft": True,
        "lines": {
            "g1": ("Good:E4:1 night,:G4:1 good:E4:1 night,:G4:1 the:A4:.5 stars:G4:.5 are:E4:1 bright,:D4:2", "C G"),
            "g2": ("Close:E4:1 your:F4:1 sleep~y:G4,A4:1,1 eyes,:G4:2 _:-:2", "F C"),
            "g3": ("Po~ko:A4,G4:1,1 is:E4:.5 yawn~ing,:F4,E4:.5,1 Ti~ki:D4,E4:.5,.5 too,:F4:1 _:-:2", "Am F"),
            "g4": ("Sweet:G4:1 dreams,:E4:1 my:D4:1 friend,:E4:1 good:D4:1 night:E4:1 to:D4:.5 you!:C4:1.5", "G C"),
        },
        "order": ["g1", "g2", "g3", "g4", "g1", "g2", "g3", "g4"],
        "scenes": [
            {"lines": 2, "bg": "sunset", "cast": [DANCE("poko", 0.42, mood="happy"), FLY], "props": icons(("moon", "night,"), ("star", "stars"))},
            {"lines": 2, "bg": "bedroom", "cast": [DANCE("poko", 0.45, mood="happy"), FLY], "props": icons(("bed", "yawn~ing,"), ("heart", "dreams,"))},
            {"lines": 2, "bg": "bedroom", "cast": [DANCE("poko", 0.32, mood="happy"), DANCE("mama", 0.7, mood="happy"), FLY], "props": icons(("moon", "night,"), ("star", "stars"))},
            {"lines": 2, "bg": "bedroom", "cast": [DANCE("poko", 0.45, mood="happy"), FLY], "props": icons(("bed", "yawn~ing,"), ("heart", "dreams,"))},
        ],
        "lesson": "Time for bed! Close your sleepy eyes. Sweet dreams, little friend.",
        "tags": "good night song, bedtime song for kids, lullaby for kids, sleep song",
    },
    {
        "id": "song08", "title": "The Clean Up Song", "bpm": 112,
        "lines": {
            "c1": ("Clean:C4:.5 up,:E4:.5 clean:G4:.5 up,:G4:.5 put:A4:.5 your:A4:.5 toys:G4:1 a~way!:E4,C4:1,1 _:-:2", "C G"),
            "c2": ("Clean:C4:.5 up,:E4:.5 clean:G4:.5 up,:G4:.5 we:A4:.5 can:A4:.5 play:G4:1 an~oth~er:F4,E4,D4:.5,.5,1 day!:C4:2", "G C"),
            "c3": ("Blocks:E4:1 go:F4:.5 in:G4:.5 the:A4:.5 big:A4:.5 toy:G4:1 box,:E4:2 _:-:2", "C F"),
            "c4": ("Books:E4:1 go:F4:.5 on:G4:.5 the:A4:.5 shelf:G4:1.5 so:F4:.5 neat,:E4:1.5 _:-:2", "C G"),
            "c5": ("Help~ing:F4,E4:.5,.5 out:D4:1 is:E4:.5 such:F4:.5 a:G4:.5 treat!:C4:2.5 _:-:2", "G C"),
        },
        "order": ["c1", "c2", "c3", "c4", "c5", "c1", "c2"],
        "scenes": [
            {"lines": 2, "bg": "bedroom", "cast": [DANCE("poko", 0.45, mood="happy"), FLY], "props": icons(("toyBox", "toys"), ("calendar", "day!"))},
            {"lines": 3, "bg": "bedroom", "cast": [DANCE("poko", 0.45, mood="happy"), FLY], "props": icons(("toyBox", "box,"), ("book", "Books"), ("star", "treat!"))},
            {"lines": 2, "bg": "home", "cast": [DANCE("poko", 0.32, mood="happy"), DANCE("mama", 0.7, mood="happy"), FLY], "props": icons(("toyBox", "toys"), ("clap", "play"))},
        ],
        "lesson": "When playtime is over, we clean up together. Toys in the box, books on the shelf!",
        "tags": "clean up song, tidy up song for kids, toddler songs, good habits song",
    },
    {
        "id": "song09", "title": "The Animal Sounds Song", "bpm": 108, "keys": "marimba",
        "lines": {
            "a1": ("The:C4:.5 cow:E4:.5 says:G4:1 moo,:A4:1 moo,:A4:1 moo!:G4:2 _:-:2", "C C"),
            "a2": ("The:C4:.5 duck:E4:.5 says:G4:1 quack,:F4:1 quack,:F4:1 quack!:E4:2 _:-:2", "F C"),
            "a3": ("The:C4:.5 sheep:E4:.5 says:G4:1 baa,:A4:1 baa,:A4:1 baa!:G4:2 _:-:2", "Am F"),
            "a4": ("The:C4:.5 dog:E4:.5 says:G4:1 woof,:F4:1 woof,:E4:1 woof!:D4:2 _:-:2", "G G"),
            "a5": ("The:C4:.5 cat:E4:.5 says:G4:1 me~ow,:A4,G4:.5,.5 me~ow!:F4,E4:.5,1.5 _:-:3", "F C"),
            "a6": ("Sing:E4:.5 the:E4:.5 an~i~mal:G4,G4,A4:.5,.5,1 song:G4:1 with:F4:.5 me!:E4:1.5 _:-:2", "G C"),
        },
        "order": ["a1", "a2", "a3", "a4", "a5", "a6", "a1", "a2", "a3", "a4", "a5", "a6"],
        "scenes": [
            {"lines": 2, "bg": "parkBusy", "cast": [DANCE("poko", 0.4, mood="happy"), FLY], "props": icons(("cow", "cow"), ("duck", "duck"))},
            {"lines": 2, "bg": "park", "cast": [DANCE("poko", 0.4, mood="happy"), FLY], "props": icons(("sheep", "sheep"), ("dog", "dog"))},
            {"lines": 2, "bg": "parkBusy", "cast": [DANCE("poko", 0.32, mood="happy"), DANCE("lulu", 0.68, mood="happy"), FLY], "props": icons(("cat", "cat"), ("music", "song"))},
            {"lines": 2, "bg": "park", "cast": [DANCE("poko", 0.32, mood="happy"), DANCE("kai", 0.68, mood="happy"), FLY], "props": icons(("cow", "cow"), ("duck", "duck"))},
            {"lines": 2, "bg": "parkBusy", "cast": [DANCE("poko", 0.4, mood="happy"), FLY], "props": icons(("sheep", "sheep"), ("dog", "dog"))},
            {"lines": 2, "bg": "sunset", "cast": [DANCE("poko", 0.32, mood="happy"), DANCE("lulu", 0.68, mood="happy"), FLY], "props": icons(("cat", "cat"), ("music", "song"))},
        ],
        "lesson": "Moo, quack, baa, woof, meow! Can you make the animal sounds?",
        "tags": "animal sounds song, farm animals for kids, animal songs for toddlers, nursery rhymes",
    },
    {
        "id": "song10", "title": "The Yummy Fruit Song", "bpm": 104, "keys": "marimba",
        "lines": {
            "f1": ("Ap~ples:G4,E4:.5,.5 are:G4:.5 red,:A4:1.5 ba~na~nas:G4,F4,E4:.5,.5,.5 are:D4:.5 yel~low,:E4,C4:1,2", "C C"),
            "f2": ("Or~an~ges:E4,F4,G4:.5,.5,.5 are:A4:.5 or~ange,:G4,E4:.5,1.5 grapes:F4:1 are:E4:.5 pur~ple:D4,D4:.5,1 _:-:1", "F G"),
            "f3": ("Yum~my,:A4,G4:.5,.5 yum~my,:A4,G4:.5,.5 fruit:E4:1 is:F4:.5 good:G4:.5 for:E4:1 you,:D4:3", "Am G"),
            "f4": ("Eat:E4:.5 a:F4:.5 rain~bow:G4,A4:.5,.5 ev~ery:G4,E4:.5,.5 day!:C4:3 _:-:2", "G C"),
        },
        "order": ["f1", "f2", "f3", "f4", "f1", "f2", "f3", "f4"],
        "scenes": [
            {"lines": 2, "bg": "kitchen", "cast": [DANCE("poko", 0.42, mood="happy"), FLY], "props": icons(("apple", "Ap~ples"), ("banana", "ba~na~nas"), ("orange", "Or~an~ges"), ("grapes", "grapes"))},
            {"lines": 2, "bg": "kitchen", "cast": [DANCE("poko", 0.32, mood="happy"), DANCE("mama", 0.7, mood="happy"), FLY], "props": icons(("heart", "good"), ("watermelon", "rain~bow"))},
            {"lines": 2, "bg": "parkBusy", "cast": [DANCE("poko", 0.42, mood="happy"), FLY], "props": icons(("apple", "Ap~ples"), ("banana", "ba~na~nas"), ("orange", "Or~an~ges"), ("grapes", "grapes"))},
            {"lines": 2, "bg": "kitchen", "cast": [DANCE("poko", 0.32, mood="happy"), DANCE("grandma", 0.7, mood="happy"), FLY], "props": icons(("heart", "good"), ("watermelon", "rain~bow"))},
        ],
        "lesson": "Red apples, yellow bananas, orange oranges and purple grapes. Eat a rainbow every day!",
        "tags": "fruit song for kids, healthy eating song, learn fruits, colours and fruits",
    },
    {
        "id": "song11", "title": "The Shapes Song", "bpm": 108,
        "lines": {
            "s1": ("A:C4:.5 cir~cle:E4,G4:.5,1 is:G4:.5 round,:A4:1.5 round,:G4:1 round,:E4:2 _:-:1", "C G"),
            "s2": ("A:C4:.5 square:E4:1 has:G4:.5 four:A4:1 sides:G4:1 the:F4:.5 same,:E4:1.5 _:-:2", "F C"),
            "s3": ("A:C4:.5 tri~an~gle:E4,G4,A4:.5,.5,.5 has:G4:.5 three:F4:1 points,:E4:1 one,:D4:1 two,:E4:1 three!:C4:1.5", "Am G"),
            "s4": ("Shapes,:G4:1 shapes,:E4:1 shapes:G4:.5 are:A4:.5 ev~ery~where!:G4,F4,E4:1,1,1 _:-:2", "G C"),
        },
        "order": ["s1", "s2", "s3", "s4", "s1", "s2", "s3", "s4"],
        "scenes": [
            {"lines": 2, "bg": "classroom", "cast": [DANCE("poko", 0.4, mood="happy"), FLY], "props": icons(("shapeCircle", "cir~cle"), ("shapeSquare", "square"))},
            {"lines": 2, "bg": "classroom", "cast": [DANCE("poko", 0.32, mood="happy"), DANCE("teacher", 0.7, mood="happy"), FLY], "props": icons(("shapeTriangle", "tri~an~gle"), ("star", "ev~ery~where!"))},
            {"lines": 2, "bg": "parkBusy", "cast": [DANCE("poko", 0.4, mood="happy"), FLY], "props": icons(("shapeCircle", "cir~cle"), ("shapeSquare", "square"))},
            {"lines": 2, "bg": "classroom", "cast": [DANCE("poko", 0.32, mood="happy"), DANCE("kai", 0.68, mood="happy"), FLY], "props": icons(("shapeTriangle", "tri~an~gle"), ("star", "ev~ery~where!"))},
        ],
        "lesson": "A circle is round, a square has four sides, and a triangle has three points. Shapes are everywhere!",
        "tags": "shapes song for kids, learn shapes, circle square triangle, preschool learning song",
    },
    {
        "id": "song12", "title": "The Feelings Song", "bpm": 100,
        "lines": {
            "e1": ("When:C4:.5 I'm:E4:.5 hap~py,:G4,G4:.5,.5 I:A4:.5 smile:G4:1 so:F4:.5 wide,:E4:2 _:-:2", "C G"),
            "e2": ("When:C4:.5 I'm:E4:.5 sad,:G4:1 I:A4:.5 ask:G4:.5 for:F4:.5 a:F4:.5 hug,:E4:2 _:-:2", "F C"),
            "e3": ("When:C4:.5 I'm:E4:.5 an~gry,:G4,A4:.5,.5 I:G4:.5 breathe:F4:1.5 in:E4:.5 slow,:D4:2 _:-:1.5", "Am G"),
            "e4": ("When:C4:.5 I'm:E4:.5 scared,:G4:1 I:A4:.5 tell:G4:.5 a:F4:.5 grown~up:E4,D4:.5,.5 I:E4:.5 know!:C4:1.5 _:-:1.5", "G C"),
            "e5": ("All:E4:1 my:F4:.5 feel~ings:G4,A4:.5,1 are:G4:.5 o~kay,:F4,E4:.5,2 _:-:2", "F C"),
            "e6": ("I:E4:.5 can:F4:.5 talk:G4:1 a~bout:A4,G4:.5,.5 them:F4:.5 ev~ery:E4,D4:.5,.5 day!:C4:2 _:-:1.5", "G C"),
        },
        "order": ["e1", "e2", "e3", "e4", "e5", "e6", "e5", "e6"],
        "scenes": [
            {"lines": 2, "bg": "parkBusy", "cast": [DANCE("poko", 0.32, mood="happy"), DANCE("mama", 0.7, mood="happy"), FLY], "props": icons(("faceHappy", "smile"), ("faceSad", "sad,"), ("hug", "hug,"))},
            {"lines": 2, "bg": "home", "cast": [DANCE("poko", 0.42, mood="happy"), FLY], "props": icons(("faceAngry", "an~gry,"), ("flower", "breathe"), ("faceScared", "scared,"))},
            {"lines": 2, "bg": "sunset", "cast": [DANCE("poko", 0.32, mood="happy"), DANCE("lulu", 0.68, mood="happy"), FLY], "props": icons(("heart", "feel~ings"), ("speech", "talk"))},
            {"lines": 2, "bg": "parkBusy", "cast": [DANCE("poko", 0.32, mood="happy"), DANCE("kai", 0.68, mood="happy"), FLY], "props": icons(("heart", "feel~ings"), ("speech", "talk"))},
        ],
        "lesson": "Happy, sad, angry or scared: all feelings are okay, and we can talk about them.",
        "tags": "feelings song for kids, emotions song, social emotional learning, kids songs",
    },
    {
        "id": "song13", "title": "The Weather Song", "bpm": 104,
        "lines": {
            "w1": ("Sun~ny:G4,E4:.5,.5 day,:G4:1 sun~ny:A4,G4:.5,.5 day,:E4:1 put:F4:.5 your:F4:.5 sun~hat:E4,D4:.5,.5 on!:C4:2", "C G"),
            "w2": ("Rain~y:A4,F4:.5,.5 day,:A4:1 rain~y:G4,E4:.5,.5 day,:G4:1 um~brel~la:F4,E4,D4:.5,.5,1 time!:C4:2", "F C"),
            "w3": ("Wind~y:E4,G4:.5,.5 day,:A4:1 fly:G4:.5 a:F4:.5 kite!:E4:1.5 Snow~y:D4,E4:.5,.5 day,:F4:1 _:-:1.5", "Am G"),
            "w4": ("What's:E4:.5 the:F4:.5 weath~er:G4,A4:.5,.5 like:G4:1 to~day?:D4,C4:1,2 _:-:2", "G C"),
        },
        "order": ["w1", "w2", "w3", "w4", "w1", "w2", "w3", "w4"],
        "scenes": [
            {"lines": 2, "bg": "park", "cast": [DANCE("poko", 0.42, mood="happy"), FLY], "props": icons(("sun", "Sun~ny"), ("sunHat", "sun~hat"), ("rainIcon", "Rain~y"), ("umbrella", "um~brel~la"))},
            {"lines": 2, "bg": "parkBusy", "cast": [DANCE("poko", 0.32, mood="happy"), DANCE("lulu", 0.68, mood="happy"), FLY], "props": icons(("wind", "Wind~y"), ("kite", "kite!"), ("snowflake", "Snow~y"), ("cloud", "weath~er"))},
            {"lines": 2, "bg": "street", "cast": [DANCE("poko", 0.42, mood="happy"), FLY], "props": icons(("sun", "Sun~ny"), ("sunHat", "sun~hat"), ("rainIcon", "Rain~y"), ("umbrella", "um~brel~la"))},
            {"lines": 2, "bg": "sunset", "cast": [DANCE("poko", 0.32, mood="happy"), DANCE("mama", 0.7, mood="happy"), FLY], "props": icons(("wind", "Wind~y"), ("kite", "kite!"), ("snowflake", "Snow~y"), ("cloud", "weath~er"))},
        ],
        "lesson": "Sunny, rainy, windy or snowy: what's the weather like today?",
        "tags": "weather song for kids, sunny rainy windy, learn weather, preschool songs",
    },
    {
        "id": "song14", "title": "The Please and Thank You Song", "bpm": 108,
        "lines": {
            "p1": ("Say:C4:.5 please,:E4:1 say:G4:.5 please,:A4:1 when:G4:.5 you:F4:.5 want:E4:.5 a:D4:.5 turn,:E4:1 _:-:2", "C G"),
            "p2": ("Say:C4:.5 thank:E4:.5 you,:G4:1 say:A4:.5 thank:G4:.5 you,:E4:1 it's:F4:.5 so:E4:.5 nice:D4:1 to:D4:.5 learn!:C4:1.5", "G C"),
            "p3": ("Ex~cuse:E4,F4:.5,.5 me,:G4:1 I'm:A4:.5 sor~ry,:G4,E4:.5,1 too,:F4:1 _:-:3", "Am F"),
            "p4": ("Mag~ic:G4,A4:.5,.5 words:G4:1 for:E4:.5 me:F4:.5 and:E4:.5 you!:D4:2.5 _:-:2", "G C"),
        },
        "order": ["p1", "p2", "p3", "p4", "p1", "p2", "p3", "p4"],
        "scenes": [
            {"lines": 2, "bg": "parkBusy", "cast": [DANCE("poko", 0.32, mood="happy"), DANCE("kai", 0.68, mood="happy"), FLY], "props": icons(("please", "please,"), ("ball2", "turn,"), ("heart", "thank"))},
            {"lines": 2, "bg": "classroom", "cast": [DANCE("poko", 0.32, mood="happy"), DANCE("teacher", 0.7, mood="happy"), FLY], "props": icons(("speech", "Ex~cuse"), ("hug", "sor~ry,"), ("star", "Mag~ic"))},
            {"lines": 2, "bg": "home", "cast": [DANCE("poko", 0.32, mood="happy"), DANCE("grandma", 0.7, mood="happy"), FLY], "props": icons(("please", "please,"), ("ball2", "turn,"), ("heart", "thank"))},
            {"lines": 2, "bg": "parkBusy", "cast": [DANCE("poko", 0.32, mood="happy"), DANCE("lulu", 0.68, mood="happy"), FLY], "props": icons(("speech", "Ex~cuse"), ("friends", "Mag~ic"), ("star", "you!"))},
        ],
        "lesson": "Please, thank you, excuse me and sorry are magic words that make everyone smile.",
        "tags": "please and thank you song, manners song for kids, magic words, polite kids",
    },
]
