"""Original Poko & Tiki sing-along songs: words, melodies and chords (all written for this channel).

Each line is 8 beats (two bars of 4/4) and has one chord per bar.
Token: word:NOTE:beats, with "~" between the syllables of a longer word ("Po~ko:G4,E4:.5,.5").
A rest is "_:-:beats". "order" plays the lines in that order between a 2-bar intro and outro.
Scenes group the lines for the picture: background, cast and the icons that pop up on a word.
"""

DANCE = lambda who, x, **k: {"who": who, "x": x, "action": "dance", **k}
FLY = {"who": "tiki", "x": 0.72, "y": 0.42, "action": "fly"}

SONGS = [
    {
        "id": "song01",
        "title": "The Poko & Tiki Song",
        "bpm": 100,
        "lines": {
            "v1": ("Hel~lo,:C4,E4:.5,.5 hel~lo,:C4,E4:.5,.5 it's:G4:.5 Po~ko:A4,G4:.5,.5 the:E4:.5 bear!:G4:2 _:-:2", "C C"),
            "v2": ("Ti~ki:A4,A4:.5,.5 the:G4:.5 bird:E4:.5 is:F4:.5 fly~ing:A4,G4:.5,.5 up:F4:.5 there!:E4:2 _:-:2", "F C"),
            "v3": ("Ev~ery:E4,F4:.5,.5 day:G4:1 a:A4:.5 sto~ry:G4,F4:.5,1 new,:E4:2 _:-:2", "Am C"),
            "v4": ("Po~ko:D4,E4:.5,.5 and:F4:.5 Ti~ki,:G4,A4:.5,1 we:G4:.5 love:F4:.5 you!:D4:2 _:-:2", "F G"),
            "c1": ("Po~ko,:G4,E4:.5,.5 Po~ko,:G4,E4:.5,.5 lit~tle:A4,G4:.5,.5 blue:F4:1 bear!:E4:2 _:-:2", "C C"),
            "c2": ("Ti~ki,:A4,F4:.5,.5 Ti~ki,:A4,F4:.5,.5 up:G4:1 in:F4:.5 the:E4:.5 air!:D4:2 _:-:2", "F G"),
            "c3": ("Come:E4:.5 and:E4:.5 learn:G4:1 and:E4:.5 sing:A4:.5 a~long,:G4,A4:1,2 _:-:2", "Am F"),
            "c4": ("This:G4:.5 is:G4:.5 the:G4:.5 Po~ko:A4,G4:.5,.5 and:F4:.5 Ti~ki:E4,D4:.5,.5 song!:C4:2 _:-:2", "G C"),
        },
        "order": ["v1", "v2", "v3", "v4", "c1", "c2", "c3", "c4", "c1", "c2", "c3", "c4"],
        "scenes": [
            {"lines": 4, "bg": "park", "cast": [DANCE("poko", 0.4, mood="happy"), FLY],
             "props": [{"kind": "icons", "items": [{"icon": "heart", "word": "love"}, {"icon": "book", "word": "story"}]}]},
            {"lines": 4, "bg": "sunset", "cast": [DANCE("poko", 0.32, mood="happy"), DANCE("lulu", 0.68, mood="happy"), FLY],
             "props": [{"kind": "icons", "items": [{"icon": "music", "word": "sing"}, {"icon": "heart", "word": "song!"}]}]},
            {"lines": 4, "bg": "parkBusy", "cast": [DANCE("poko", 0.3, mood="happy"), DANCE("mama", 0.68, mood="happy"), FLY],
             "props": [{"kind": "icons", "items": [{"icon": "music", "word": "sing"}, {"icon": "star", "word": "song!"}]}]},
        ],
        "lesson": "Sing along with Poko the little blue bear and Tiki the bird!",
        "tags": "kids songs, theme song, sing along songs for kids, nursery rhymes",
    },
    {
        "id": "song02",
        "title": "The Brush Your Teeth Song",
        "bpm": 108,
        "lines": {
            "a1": ("Brush,:C4:1 brush,:E4:1 brush:G4:.5 your:G4:.5 teeth,:G4:1 brush:A4:.5 them:G4:.5 ev~ery:F4,E4:.5,.5 day!:D4:2", "C G"),
            "a2": ("Brush,:C4:1 brush,:E4:1 brush:G4:.5 your:G4:.5 teeth,:A4:1 make:G4:.5 the:F4:.5 germs:E4:.5 go:D4:.5 a~way!:D4,C4:.5,1.5", "F C"),
            "b1": ("Up:E4:.5 and:E4:.5 down:G4:1 and:E4:.5 round:A4:.5 and:G4:.5 round,:E4:.5 top:A4:1 teeth,:G4:1 bot~tom:F4,E4:.5,.5 too!:D4:1", "C G"),
            "b2": ("Mor~ning:E4,F4:.5,.5 time:G4:1 and:A4:.5 night:G4:.5 time:F4:1 too,:E4:2 _:-:2", "C Am"),
            "b3": ("That's:G4:.5 what:G4:.5 Po~ko:A4,G4:.5,.5 likes:F4:1 to:D4:1 do!:C4:2 _:-:2", "G C"),
            "b4": ("Spit:E4:.5 it:E4:.5 out:G4:1 and:E4:.5 rinse:A4:.5 it:G4:.5 clean,:E4:.5 show:F4:1 your:F4:1 shi~ny:A4,G4:.5,.5 smile!:E4:1", "C F"),
        },
        "order": ["a1", "a2", "b1", "b2", "b3", "b4", "a1", "a2"],
        "scenes": [
            {"lines": 2, "bg": "bathroom", "cast": [DANCE("poko", 0.45, mood="happy"), FLY],
             "props": [{"kind": "icons", "items": [{"icon": "toothbrush", "word": "brush"}, {"icon": "tooth", "word": "teeth,"}, {"icon": "calendar", "word": "day!"}]}]},
            {"lines": 2, "bg": "bathroom", "cast": [DANCE("poko", 0.45, mood="happy"), FLY],
             "props": [{"kind": "icons", "items": [{"icon": "up", "word": "Up"}, {"icon": "sun", "word": "time"}, {"icon": "moon", "word": "night"}]}]},
            {"lines": 2, "bg": "bedroom", "cast": [DANCE("poko", 0.45, mood="happy"), FLY],
             "props": [{"kind": "icons", "items": [{"icon": "water", "word": "rinse"}, {"icon": "faceHappy", "word": "smile!"}]}]},
            {"lines": 2, "bg": "bathroom", "cast": [DANCE("poko", 0.32, mood="happy"), DANCE("mama", 0.7, mood="happy"), FLY],
             "props": [{"kind": "icons", "items": [{"icon": "toothbrush", "word": "brush"}, {"icon": "tooth", "word": "teeth,"}, {"icon": "star", "word": "a~way!"}]}]},
        ],
        "lesson": "Brush your teeth in the morning and at night: up and down, round and round, then spit and rinse.",
        "tags": "brush your teeth song, toothbrushing song for kids, healthy habits song",
    },
    {
        "id": "song03",
        "title": "The Wash Your Hands Song",
        "bpm": 104,
        "lines": {
            "a1": ("Wash,:G4:1 wash,:G4:1 wash:E4:.5 your:F4:.5 hands,:G4:1 with:G4:.5 soap:A4:1 and:G4:.5 wa~ter:F4,E4:.5,.5 too!:D4:1", "C G"),
            "a2": ("Wash,:G4:1 wash,:G4:1 wash:E4:.5 your:F4:.5 hands,:G4:1 scrub:A4:.5 the:G4:.5 germs:F4:1 a~way!:E4,C4:.5,1.5", "C C"),
            "b1": ("Rub:E4:.5 the:F4:.5 front:G4:1 and:E4:.5 rub:A4:.5 the:G4:.5 back,:F4:.5 and:E4:.5 in:F4:.5 be~tween:G4,A4:.5,.5 each:E4:1 one!:D4:1", "F G"),
            "b2": ("Count:E4:1 to:E4:.5 twen~ty:G4,G4:.5,1 nice:A4:.5 and:G4:.5 slow,:E4:2 _:-:2", "C Am"),
            "b3": ("Then:D4:.5 rinse:F4:1 and:E4:.5 dry,:D4:1 let's:D4:1 go!:C4:2 _:-:2", "G C"),
        },
        "order": ["a1", "a2", "b1", "b2", "b3", "a1", "a2"],
        "scenes": [
            {"lines": 2, "bg": "bathroom", "cast": [DANCE("poko", 0.45, mood="happy"), FLY],
             "props": [{"kind": "icons", "items": [{"icon": "hand", "word": "hands,"}, {"icon": "soap", "word": "soap"}, {"icon": "water", "word": "wa~ter"}]}]},
            {"lines": 3, "bg": "bathroom", "cast": [DANCE("poko", 0.45, mood="happy"), FLY],
             "props": [{"kind": "icons", "items": [{"icon": "hand", "word": "front"}, {"icon": "clock2", "word": "Count"}, {"icon": "towel", "word": "dry,"}]}]},
            {"lines": 2, "bg": "kitchen", "cast": [DANCE("poko", 0.32, mood="happy"), DANCE("mama", 0.7, mood="happy"), FLY],
             "props": [{"kind": "icons", "items": [{"icon": "soap", "word": "hands,"}, {"icon": "star", "word": "a~way!"}]}]},
        ],
        "lesson": "Wash your hands with soap and water: rub the front, the back and in between, count to twenty, then rinse and dry.",
        "tags": "wash your hands song, handwashing song for kids, healthy habits song",
    },
    {
        "id": "song04",
        "title": "The Counting Song: 1 to 10",
        "bpm": 112,
        "lines": {
            "n1": ("One,:C4:1 two,:D4:1 three,:E4:1 four,:F4:1 five!:G4:2 _:-:2", "C C"),
            "n2": ("Po~ko:A4,G4:.5,.5 jumps:A4:1 up:G4:1 high,:E4:1 so:F4:1 high!:D4:1 _:-:2", "F G"),
            "n3": ("Six,:G4:1 se~ven,:F4,E4:.5,.5 eight,:D4:1 nine,:E4:1 ten!:C4:2 _:-:2", "G C"),
            "n4": ("Ti~ki:E4,G4:.5,.5 claps:A4:1 for:G4:1 ev~ery:F4,E4:.5,.5 friend!:D4:2 _:-:2", "F G"),
            "n5": ("Let's:C4:.5 count:E4:.5 a~gain:G4,A4:.5,.5 from:G4:.5 one:E4:.5 to:D4:1 ten!:C4:2 _:-:2", "G C"),
        },
        "order": ["n1", "n2", "n3", "n4", "n1", "n2", "n3", "n5"],
        "scenes": [
            {"lines": 2, "bg": "parkBusy", "cast": [DANCE("poko", 0.45, mood="happy"), FLY],
             "props": [{"kind": "icons", "items": [{"icon": "star", "word": "One,"}, {"icon": "star", "word": "two,"}, {"icon": "star", "word": "three,"}, {"icon": "star", "word": "four,"}, {"icon": "star", "word": "five!"}]}]},
            {"lines": 2, "bg": "parkBusy", "cast": [DANCE("poko", 0.32, mood="happy"), DANCE("kai", 0.7, mood="happy"), FLY],
             "props": [{"kind": "icons", "items": [{"icon": "heart", "word": "Six,"}, {"icon": "heart", "word": "se~ven,"}, {"icon": "heart", "word": "eight,"}, {"icon": "heart", "word": "nine,"}, {"icon": "heart", "word": "ten!"}]}]},
            {"lines": 2, "bg": "sunset", "cast": [DANCE("poko", 0.45, mood="happy"), FLY],
             "props": [{"kind": "icons", "items": [{"icon": "dotRed", "word": "One,"}, {"icon": "dotBlue", "word": "two,"}, {"icon": "dotYellow", "word": "three,"}, {"icon": "dotGreen", "word": "four,"}, {"icon": "dotPurple", "word": "five!"}]}]},
            {"lines": 2, "bg": "sunset", "cast": [DANCE("poko", 0.32, mood="happy"), DANCE("lulu", 0.7, mood="happy"), FLY],
             "props": [{"kind": "icons", "items": [{"icon": "dotOrange", "word": "Six,"}, {"icon": "dotPink", "word": "se~ven,"}, {"icon": "dotTeal", "word": "eight,"}, {"icon": "dotBrown", "word": "nine,"}, {"icon": "star", "word": "ten!"}]}]},
        ],
        "lesson": "Count from one to ten with Poko and Tiki!",
        "tags": "counting song, numbers song for kids, count to 10, learn numbers",
    },
    {
        "id": "song05",
        "title": "The Colours Song",
        "bpm": 100,
        "lines": {
            "k1": ("Red,:C4:1 red,:C4:1 an:E4:.5 ap~ple:G4,G4:.5,.5 is:A4:.5 red!:G4:2 _:-:2", "C C"),
            "k2": ("Yel~low,:A4,A4:.5,.5 yel~low,:G4,G4:.5,.5 the:F4:.5 sun:A4:1 is:G4:.5 yel~low!:F4,E4:1,1 _:-:2", "F C"),
            "k3": ("Green,:D4:1 green,:D4:1 a:F4:.5 leaf:A4:1 is:G4:.5 green!:D4:2 _:-:2", "Dm G"),
            "k4": ("Blue,:E4:1 blue,:E4:1 the:F4:.5 sky:G4:1 is:E4:.5 blue!:C4:2 _:-:2", "C C"),
            "k5": ("Pur~ple:E4,F4:.5,.5 grapes:G4:1 and:A4:1 or~ange:G4,F4:.5,.5 too,:E4:2 _:-:2", "F Am"),
            "k6": ("So:D4:.5 ma~ny:E4,F4:.5,.5 col~ours,:G4,A4:.5,.5 me:E4:1 and:D4:.5 you!:C4:2 _:-:2", "G C"),
        },
        "order": ["k1", "k2", "k3", "k4", "k5", "k6", "k1", "k2", "k3", "k4", "k5", "k6"],
        "scenes": [
            {"lines": 3, "bg": "parkBusy", "cast": [DANCE("poko", 0.45, mood="happy"), FLY],
             "props": [{"kind": "icons", "items": [{"icon": "apple", "word": "ap~ple"}, {"icon": "sun", "word": "sun"}, {"icon": "leaf", "word": "leaf"}]}]},
            {"lines": 3, "bg": "beach", "cast": [DANCE("poko", 0.45, mood="happy"), FLY],
             "props": [{"kind": "icons", "items": [{"icon": "dotBlue", "word": "sky"}, {"icon": "grapes", "word": "grapes"}, {"icon": "orange", "word": "or~ange"}]}]},
            {"lines": 3, "bg": "sunset", "cast": [DANCE("poko", 0.32, mood="happy"), DANCE("rosa", 0.7, mood="happy"), FLY],
             "props": [{"kind": "icons", "items": [{"icon": "dotRed", "word": "Red,"}, {"icon": "dotYellow", "word": "Yel~low,"}, {"icon": "dotGreen", "word": "Green,"}]}]},
            {"lines": 3, "bg": "sunset", "cast": [DANCE("poko", 0.32, mood="happy"), DANCE("rosa", 0.7, mood="happy"), FLY],
             "props": [{"kind": "icons", "items": [{"icon": "dotBlue", "word": "Blue,"}, {"icon": "dotPurple", "word": "Pur~ple"}, {"icon": "dotOrange", "word": "or~ange"}]}]},
        ],
        "lesson": "Red like an apple, yellow like the sun, green like a leaf and blue like the sky!",
        "tags": "colours song, colors song for kids, learn colours, preschool song",
    },
    {
        "id": "song06",
        "title": "Stop, Look and Listen: Road Safety Song",
        "bpm": 100,
        "lines": {
            "r1": ("Stop,:G4:1 look:E4:1 and:E4:.5 lis~ten:F4,D4:.5,1 be~fore:D4,E4:.5,.5 you:F4:.5 cross:E4:.5 the:E4:.5 street!:D4:1.5", "C G"),
            "r2": ("Hold:G4:1 your:E4:.5 grown~up's:G4,A4:.5,.5 hand,:G4:1.5 and:F4:.5 wait:E4:1 for:D4:.5 the:D4:.5 green!:C4:1.5", "C C"),
            "r3": ("Look:E4:.5 left,:G4:1 look:E4:.5 right,:A4:1 look:E4:.5 left:G4:.5 a~gain,:F4,E4:2,2", "C Am"),
            "r4": ("If:D4:.5 it's:E4:.5 clear,:F4:1 then:E4:.5 off:D4:.5 we:E4:.5 go,:F4:.5 my:D4:1 friend!:C4:1 _:-:2", "G C"),
        },
        "order": ["r1", "r2", "r3", "r4", "r1", "r2", "r3", "r4"],
        "scenes": [
            {"lines": 2, "bg": "street", "cast": [DANCE("poko", 0.4, mood="happy"), FLY],
             "props": [{"kind": "icons", "items": [{"icon": "stopHand", "word": "Stop,"}, {"icon": "eyes", "word": "look"}, {"icon": "ear", "word": "lis~ten"}, {"icon": "hand", "word": "Hold"}]}]},
            {"lines": 2, "bg": "street", "cast": [DANCE("poko", 0.4, mood="happy"), FLY],
             "props": [{"kind": "icons", "items": [{"icon": "eyes", "word": "left,"}, {"icon": "eyes", "word": "right,"}, {"icon": "go", "word": "go,"}]}]},
            {"lines": 2, "bg": "street", "cast": [DANCE("poko", 0.32, mood="happy"), DANCE("mama", 0.7, mood="happy"), FLY],
             "props": [{"kind": "icons", "items": [{"icon": "stopHand", "word": "Stop,"}, {"icon": "eyes", "word": "look"}, {"icon": "ear", "word": "lis~ten"}, {"icon": "hand", "word": "Hold"}]}]},
            {"lines": 2, "bg": "street", "cast": [DANCE("poko", 0.32, mood="happy"), DANCE("mama", 0.7, mood="happy"), FLY],
             "props": [{"kind": "icons", "items": [{"icon": "eyes", "word": "left,"}, {"icon": "eyes", "word": "right,"}, {"icon": "go", "word": "go,"}]}]},
        ],
        "lesson": "Stop, look and listen before you cross. Hold a grown-up's hand, look left, right and left again.",
        "tags": "road safety song, crossing the road song, safety song for kids",
    },
]

from songs_more import MORE  # noqa: E402  (song07-song14)
SONGS += MORE
