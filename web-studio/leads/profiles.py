import re

"""Cuisine profiles for preview sites, so each business sees a sample menu that fits its food.

Each profile overrides the demo template's menu and a few text keys in all three languages.
"Arab" businesses use the restaurant and café demos unchanged.
"""

GENERIC_REVIEWS = {
    'rev1': {'en': '“Generous portions, and the food comes out hot.”', 'ar': '«كميات سخية، والأكل يوصل ساخن.»', 'ms': '“Portion besar, dan makanan sampai panas.”'},
    'rev2': {'en': '“Ordered on WhatsApp and it was ready when I arrived.”', 'ar': '«طلبت عبر واتساب وكان جاهز لما وصلت.»', 'ms': '“Pesan melalui WhatsApp, siap bila saya sampai.”'},
    'rev3': {'en': '“Booked a table for the whole family in a minute.”', 'ar': '«حجزت طاولة للعائلة كلها في دقيقة.»', 'ms': '“Tempah meja untuk seluruh keluarga dalam seminit.”'},
}
GENERIC_GROUP = {'grp_note': {
    'en': 'Includes starters, mains, dessert and drinks. Private area for bigger groups.',
    'ar': 'تشمل المقبلات والأطباق الرئيسية والحلى والمشروبات. مكان خاص للمجموعات الكبيرة.',
    'ms': 'Termasuk pembuka selera, hidangan utama, pencuci mulut dan minuman. Ruang khas untuk kumpulan besar.'}}


def item(id_, course, price, en, ar, ms, den, dar, dms, tags=None):
    d = {'id': id_, 'c': course, 'price': price, 'name': {'en': en, 'ar': ar, 'ms': ms}, 'desc': {'en': den, 'ar': dar, 'ms': dms}}
    if tags:
        d['tags'] = tags
    return d


def courses(grill, main, mezze, sweet):
    return [
        {'id': 'all', 'name': {'en': 'All', 'ar': 'الكل', 'ms': 'Semua'}},
        {'id': 'grill', 'name': grill}, {'id': 'main', 'name': main},
        {'id': 'mezze', 'name': mezze}, {'id': 'sweet', 'name': sweet},
    ]


RESTAURANT = {
    'malay': {
        'text': {
            'eyebrow': {'en': 'Malaysian kitchen · Jalan Ampang', 'ar': 'مطبخ ماليزي · جالان أمبانغ', 'ms': 'Masakan Malaysia · Jalan Ampang'},
            'h1': {'en': 'Home-style food, cooked fresh every day.', 'ar': 'أكل بيتي، يُطبخ طازجًا كل يوم.', 'ms': 'Masakan ala rumah, dimasak segar setiap hari.'},
            'lead': {'en': 'Nasi lemak, tom yam, ikan bakar and more. Order for pickup or delivery on WhatsApp, or book a table for the family.',
                     'ar': 'نسي لمق، توم يام، سمك مشوي وأكثر. اطلب للاستلام أو التوصيل عبر واتساب، أو احجز طاولة للعائلة.',
                     'ms': 'Nasi lemak, tom yam, ikan bakar dan banyak lagi. Pesan untuk ambil sendiri atau penghantaran melalui WhatsApp, atau tempah meja untuk keluarga.'},
        },
        'courses': courses({'en': 'Grill & fried', 'ar': 'مشوي ومقلي', 'ms': 'Bakar & goreng'}, {'en': 'Rice & noodles', 'ar': 'أرز ونودلز', 'ms': 'Nasi & mi'},
                           {'en': 'Sides', 'ar': 'أطباق جانبية', 'ms': 'Lauk tambahan'}, {'en': 'Desserts & drinks', 'ar': 'حلويات ومشروبات', 'ms': 'Pencuci mulut & minuman'}),
        'menu': [
            item('ayam', 'grill', 9, 'Ayam goreng berempah', 'دجاج مقلي بالبهارات', 'Ayam goreng berempah', 'Spiced fried chicken, crispy outside.', 'دجاج مقلي متبّل ومقرمش.', 'Ayam goreng berempah, rangup di luar.', ['sig']),
            item('ikan', 'grill', 18, 'Ikan bakar', 'سمك مشوي', 'Ikan bakar', 'Grilled fish with sambal and air asam.', 'سمك مشوي مع السمبل والصلصة الحامضة.', 'Ikan bakar dengan sambal dan air asam.', ['hot']),
            item('nlemak', 'main', 12, 'Nasi lemak ayam', 'نسي لمق بالدجاج', 'Nasi lemak ayam', 'Coconut rice, fried chicken, sambal, egg, peanuts.', 'أرز بجوز الهند مع دجاج مقلي وسمبل وبيض وفول سوداني.', 'Nasi lemak, ayam goreng, sambal, telur, kacang.', ['sig']),
            item('meegoreng', 'main', 9, 'Mee goreng mamak', 'نودلز مقلية', 'Mee goreng mamak', 'Wok-fried yellow noodles, tofu and egg.', 'نودلز صفراء مقلية مع التوفو والبيض.', 'Mi kuning goreng dengan tauhu dan telur.'),
            item('tomyam', 'main', 16, 'Tom yam seafood', 'توم يام بالمأكولات البحرية', 'Tom yam campur', 'Hot and sour soup with prawns and squid.', 'شوربة حارة حامضة بالروبيان والحبار.', 'Sup pedas masam dengan udang dan sotong.', ['hot']),
            item('ngkampung', 'main', 10, 'Nasi goreng kampung', 'أرز مقلي على الطريقة الريفية', 'Nasi goreng kampung', 'Village-style fried rice with anchovies.', 'أرز مقلي مع سمك الأنشوجة.', 'Nasi goreng dengan ikan bilis.'),
            item('sotong', 'mezze', 8, 'Sambal sotong', 'حبار بالسمبل', 'Sambal sotong', 'Squid in sweet-spicy sambal.', 'حبار بصلصة السمبل الحلوة الحارة.', 'Sotong dalam sambal manis pedas.', ['hot']),
            item('telur', 'mezze', 2, 'Telur mata', 'بيض مقلي', 'Telur mata', 'Fried egg, add to any dish.', 'بيضة مقلية تضاف لأي طبق.', 'Telur mata, tambah pada mana-mana hidangan.'),
            item('tehtarik', 'sweet', 3, 'Teh tarik', 'شاي بالحليب المسحوب', 'Teh tarik', 'Pulled milk tea, hot or iced.', 'شاي بالحليب، ساخن أو مثلّج.', 'Teh tarik panas atau ais.'),
            item('cendol', 'sweet', 6, 'Cendol', 'تشندول', 'Cendol', 'Shaved ice, coconut milk, palm sugar.', 'ثلج مبشور مع حليب جوز الهند وسكر النخيل.', 'Ais, santan dan gula melaka.', ['veg']),
        ],
    },
    'chinese': {
        'text': {
            'eyebrow': {'en': 'Chinese kitchen · Jalan Ampang', 'ar': 'مطبخ صيني · جالان أمبانغ', 'ms': 'Masakan Cina · Jalan Ampang'},
            'h1': {'en': 'Bowls of comfort, made the way you remember.', 'ar': 'أطباق دافئة بالطعم الذي تتذكره.', 'ms': 'Hidangan yang menenangkan, rasa yang anda ingat.'},
            'lead': {'en': 'Noodles, chicken rice and claypot dishes cooked fresh to order. Order ahead on WhatsApp and skip the wait.',
                     'ar': 'نودلز وأرز بالدجاج وأطباق الفخار تُطبخ طازجة عند الطلب. اطلب مسبقًا عبر واتساب ولا تنتظر.',
                     'ms': 'Mi, nasi ayam dan hidangan claypot dimasak segar. Pesan awal melalui WhatsApp, tak perlu menunggu.'},
        },
        'courses': courses({'en': 'Roast', 'ar': 'مشويات', 'ms': 'Panggang'}, {'en': 'Noodles & rice', 'ar': 'نودلز وأرز', 'ms': 'Mi & nasi'},
                           {'en': 'Small plates', 'ar': 'أطباق صغيرة', 'ms': 'Hidangan kecil'}, {'en': 'Drinks & desserts', 'ar': 'مشروبات وحلويات', 'ms': 'Minuman & pencuci mulut'}),
        'menu': [
            item('chickenrice', 'grill', 11, 'Roast chicken rice', 'أرز بالدجاج المشوي', 'Nasi ayam panggang', 'Fragrant rice, roast chicken, chilli and ginger.', 'أرز معطّر مع دجاج مشوي وصلصة الفلفل والزنجبيل.', 'Nasi wangi, ayam panggang, cili dan halia.', ['sig']),
            item('duck', 'grill', 16, 'Roast duck rice', 'أرز بالبط المشوي', 'Nasi itik panggang', 'Crispy-skinned roast duck over rice.', 'بط مشوي مقرمش على الأرز.', 'Itik panggang berkulit rangup atas nasi.'),
            item('wantan', 'main', 10, 'Wantan mee', 'نودلز ونتان', 'Mi wantan', 'Springy egg noodles with dumplings.', 'نودلز البيض مع الزلابية.', 'Mi telur kenyal dengan wantan.', ['sig']),
            item('hokkien', 'main', 12, 'Hokkien mee', 'نودلز هوكين', 'Mi Hokkien', 'Thick noodles in dark soy, wok-fried.', 'نودلز سميكة مقلية بصلصة الصويا الداكنة.', 'Mi tebal goreng dengan kicap pekat.'),
            item('claypot', 'main', 15, 'Claypot chicken rice', 'أرز بالدجاج في الفخار', 'Nasi ayam claypot', 'Cooked to order in a clay pot, about 20 minutes.', 'يُطبخ عند الطلب في وعاء فخاري، حوالي ٢٠ دقيقة.', 'Dimasak dalam periuk tanah liat, kira-kira 20 minit.'),
            item('friedrice', 'main', 10, 'Egg fried rice', 'أرز مقلي بالبيض', 'Nasi goreng telur', 'Wok-fried rice with egg and spring onion.', 'أرز مقلي بالبيض والبصل الأخضر.', 'Nasi goreng telur dengan daun bawang.'),
            item('dumplings', 'mezze', 9, 'Fried dumplings (6)', 'زلابية مقلية (٦)', 'Dumpling goreng (6)', 'Golden, crispy, with chilli oil.', 'ذهبية ومقرمشة مع زيت الفلفل.', 'Keemasan, rangup, dengan minyak cili.'),
            item('veg', 'mezze', 10, 'Stir-fried greens', 'خضار مقلية', 'Sayur goreng', 'Seasonal greens with garlic.', 'خضار موسمية بالثوم.', 'Sayur bermusim dengan bawang putih.', ['veg']),
            item('lemontea', 'sweet', 4, 'Iced lemon tea', 'شاي مثلّج بالليمون', 'Teh ais limau', 'Fresh lemon, lightly sweet.', 'ليمون طازج وحلاوة خفيفة.', 'Limau segar, kurang manis.'),
            item('jelly', 'sweet', 6, 'Herbal jelly', 'جيلي الأعشاب', 'Cincau herba', 'Cooling herbal jelly with honey.', 'جيلي أعشاب منعش بالعسل.', 'Cincau herba dengan madu.', ['veg']),
        ],
    },
    'thai': {
        'text': {
            'eyebrow': {'en': 'Thai kitchen · Jalan Ampang', 'ar': 'مطبخ تايلندي · جالان أمبانغ', 'ms': 'Masakan Thai · Jalan Ampang'},
            'h1': {'en': 'Bold Thai flavours, straight from the wok.', 'ar': 'نكهات تايلندية قوية، مباشرة من المقلاة.', 'ms': 'Rasa Thai yang berani, terus dari kuali.'},
            'lead': {'en': 'Tom yam, pad thai, green curry and mookata sets. Order on WhatsApp or book a table for the group.',
                     'ar': 'توم يام، باد تاي، كاري أخضر ووجبات المشاوي الجماعية. اطلب عبر واتساب أو احجز طاولة للمجموعة.',
                     'ms': 'Tom yam, pad thai, kari hijau dan set mookata. Pesan melalui WhatsApp atau tempah meja untuk kumpulan.'},
        },
        'courses': courses({'en': 'Mookata & grill', 'ar': 'مشاوي', 'ms': 'Mookata & bakar'}, {'en': 'Mains', 'ar': 'أطباق رئيسية', 'ms': 'Hidangan utama'},
                           {'en': 'Soups & salads', 'ar': 'شوربات وسلطات', 'ms': 'Sup & kerabu'}, {'en': 'Desserts & drinks', 'ar': 'حلويات ومشروبات', 'ms': 'Pencuci mulut & minuman'}),
        'menu': [
            item('mookata', 'grill', 59, 'Mookata set for 2', 'وجبة موكاتا لشخصين', 'Set mookata untuk 2', 'Grill-and-soup set with chicken, seafood and vegetables.', 'شواء وشوربة مع الدجاج والمأكولات البحرية والخضار.', 'Set bakar dan sup dengan ayam, makanan laut dan sayur.', ['sig']),
            item('gaiyang', 'grill', 18, 'Gai yang', 'دجاج مشوي تايلندي', 'Ayam bakar Thai', 'Thai grilled chicken with sticky rice.', 'دجاج مشوي على الطريقة التايلندية مع الأرز اللزج.', 'Ayam bakar Thai dengan pulut.'),
            item('padthai', 'main', 15, 'Pad thai', 'باد تاي', 'Pad thai', 'Rice noodles, prawns, tamarind, peanuts.', 'نودلز الأرز بالروبيان والتمر الهندي والفول السوداني.', 'Kuey teow, udang, asam jawa, kacang.', ['sig']),
            item('green', 'main', 17, 'Green curry chicken', 'كاري أخضر بالدجاج', 'Kari hijau ayam', 'Coconut green curry with Thai basil.', 'كاري أخضر بجوز الهند والريحان التايلندي.', 'Kari hijau santan dengan selasih Thai.', ['hot']),
            item('basil', 'main', 13, 'Basil chicken rice', 'أرز بالدجاج والريحان', 'Nasi ayam belacan selasih', 'Minced chicken with holy basil and fried egg.', 'دجاج مفروم بالريحان مع بيضة مقلية.', 'Ayam cincang dengan selasih dan telur mata.', ['hot']),
            item('pineapple', 'main', 16, 'Pineapple fried rice', 'أرز مقلي بالأناناس', 'Nasi goreng nanas', 'Served in the pineapple, with cashews.', 'يُقدَّم في الأناناس مع الكاجو.', 'Dihidang dalam nanas, dengan gajus.'),
            item('tomyamgoong', 'mezze', 18, 'Tom yam goong', 'توم يام بالروبيان', 'Tom yam udang', 'Hot and sour prawn soup.', 'شوربة روبيان حارة حامضة.', 'Sup udang pedas masam.', ['hot']),
            item('somtam', 'mezze', 10, 'Som tam', 'سلطة البابايا', 'Kerabu betik', 'Green papaya salad, lime and chilli.', 'سلطة البابايا الخضراء بالليمون والفلفل.', 'Kerabu betik muda, limau dan cili.', ['hot', 'veg']),
            item('mango', 'sweet', 12, 'Mango sticky rice', 'أرز لزج بالمانجو', 'Pulut mangga', 'Sweet sticky rice, fresh mango, coconut cream.', 'أرز لزج حلو مع مانجو طازج وكريمة جوز الهند.', 'Pulut manis, mangga segar, santan.', ['veg']),
            item('thaitea', 'sweet', 6, 'Thai milk tea', 'شاي تايلندي بالحليب', 'Teh susu Thai', 'Iced, creamy, lightly spiced.', 'مثلّج وكريمي بنكهة خفيفة.', 'Ais, berkrim, sedikit rempah.'),
        ],
    },
    'western': {
        'text': {
            'eyebrow': {'en': 'Restaurant & café · Jalan Ampang', 'ar': 'مطعم ومقهى · جالان أمبانغ', 'ms': 'Restoran & kafe · Jalan Ampang'},
            'h1': {'en': 'Good food, generous plates.', 'ar': 'أكل طيب، وأطباق سخية.', 'ms': 'Makanan sedap, hidangan yang memuaskan.'},
            'lead': {'en': 'Chicken chop, burgers, pasta and rice bowls made fresh. Order on WhatsApp or book a table for friends and family.',
                     'ar': 'تشيكن تشوب، برغر، باستا وأطباق أرز تُحضَّر طازجة. اطلب عبر واتساب أو احجز طاولة للأصدقاء والعائلة.',
                     'ms': 'Chicken chop, burger, pasta dan nasi mangkuk dimasak segar. Pesan melalui WhatsApp atau tempah meja untuk rakan dan keluarga.'},
        },
        'courses': courses({'en': 'Grill', 'ar': 'مشويات', 'ms': 'Panggang'}, {'en': 'Mains', 'ar': 'أطباق رئيسية', 'ms': 'Hidangan utama'},
                           {'en': 'Sides', 'ar': 'أطباق جانبية', 'ms': 'Sampingan'}, {'en': 'Desserts & drinks', 'ar': 'حلويات ومشروبات', 'ms': 'Pencuci mulut & minuman'}),
        'menu': [
            item('chop', 'grill', 18, 'Chicken chop', 'تشيكن تشوب', 'Chicken chop', 'Grilled chicken, black pepper sauce, fries.', 'دجاج مشوي بصلصة الفلفل الأسود مع البطاطس.', 'Ayam panggang, sos lada hitam, kentang goreng.', ['sig']),
            item('burger', 'grill', 17, 'Beef burger', 'برغر لحم', 'Burger daging', 'Grilled beef patty, cheese, house sauce.', 'قطعة لحم مشوية مع الجبن والصلصة الخاصة.', 'Daging panggang, keju, sos istimewa.'),
            item('fish', 'main', 20, 'Fish and chips', 'سمك وبطاطس', 'Fish and chips', 'Crispy battered fish, fries, tartar sauce.', 'سمك مقرمش مع البطاطس وصلصة التارتار.', 'Ikan bersalut rangup, kentang, sos tartar.', ['sig']),
            item('aglio', 'main', 16, 'Spaghetti aglio olio', 'سباغيتي بالثوم وزيت الزيتون', 'Spageti aglio olio', 'Garlic, chilli flakes, olive oil, prawns.', 'ثوم ورقائق الفلفل وزيت الزيتون والروبيان.', 'Bawang putih, cili, minyak zaitun, udang.', ['hot']),
            item('bowl', 'main', 15, 'Chicken rice bowl', 'طبق أرز بالدجاج', 'Nasi mangkuk ayam', 'Teriyaki chicken, rice, egg, salad.', 'دجاج ترياكي مع الأرز والبيض والسلطة.', 'Ayam teriyaki, nasi, telur, salad.'),
            item('carbonara', 'main', 17, 'Chicken carbonara', 'كاربونارا بالدجاج', 'Carbonara ayam', 'Creamy sauce, grilled chicken, mushrooms.', 'صلصة كريمية مع دجاج مشوي وفطر.', 'Sos berkrim, ayam panggang, cendawan.'),
            item('fries', 'mezze', 8, 'Cheesy fries', 'بطاطس بالجبن', 'Kentang keju', 'Fries with melted cheese sauce.', 'بطاطس مع صلصة الجبن.', 'Kentang goreng dengan sos keju.', ['veg']),
            item('salad', 'mezze', 11, 'Garden salad', 'سلطة خضراء', 'Salad taman', 'Fresh greens, house dressing.', 'خضار طازجة مع الصلصة الخاصة.', 'Sayur segar, sos istimewa.', ['veg']),
            item('brownie', 'sweet', 12, 'Brownie with ice cream', 'براوني مع آيس كريم', 'Brownie dengan aiskrim', 'Warm chocolate brownie, vanilla ice cream.', 'براوني شوكولاتة دافئ مع آيس كريم فانيلا.', 'Brownie coklat panas, aiskrim vanila.', ['veg']),
            item('mocktail', 'sweet', 9, 'Fruit mocktail', 'كوكتيل فواكه', 'Mocktail buah', 'Fresh fruit, soda, mint.', 'فواكه طازجة مع الصودا والنعناع.', 'Buah segar, soda, pudina.'),
        ],
    },
}

CAFE_LOCAL = {
    'text': {
        'kicker': {'en': 'Coffee &amp; bakes · Bangsar, KL', 'ar': 'قهوة ومخبوزات · بنغسار، كوالالمبور', 'ms': 'Kopi &amp; pastri · Bangsar, KL'},
        'h1': {'en': 'Good coffee, <em>made slow.</em>', 'ar': 'قهوة طيبة، <em>تُحضَّر على مهل.</em>', 'ms': 'Kopi sedap, <em>dibancuh perlahan.</em>'},
        'lead': {'en': 'Espresso, local kopi and pastries baked every morning. Order ahead on WhatsApp and skip the queue.',
                 'ar': 'إسبريسو وقهوة محلية ومعجنات تُخبز كل صباح. اطلب مسبقًا عبر واتساب ولا تنتظر في الطابور.',
                 'ms': 'Espresso, kopi tempatan dan pastri yang dibakar setiap pagi. Pesan awal melalui WhatsApp, tak perlu beratur.'},
        'rev1': {'en': '“Best flat white nearby, and they remember my order.”', 'ar': '«أفضل فلات وايت في المنطقة، ويتذكرون طلبي.»', 'ms': '“Flat white terbaik di sini, dan mereka ingat pesanan saya.”'},
    },
    # replaces the Arabic coffee pot item
    'swap_item': item('kopisusu', 'hot', 6, 'Kopi susu', 'قهوة بالحليب', 'Kopi susu', 'Local roast with condensed milk, hot or iced.', 'قهوة محلية بالحليب المكثّف، ساخنة أو مثلّجة.', 'Kopi tempatan dengan susu pekat, panas atau ais.', ['sig']),
}


def restaurant_profile(kind):
    k = kind.lower()
    if any(w in k for w in ('arab', 'syrian', 'egyptian', 'iranian', 'turkish', 'lebanese', 'yemeni')):
        return None  # template as is
    if 'chinese' in k:
        return 'chinese'
    if 'thai' in k:
        return 'thai'
    if 'malay' in k:
        return 'malay'
    return 'western'


def thai_or_malay_by_name(name, kind):
    """Some listings only say "Restaurant": use the name for a better guess."""
    n = name.lower()
    if any(w in n for w in ('thai', 'mookata', 'tom yam', 'tomyam')):
        return 'thai'
    if any(w in n for w in ('nasi', 'warung', 'kandar', 'lemak', 'kukus', 'roti john', 'patin')):
        return 'malay'
    if any(w in n for w in ('noodle', 'hokkien', 'mee', 'kopitiam', 'chicken rice')):
        return 'chinese'
    return restaurant_profile(kind)


# Colours per cuisine: replaces the night-blue and Arabic star pattern of the Arab demo.
PALETTE = {
    'malay':   {'night': '#0f3d2e', 'night-2': '#145039', 'brass': '#e9b44c', 'pom': '#c8402b', 'accent-ink': '#ffffff'},
    'chinese': {'night': '#4a1010', 'night-2': '#5c1616', 'brass': '#f0b429', 'pom': '#b3261e', 'accent-ink': '#ffffff'},
    'thai':    {'night': '#123524', 'night-2': '#17432d', 'brass': '#f2a541', 'pom': '#d4561f', 'accent-ink': '#ffffff'},
    'western': {'night': '#1d1e24', 'night-2': '#28292f', 'brass': '#f0b35a', 'pom': '#c9443a', 'accent-ink': '#ffffff'},
}


def palette_css(prof):
    c = PALETTE[prof]
    return ('<style>/* cuisine palette */:root{--night:%s;--night-2:%s;--brass:%s;--pom:%s;--accent:%s;--accent-ink:%s;--lattice:none}'
            '.hero::after{background:radial-gradient(ellipse at center,%s55,transparent 65%%)}header.top{background:var(--night)}</style>\n</head>') % (
        c['night'], c['night-2'], c['brass'], c['pom'], c['pom'], c['accent-ink'], c['pom'])


# Hadrami / Yemeni restaurants keep the Arab design but get their own dishes.
RESTAURANT['hadrami'] = {
    'text': {
        'eyebrow': {'en': 'Hadrami &amp; Yemeni kitchen · Jalan Ampang', 'ar': 'مطبخ حضرمي ويمني · جالان أمبانغ', 'ms': 'Masakan Hadhrami &amp; Yaman · Jalan Ampang'},
        'h1': {'en': 'Mandi and haneeth, the Hadrami way.', 'ar': 'مندي وحنيذ على الأصول الحضرمية.', 'ms': 'Mandi dan haneeth, cara Hadhrami.'},
        'lead': {'en': 'Lamb and chicken slow-cooked in the taboon, fahsa bubbling in stone pots, and Adeni tea to finish. Made for sharing with family and friends.',
                 'ar': 'لحم ودجاج مطهو على مهل في التنور، وفحسة تغلي في الحجر، وشاي عدني في الختام. لنتشاركها مع الأهل والأصدقاء.',
                 'ms': 'Kambing dan ayam dimasak perlahan dalam tanur, fahsa dalam periuk batu, dan teh Adeni sebagai penutup. Untuk dikongsi bersama keluarga dan rakan.'},
    },
    'courses': courses({'en': 'Mandi & madhbi', 'ar': 'مندي ومظبي', 'ms': 'Mandi & madhbi'}, {'en': 'Yemeni dishes', 'ar': 'أطباق يمنية', 'ms': 'Hidangan Yaman'},
                       {'en': 'Sides & bread', 'ar': 'مقبلات وخبز', 'ms': 'Sampingan & roti'}, {'en': 'Sweets & tea', 'ar': 'حلويات وشاي', 'ms': 'Manisan & teh'}),
    'menu': [
        item('mandil', 'grill', 55, 'Lamb mandi', 'مندي لحم', 'Mandi kambing', 'Lamb slow-cooked in the taboon over smoked rice.', 'لحم مطهو على مهل في التنور على أرز مدخّن.', 'Kambing dimasak perlahan dalam tanur atas nasi salai.', ['sig']),
        item('mandic', 'grill', 30, 'Chicken mandi', 'مندي دجاج', 'Mandi ayam', 'Half chicken, mandi rice, tomato sauce.', 'نصف دجاجة مع أرز المندي والدقّوس.', 'Separuh ayam, nasi mandi, sos tomato.'),
        item('madhbi', 'grill', 58, 'Lamb madhbi', 'مظبي لحم', 'Madhbi kambing', 'Lamb grilled on hot stones.', 'لحم مشوي على الحجر الساخن.', 'Kambing dibakar atas batu panas.', ['sig']),
        item('haneeth', 'main', 60, 'Haneeth', 'حنيذ', 'Haneeth', 'Slow-roasted lamb, tender to the bone.', 'لحم مشوي ببطء حتى يذوب من العظم.', 'Kambing dipanggang perlahan, lembut hingga ke tulang.'),
        item('fahsa', 'main', 28, 'Fahsa', 'فحسة', 'Fahsa', 'Shredded lamb stew served bubbling in a stone pot.', 'مرق لحم مقطّع يُقدَّم يغلي في المقلى الحجري.', 'Gulai kambing dihidang mendidih dalam periuk batu.', ['hot']),
        item('saltah', 'main', 22, 'Saltah', 'سلتة', 'Saltah', 'Yemeni stew topped with fenugreek froth.', 'مرق يمني بالحلبة المخفوقة.', 'Gulai Yaman dengan buih halba.'),
        item('bread', 'mezze', 4, 'Tannour bread', 'خبز تنور', 'Roti tanur', 'Baked to order.', 'يُخبز عند الطلب.', 'Dibakar mengikut pesanan.', ['veg']),
        item('sahawiq', 'mezze', 5, 'Sahawiq', 'سحاوق', 'Sahawiq', 'Fresh Yemeni chilli and tomato dip.', 'سحاوق طازج بالطماطم والفلفل.', 'Sambal Yaman segar dengan tomato dan cili.', ['hot', 'veg']),
        item('masoub', 'sweet', 15, 'Masoub', 'معصوب', 'Masoub', 'Banana, bread, honey, cream and dates.', 'موز وخبز وعسل وقشطة وتمر.', 'Pisang, roti, madu, krim dan kurma.', ['veg']),
        item('adeni', 'sweet', 4, 'Adeni tea', 'شاي عدني', 'Teh Adeni', 'Spiced milk tea.', 'شاي بالحليب والبهارات.', 'Teh susu berempah.'),
    ],
}
_old_rp = restaurant_profile


def restaurant_profile(kind):  # noqa: F811
    return _old_rp(kind)


def thai_or_malay_by_name(name, kind):  # noqa: F811
    n = name.lower()
    if any(w in n for w in ('hadram', 'hadhram', 'socotra', 'tareem', 'mukalla', 'bab al-mandab')) or re.search(r"\b(saba|sana'?a)\b", n):
        return 'hadrami'
    if any(w in n for w in ('thai', 'mookata', 'tom yam', 'tomyam')):
        return 'thai'
    if any(w in n for w in ('nasi', 'warung', 'kandar', 'lemak', 'kukus', 'roti john', 'patin')) and 'arab' not in n:
        return 'malay'
    if any(w in n for w in ('noodle', 'hokkien', 'mee', 'kopitiam', 'chicken rice')):
        return 'chinese'
    return restaurant_profile(kind)


# ---------- Dental clinics: the clinic demo is a GP, so dentists get their own services, staff and wording ----------
_tooth = '<path d="M7 3c-2.5 0-4 2-4 4.5 0 2 .8 3.5 1.5 5.5.6 1.8.8 4 1.5 6.5.4 1.5 2 1.6 2.4 0l1-4c.3-1 1.9-1 2.2 0l1 4c.4 1.6 2 1.5 2.4 0 .7-2.5.9-4.7 1.5-6.5.7-2 1.5-3.5 1.5-5.5C21 5 19.5 3 17 3c-2 0-3 1-5 1S9 3 7 3z"/>'
DENTAL = {
    'services': [
        {'id': 'check', 'fee': 50, 'icon': _tooth,
         'name': {'en': 'Check-up & scaling', 'ar': 'فحص وتنظيف جير', 'ms': 'Pemeriksaan & skaling'},
         'desc': {'en': 'Full check-up, scaling and polishing, with advice for healthy gums.', 'ar': 'فحص كامل وإزالة الجير والتلميع، مع نصائح لصحة اللثة.', 'ms': 'Pemeriksaan penuh, skaling dan penggilapan, dengan nasihat untuk gusi sihat.'}},
        {'id': 'filling', 'fee': 80, 'icon': '<circle cx="12" cy="12" r="9"/><path d="M8 12h8M12 8v8"/>',
         'name': {'en': 'Fillings', 'ar': 'حشوات الأسنان', 'ms': 'Tampalan gigi'},
         'desc': {'en': 'Tooth-coloured fillings for cavities and chipped teeth.', 'ar': 'حشوات بلون السن للتسوس والكسور الصغيرة.', 'ms': 'Tampalan sewarna gigi untuk gigi berlubang dan sumbing.'}},
        {'id': 'extract', 'fee': 100, 'icon': '<path d="M12 3v12M7 10l5 5 5-5"/><path d="M5 21h14"/>',
         'name': {'en': 'Extractions & wisdom teeth', 'ar': 'خلع الأسنان وأضراس العقل', 'ms': 'Cabutan & gigi bongsu'},
         'desc': {'en': 'Simple extractions and wisdom tooth assessment, with X-ray if needed.', 'ar': 'خلع بسيط وتقييم أضراس العقل، مع أشعة عند الحاجة.', 'ms': 'Cabutan biasa dan penilaian gigi bongsu, dengan X-ray jika perlu.'}},
        {'id': 'braces', 'fee': 0, 'icon': '<rect x="3" y="8" width="18" height="8" rx="3"/><path d="M8 8v8M12 8v8M16 8v8"/>',
         'name': {'en': 'Braces & clear aligners', 'ar': 'تقويم الأسنان والتقويم الشفاف', 'ms': 'Pendakap & aligner jernih'},
         'desc': {'en': 'Consultation for metal, ceramic or clear aligners. Instalment plans available.', 'ar': 'استشارة للتقويم المعدني أو الخزفي أو الشفاف، مع إمكانية التقسيط.', 'ms': 'Konsultasi pendakap besi, seramik atau aligner jernih. Pelan ansuran disediakan.'}},
        {'id': 'whiten', 'fee': 600, 'icon': '<path d="M12 2v4M12 18v4M4.9 4.9l2.8 2.8M16.3 16.3l2.8 2.8M2 12h4M18 12h4"/><circle cx="12" cy="12" r="4"/>',
         'name': {'en': 'Teeth whitening', 'ar': 'تبييض الأسنان', 'ms': 'Pemutihan gigi'},
         'desc': {'en': 'In-clinic whitening after a check-up, so it is safe for your teeth.', 'ar': 'تبييض في العيادة بعد الفحص، حتى يكون آمنًا لأسنانك.', 'ms': 'Pemutihan di klinik selepas pemeriksaan, supaya selamat untuk gigi anda.'}},
        {'id': 'kids', 'fee': 40, 'icon': '<circle cx="12" cy="7" r="4"/><path d="M5.5 21a6.5 6.5 0 0 1 13 0"/>',
         'name': {'en': "Children's dentistry", 'ar': 'أسنان الأطفال', 'ms': 'Pergigian kanak-kanak'},
         'desc': {'en': 'Gentle first visits, fluoride and fissure sealants.', 'ar': 'زيارات أولى لطيفة، فلورايد وسدّ الشقوق.', 'ms': 'Lawatan pertama yang lembut, fluorida dan pengedap fisur.'}},
    ],
    # (old, new) replacements in the doctors list and visible text
    'swaps': [
        ('Medical officer · clinic lead', 'Dental surgeon · clinic lead'), ('Medical officer · women & children', "Dental surgeon · children's dentistry"),
        ('Medical officer · screening & medicals', 'Dental surgeon · braces & aligners'), ('"Medical officer"', '"Dental surgeon"'),
        ('طبيب عام · مدير العيادة', 'طبيب أسنان · مدير العيادة'), ('طبيبة عامة · النساء والأطفال', 'طبيبة أسنان · أسنان الأطفال'),
        ('طبيب عام · الفحوصات الشاملة', 'طبيب أسنان · التقويم'), ('"طبيبة عامة"', '"طبيبة أسنان"'),
        ('Pegawai perubatan · ketua klinik', 'Pakar bedah pergigian · ketua klinik'), ('Pegawai perubatan · wanita & kanak-kanak', 'Pakar bedah pergigian · kanak-kanak'),
        ('Pegawai perubatan · saringan & pemeriksaan', 'Pakar bedah pergigian · pendakap'), ('"Pegawai perubatan"', '"Pakar bedah pergigian"'),
    ],
    'text': {
        'brand_sub': {'en': 'Dental clinic · Cheras, KL', 'ar': 'عيادة أسنان · تشيراس، كوالالمبور', 'ms': 'Klinik pergigian · Cheras, KL'},
        'pill': {'en': 'Appointments preferred · walk-ins welcome', 'ar': 'المواعيد أفضل · ونستقبل بدون موعد', 'ms': 'Temujanji diutamakan · tanpa temujanji dialu-alukan'},
        'h1': {'en': 'A gentle dentist, close to home.', 'ar': 'طبيب أسنان لطيف، قريب منك.', 'ms': 'Doktor gigi yang lembut, dekat dengan rumah.'},
        'lead': {'en': 'Check-ups, scaling, fillings, extractions, braces and whitening. Clear prices before any treatment, and appointments that fit around work and school.',
                 'ar': 'فحص وتنظيف جير وحشوات وخلع وتقويم وتبييض. أسعار واضحة قبل أي علاج، ومواعيد تناسب العمل والمدرسة.',
                 'ms': 'Pemeriksaan, skaling, tampalan, cabutan, pendakap dan pemutihan. Harga jelas sebelum rawatan, dan temujanji yang sesuai dengan waktu kerja dan sekolah.'},
        'svc_sub': {'en': 'Fees are a guide. The dentist explains the treatment and the cost before starting.', 'ar': 'الأسعار تقريبية. يشرح الطبيب العلاج والتكلفة قبل البدء.', 'ms': 'Harga adalah panduan. Doktor gigi menerangkan rawatan dan kos sebelum bermula.'},
        'doc_title': {'en': 'Our dentists', 'ar': 'أطباء الأسنان', 'ms': 'Doktor gigi kami'},
        'doc_sub': {'en': "Filter by what matters to you. Profiles are placeholders; a real site shows each dentist's name, qualifications and MDC number with their permission.",
                    'ar': 'صفِّ حسب ما يهمك. الملفات نموذجية؛ الموقع الحقيقي يعرض اسم كل طبيب ومؤهلاته ورقم تسجيله بموافقته.',
                    'ms': 'Tapis ikut keutamaan anda. Profil adalah contoh; laman sebenar memaparkan nama, kelayakan dan nombor MDC setiap doktor gigi dengan izin mereka.'},
        'f_female': {'en': 'Female dentist', 'ar': 'طبيبة أسنان', 'ms': 'Doktor gigi wanita'},
        'any_doctor': {'en': 'Any available dentist', 'ar': 'أي طبيب أسنان متاح', 'ms': 'Mana-mana doktor gigi'},
        'bring3': {'en': 'Recent dental X-rays, if you have them', 'ar': 'صور الأشعة السابقة للأسنان إن وُجدت', 'ms': 'X-ray gigi terdahulu, jika ada'},
        'q2': {'en': 'Does it hurt?', 'ar': 'هل العلاج مؤلم؟', 'ms': 'Adakah ia sakit?'},
        'a2': {'en': 'We use local anaesthetic where needed and explain each step first. Tell the dentist if you feel nervous.', 'ar': 'نستخدم التخدير الموضعي عند الحاجة ونشرح كل خطوة قبلها. أخبر الطبيب إذا كنت متوترًا.', 'ms': 'Kami guna bius setempat jika perlu dan terangkan setiap langkah dahulu. Beritahu doktor jika anda gementar.'},
        'q3': {'en': 'Can I see a female dentist?', 'ar': 'هل يمكنني مراجعة طبيبة أسنان؟', 'ms': 'Boleh saya jumpa doktor gigi wanita?'},
        'a3': {'en': 'Yes. Choose a female dentist when you book, or ask at the counter.', 'ar': 'نعم. اختاري طبيبة عند الحجز أو اطلبي ذلك عند الاستقبال.', 'ms': 'Boleh. Pilih doktor gigi wanita semasa menempah, atau minta di kaunter.'},
        'q4': {'en': 'Do you offer instalments for braces?', 'ar': 'هل يوجد تقسيط للتقويم؟', 'ms': 'Ada ansuran untuk pendakap?'},
        'a4': {'en': 'Yes. The dentist gives you a full quote at the consultation, and the payment plan is agreed before treatment starts.', 'ar': 'نعم. يعطيك الطبيب عرض سعر كامل في الاستشارة، ويُتفق على خطة الدفع قبل بدء العلاج.', 'ms': 'Ya. Doktor gigi beri sebut harga penuh semasa konsultasi, dan pelan bayaran dipersetujui sebelum rawatan bermula.'},
        'em_body': {'en': 'Severe swelling of the face, a knocked-out tooth or bleeding that will not stop: call us right away, or go to the nearest hospital emergency department after hours.',
                    'ar': 'تورّم شديد في الوجه، أو سقوط سن، أو نزيف لا يتوقف: اتصل بنا فورًا، أو توجّه إلى أقرب قسم طوارئ خارج أوقات العمل.',
                    'ms': 'Bengkak teruk di muka, gigi tercabut atau pendarahan yang tidak berhenti: hubungi kami segera, atau pergi ke jabatan kecemasan hospital terdekat selepas waktu klinik.'},
        'footer_note': {'en': 'demo. General information only; not a substitute for seeing a dentist.', 'ar': 'نموذج. معلومات عامة فقط، ولا تغني عن مراجعة طبيب الأسنان.', 'ms': 'demo. Maklumat am sahaja; bukan pengganti berjumpa doktor gigi.'},
    },
}


# Satay places: lead the menu with satay instead of the generic Malay dishes.
SATAY_ITEMS = [
    {"id": "satetulang", "c": "grill", "price": 15, "name": {"en": "Sate tulang (10 sticks)", "ar": "ساتيه العظم (١٠ أسياخ)", "ms": "Sate tulang (10 cucuk)"},
     "desc": {"en": "Charcoal-grilled beef on the bone, with peanut sauce.", "ar": "لحم بقري على العظم مشوي على الفحم مع صلصة الفول السوداني.", "ms": "Daging bertulang dibakar atas arang, dengan kuah kacang."}, "tags": ["sig"]},
    {"id": "sateayam", "c": "grill", "price": 9, "name": {"en": "Sate ayam (10 sticks)", "ar": "ساتيه الدجاج (١٠ أسياخ)", "ms": "Sate ayam (10 cucuk)"},
     "desc": {"en": "Marinated chicken skewers, grilled over charcoal.", "ar": "أسياخ دجاج متبّلة مشوية على الفحم.", "ms": "Cucuk ayam perap, dibakar atas arang."}, "tags": ["hot"]},
    {"id": "satedaging", "c": "grill", "price": 11, "name": {"en": "Sate daging (10 sticks)", "ar": "ساتيه اللحم (١٠ أسياخ)", "ms": "Sate daging (10 cucuk)"},
     "desc": {"en": "Tender beef skewers with cucumber and onion.", "ar": "أسياخ لحم طرية مع الخيار والبصل.", "ms": "Cucuk daging lembut dengan timun dan bawang."}, "tags": []},
    {"id": "nasiimpit", "c": "main", "price": 3, "name": {"en": "Nasi impit", "ar": "أرز مضغوط (نسي إمبيت)", "ms": "Nasi impit"},
     "desc": {"en": "Pressed rice cubes, perfect with satay and peanut sauce.", "ar": "مكعبات أرز مضغوط، مثالية مع الساتيه والصلصة.", "ms": "Nasi himpit, sesuai dengan sate dan kuah kacang."}, "tags": []},
]
