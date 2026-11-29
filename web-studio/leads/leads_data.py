"""Prospects found with TomTom Maps search on 29 Nov 2026.

Filtered to independent businesses with a phone number and either no website
listed (presence="none") or only a weak link (presence="weak": a dead Google
business.site page, Linktree, an ordering-app page or a directory listing).
Chains, hotel outlets, vets, labs and businesses with their own website were left out.
Listing data can be out of date: check each one on Google Maps before contacting.
"""

# (name, type, area, address, phone, presence, current_link, arabic_name)
LEADS = [
    # --- Arab, Middle Eastern & Turkish restaurants: Bukit Bintang / city centre ---
    ("Hadramot Village", "Arab restaurant", "Bukit Bintang", "Jalan Sultan Ismail, Bukit Bintang, 55100 KL", "+60 17-279 7269", "none", "", "قرية حضرموت"),
    ("Hadramot Village MyTown", "Arab restaurant", "Taman Maluri", "Taman Maluri (MyTown), 55100 KL", "+60 11-2807 2669", "none", "", "قرية حضرموت"),
    ("Sumer Restaurant", "Arab restaurant", "Bukit Bintang", "45 Jalan Sultan Ismail, Bukit Bintang, 50200 KL", "+60 12-657 8614", "none", "", "مطعم سومر"),
    ("Akalat Bghdad Restaurant", "Arab restaurant", "Pudu", "127 Jalan Imbi, Pudu, 50200 KL", "+60 14-640 2484", "none", "", "مطعم اكلات بغداد"),
    ("Ziyafat Restaurant", "Arab restaurant", "Bukit Bintang", "22 Jalan Bukit Bintang, 50200 KL", "+60 3-2141 2827", "none", "", "مطعم ضيافات"),
    ("Paradise Reyan Restaurant", "Arab restaurant", "Pudu", "Berjaya Times Square, 55100 KL", "+60 17-494 6034", "none", "", "مطعم جنة الريان"),
    ("Big Pan", "Arab restaurant", "KL City", "50300 Kuala Lumpur", "+60 12-698 7315", "none", "", ""),
    ("Shawrmat", "Arab restaurant", "Pudu", "410 Jalan Pudu, 55200 KL", "+60 11-1123 7600", "none", "", "شاورمات"),
    ("Grand Hisar Turkish Restaurant", "Turkish restaurant", "KLCC", "Persiaran Stonor, 50450 KL", "+60 17-388 3860", "none", "", ""),
    ("Arabesque", "Arab restaurant", "Chinatown", "89 Jalan Petaling, 50000 KL", "+60 3-2022 1795", "none", "", ""),
    ("Turkish Kebab House", "Turkish restaurant", "KL City", "Jalan Melaka, 50100 KL", "+60 17-614 0891", "none", "", ""),
    ("Wrapn'Go", "Egyptian restaurant", "KL City", "50 Jalan Hang Kasturi, 50000 KL", "+60 12-334 2018", "none", "", ""),
    ("Papa Kanafa", "Arab sweets & café", "Kampung Baru", "18 Jalan Raja Muda Musa, Kampung Baru, 50300 KL", "+60 18-974 9688", "none", "", "بابا كنافة"),
    ("Arababa", "Arab restaurant", "Jalan Ampang", "Jalan Ampang, 50400 KL", "+60 17-688 2459", "none", "", ""),
    ("Damascus Original", "Syrian restaurant", "KL City", "11 Menara Aras Raya, 50100 KL", "+60 11-6935 2119", "weak", "alfan.link (link page)", "دمشق الأصلي"),
    # --- Ampang / Jelatek / Desa Pandan ---
    ("Naeb Fine Iranian Cuisine", "Iranian restaurant", "Ampang Point", "30 Jalan Mamanda 7, Ampang Point, 68000", "+60 3-4257 3615", "none", "", ""),
    ("Restoran Jannat Saba", "Arab restaurant", "Ampang", "9 Jalan Excella 1, Taman Putra Sulaiman, 68000", "+60 12-322 6244", "none", "", "مطعم جنة سبأ"),
    ("Al-Andalus Ampang Restaurant", "Arab restaurant", "Ampang", "Jalan Ampang Putra, Taman Putra Sulaiman, 68000", "+60 13-310 2502", "none", "", "مطعم الأندلس"),
    ("Yasmeen Arabic Cafe", "Arab café", "Ampang", "Jalan Kolam Air Lama 1, Taman Dato Ahmad Razali, 68000", "+60 19-398 3475", "none", "", "مقهى ياسمين"),
    ("Hadramawt Kingdom Restaurant", "Arab restaurant", "Wangsa Maju", "Jalan Hilir 7, Taman Angsana Hilir, 53300", "+60 11-1100 0046", "none", "", "مطعم مملكة حضرموت"),
    ("Restaurant Hadramawt Chef", "Arab restaurant", "Jelatek", "Jalan Jelatek, 55000 Ampang", "+60 3-4266 3691", "none", "", "مطعم شيف حضرموت"),
    ("Al-Umdah Restaurant", "Arab restaurant", "Jelatek", "Jalan Jelatek, 54100 KL", "+60 3-4265 3198", "none", "", "مطعم العمده"),
    ("Shawarma Mood", "Arab restaurant", "Desa Pandan", "Jalan 3/76D, Desa Pandan, 55000", "+60 19-715 2006", "none", "", ""),
    ("Turkish Kebab Doner", "Turkish restaurant", "Desa Pandan", "2 Jalan Kijing, Desa Pandan, 55000", "+60 11-3709 8037", "none", "", ""),
    ("Maryam Restaurant", "Arab restaurant", "Ampang", "Jalan Ampang, Kampung Melayu Ampang, 68000", "+60 14-601 2926", "none", "", "مطعم مريم"),
    ("Gerai Nasi Arab Palestine", "Arab food stall", "Ampang AU3", "41 Jalan AU 3/1, Taman Sepakat, 54200", "+60 19-462 2024", "none", "", "نسي عربي فلسطين"),
    ("The Hut Restaurant", "Arab restaurant", "Ampang", "283 Jalan Ampang, 50480", "+60 11-6438 3821", "weak", "business.site (Google shut these down in 2024)", ""),
    ("Madinah Restaurant & Café", "Arab restaurant", "Ampang", "6-L1 Jalan Ampang Putra, 68000", "+60 11-1111 3772", "weak", "business.site (Google shut these down in 2024)", "مطعم المدينة"),
    ("Saray Aljasmine Restaurant", "Arab restaurant", "Ampang", "6 Jalan Dagang B/1, Taman Dagang, 68000", "+60 18-292 3063", "weak", "business.site (Google shut these down in 2024)", "مطعم سراي الياسمين"),
    ("AYAT Restaurant", "Arab restaurant", "Ampang", "3-1 Jalan Excella 1, Taman Putra Sulaiman, 68000", "+60 17-221 1979", "weak", "Linktree", ""),
    ("Joe Kabab Parsi", "Iranian restaurant", "Ampang", "Taman Dato Ahmad Razali, 68000", "+60 19-326 6896", "weak", "WhatsApp link only", ""),
    ("Tehran Restaurant", "Iranian restaurant", "Ampang", "1 Jalan, Taman Ampang Utama, 68000", "+60 11-6930 3321", "weak", "EasyEat ordering page", ""),
    # --- Cafés: Bangsar ---
    ("Chawan at Bangsar", "Café", "Bangsar", "69 Jalan Telawi 3, Bangsar, 59000", "+60 3-2287 5507", "none", "", ""),
    ("The Duck Cafe", "Café", "Bangsar", "Bangsar Village, 59100", "+60 3-2201 6639", "none", "", ""),
    ("Coffee Stain, Bangsar", "Café", "Bangsar", "51G, Bangsar, 59100", "+60 3-3102 3990", "none", "", ""),
    ("Little Bangsar", "Café", "Bangsar", "4 Jalan Telawi 8, Bangsar, 59000", "+60 3-2284 6233", "none", "", ""),
    ("Jinny's Cafe", "Café", "Lucky Garden", "5 Lorong Ara Kiri 1, Lucky Garden, 59000", "+60 12-205 6762", "none", "", ""),
    ("Drip Drip Cafe", "Café", "Bangsar", "2 Jalan Telawi 3, Bangsar, 59000", "+60 12-506 0878", "none", "", ""),
    ("Peep Coffee", "Café", "Bangsar", "33 Jalan Telawi 3, Bangsar, 59000", "+60 18-465 0733", "none", "", ""),
    ("Fiction Food", "Café", "Bangsar", "17 Jalan Telawi 2, Bangsar, 59000", "+60 3-2201 6707", "none", "", ""),
    ("The Perch Coffee", "Café", "Lucky Garden", "Persiaran Ara Kiri, Lucky Garden, 59000", "+60 10-365 1486", "none", "", ""),
    ("Proper", "Café", "Lucky Garden", "Persiaran Ara Kiri, Lucky Garden, 59100", "+60 16-200 2714", "none", "", ""),
    ("Betterdays Slow Coffee Bar", "Café", "Bangsar", "58 Lorong Maarof, Bangsar, 59000", "+60 13-301 5010", "none", "", ""),
    ("Urban Daybreak Cafe", "Café", "Bangsar", "Jalan Telawi 5, Bangsar, 59000", "+60 3-2303 0172", "none", "", ""),
    ("Smirk Cafe", "Café", "Bangsar", "28 Jalan Telawi, Bangsar, 59000", "+60 3-2202 2774", "none", "", ""),
    ("Hani Coffee and Roastery", "Café", "Lucky Garden", "20 Lorong Ara Kiri 2, Lucky Garden, 59000", "+60 11-3302 4233", "weak", "Linktree", ""),
    ("Lucky Toast Bangsar", "Café", "Bangsar", "17 Jalan Telawi 3, Bangsar, 59000", "+60 11-5990 3129", "weak", "Beep ordering page", ""),
    ("Fittie Sense", "Café", "Bangsar", "3 Jalan Telawi 2, Bangsar, 59000", "+60 3-2858 4023", "weak", "Beep ordering page", ""),
    # --- Cafés: Mont Kiara / Sri Hartamas ---
    ("Micasa Cafe", "Café", "Mont Kiara", "Jalan Kiara 3, Mont Kiara, 50480", "+60 19-341 8893", "none", "", ""),
    ("Soffle", "Café", "Mont Kiara", "Jalan Kiara, Mont Kiara, 50480", "+60 12-382 3264", "none", "", ""),
    ("See Cafe", "Café", "Mont Kiara", "10 Jalan Kiara, Mont Kiara, 50480", "+60 17-348 3288", "none", "", ""),
    ("Provisions", "Café", "Mont Kiara", "LG3-01, Mont Kiara, 50480", "+60 18-207 9610", "none", "", ""),
    ("Noriter Cafe", "Café", "Mont Kiara", "Mont Kiara, 50480", "+60 10-295 3099", "none", "", ""),
    ("Nonna@pmk", "Café", "Mont Kiara", "Jalan Kiara 1, Mont Kiara, 50480", "+60 13-683 8835", "none", "", ""),
    ("Mrs Lovett's Pies Tarts Soups", "Café", "Mont Kiara", "Mont Kiara, 50480", "+60 14-229 8498", "none", "", ""),
    ("Warmloaf", "Bakery café", "Mont Kiara", "1 Jalan Kiara 5, Mont Kiara, 50480", "+60 3-2739 3540", "none", "", ""),
    ("23.5 Coffee Roastery", "Café", "Mont Kiara", "Jalan Kiara 5, Mont Kiara, 50480", "+60 3-6413 5935", "none", "", ""),
    ("Slow Wood Coffee", "Café", "Mont Kiara", "4 Jalan Kiara 1, Mont Kiara, 50480", "+60 10-231 2036", "none", "", ""),
    ("Patisserie Rui", "Patisserie", "Mont Kiara", "Jalan Duta Kiara, Mont Kiara, 50480", "+60 12-317 7290", "none", "", ""),
    ("Arete Kafe", "Café", "Mont Kiara", "Mont Kiara, 50480", "+60 3-6411 8337", "none", "", ""),
    ("Cubica Coffee", "Café", "Sri Hartamas", "14 Jalan Sri Hartamas 18, 50480", "+60 17-611 2636", "none", "", ""),
    ("Lockdown Cafe", "Café", "Sri Hartamas", "22 Jalan 24/70A, Desa Sri Hartamas, 50480", "+60 14-669 6396", "none", "", ""),
    ("Belakang Bus Cafe x Pitboybbq", "Café", "Mont Kiara", "4 Jalan Kiara, Arcoris, 50480", "+60 12-600 8589", "weak", "GrabFood page only", ""),
    ("So Moreish Cafe", "Café", "Mont Kiara", "Jalan Kiara 2, Mont Kiara, 50480", "+60 18-969 6261", "weak", "Beep ordering page", ""),
    ("Kopi Express Mont Kiara", "Café", "Mont Kiara", "Jalan 1/70C, Mont Kiara, 50480", "+60 12-383 6761", "weak", "Old Blogspot page", ""),
    # --- Clinics & dentists: Cheras ---
    ("Koo Dental Clinic", "Dentist", "Taman Connaught", "177 Jalan Sarjana, Taman Connaught, 56000", "+60 17-680 0961", "none", "", ""),
    ("Dr. Alvin Baby and Child Specialist Clinic", "Child specialist", "Taman Connaught", "187 Jalan Sarjana, Taman Connaught, 56000", "+60 3-9133 8880", "none", "", ""),
    ("Klinik Pergigian Chong & Rakan", "Dentist", "Taman Segar", "27 Jalan Manis 6, Taman Segar, 56000", "+60 3-9132 6395", "none", "", ""),
    ("Klinik Gigi Yungh", "Dentist", "Taman Segar", "31 Jalan Manis 6, Taman Segar, 56000", "+60 3-9131 9128", "none", "", ""),
    ("Klinik Pergigian Tham", "Dentist", "Taman Segar", "8 Jalan Manis 2, Taman Segar, 56100", "+60 17-381 7138", "none", "", ""),
    ("Lumiere Dental Clinic Cheras", "Dentist", "Taman Midah", "2 Jalan Midah Tengah 1, Taman Midah, 56000", "+60 16-215 3188", "none", "", ""),
    ("Klinik Naurah", "GP clinic", "Bandar Tun Razak", "Jalan Jujur, Bandar Tun Razak, 56000", "+60 11-2338 4388", "none", "", ""),
    ("Klinik Care", "GP clinic", "Desa Tun Razak", "34 Jalan 10/118B, Desa Tun Razak, 56000", "+60 3-9171 5580", "none", "", ""),
    ("Klinik Dr. Hawa", "GP clinic", "Alam Damai", "20 Jalan Damai Raya 2, Alam Damai, 56000", "+60 3-9105 7024", "none", "", ""),
    ("My Babysteps Child Specialist Clinic", "Child specialist", "Taman Bukit Mewah", "161 Jalan Lancang, 56100", "+60 3-9134 2247", "none", "", ""),
    ("Klinik Pakar Kanak-Kanak Dr. Lai", "Child specialist", "Taman Cuepacs", "7 Jalan Perniagaan Masria 1, 43200 Cheras", "+60 11-1638 1962", "none", "", ""),
    ("Charles' Dental Journey", "Dentist", "Taman Midah", "Jalan Midah 1, Taman Midah, 56000", "+60 3-9130 8151", "none", "", ""),
    ("Klinik Medipulse", "GP clinic", "Cheras Makmur", "Jalan 5/101C, Taman Cheras Makmur, 56100", "+60 3-9133 6131", "none", "", ""),
    ("Mydental", "Dentist", "Taman Segar", "1-M Jalan Manis 4, Taman Segar, 56000", "+60 3-9134 5100", "weak", "Linktree", ""),
    ("Ideal Dental Clinic (Alam Damai)", "Dentist", "Alam Damai", "36 Jalan Alam Damai 1, 43200", "+60 11-3606 2525", "weak", "WhatsApp link only", ""),
    ("Bespoke Clinic", "GP clinic", "Taman Segar", "7 Jalan Manis 3, Taman Segar, 43200", "+60 10-283 0990", "weak", "Old WordPress blog", ""),
    # --- Clinics & dentists: Petaling Jaya SS2 / SS22 / SS23 ---
    ("Klinik Pergigian MH Ding", "Dentist", "SS2 PJ", "Jalan SS2/64, SS2, 47300 PJ", "+60 3-7865 2763", "none", "", ""),
    ("Yap Dental Surgery", "Dentist", "SS2 PJ", "Jalan SS2/61, SS2, 47300 PJ", "+60 3-7865 7015", "none", "", ""),
    ("Mak Dental Surgery", "Dentist", "SS2 PJ", "Jalan SS2/55, SS2, 47300 PJ", "+60 3-7876 5527", "none", "", ""),
    ("Klinik Pergigian Lim", "Dentist", "SS2 PJ", "82 Jalan SS2/61, SS2, 47300 PJ", "+60 3-7874 0525", "none", "", ""),
    ("Goh and Kee Dental Clinic", "Dentist", "SS2 PJ", "Jalan SS2/67, SS2, 47300 PJ", "+60 11-1234 5289", "none", "", ""),
    ("Tan Dental Clinic", "Dentist", "SS2 PJ", "Jalan SS2/67, SS2, 47300 PJ", "+60 3-7876 6812", "none", "", ""),
    ("Dr Melissa Lee Rong", "Dentist", "Damansara Jaya", "14 Jalan SS22/44, 47400 PJ", "+60 16-321 2833", "none", "", ""),
    ("The Urban Clinic", "GP clinic", "SS23 PJ", "Jalan SS23/15, Taman Sea, 47400 PJ", "+60 3-7886 5688", "none", "", ""),
    ("Oralis Dental Clinic", "Dentist", "SS23 PJ", "44 Jalan SS23/1, Taman Sea, 47400 PJ", "+60 17-600 8857", "none", "", ""),
    ("Hauz of Smile Dental Care", "Dentist", "SS23 PJ", "11 Jalan SS23/11, Taman Sea, 47400 PJ", "+60 3-7887 2900", "none", "", ""),
    ("Klinik Ling", "GP clinic", "SS24 PJ", "21 Jalan SS24/11, Taman Megah, 47301 PJ", "+60 3-7805 3706", "none", "", ""),
    ("Ophir Eye Centre", "Eye clinic", "Taman Paramount", "Jalan 21/12, Taman Paramount, 46300 PJ", "+60 12-398 2470", "none", "", ""),
    ("Lai Dental Clinic", "Dentist", "Damansara Jaya", "2 Jalan SS22/25, 47400 PJ", "+60 3-7497 8883", "none", "", ""),
    ("Dr Koh HY Dentist", "Dentist", "SS2 PJ", "155 Jalan SS2/72, SS2, 46300 PJ", "+60 10-888 2167", "none", "", ""),
    ("Bunny Dental Clinic", "Dentist", "Damansara Jaya", "29 Jalan SS22/19, 47400 PJ", "+60 13-610 0886", "none", "", ""),
    ("JA Dental Surgery", "Dentist", "SS2 PJ", "Jalan SS2/6, SS2, 47300 PJ", "+60 10-286 3168", "weak", "Linktree", ""),
    ("Smile Haven Dental Clinic", "Dentist", "Damansara Jaya", "29 Jalan SS22/11, 47400 PJ", "+60 12-329 8869", "weak", "WhatsApp link only", ""),
]

# The ten to approach first, with a ready-made preview page for each.
TOP10 = [
    "Hadramot Village", "Sumer Restaurant", "Akalat Bghdad Restaurant", "Papa Kanafa",
    "Al-Andalus Ampang Restaurant", "Yasmeen Arabic Cafe", "The Hut Restaurant",
    "Drip Drip Cafe", "Slow Wood Coffee", "Klinik Naurah",
]

# The next ten, added 29 Nov 2026. Hadramot Village MyTown is covered by the Hadramot Village preview.
NEXT10 = [
    "Madinah Restaurant & Café", "Saray Aljasmine Restaurant", "Paradise Reyan Restaurant",
    "Restoran Jannat Saba", "Hadramawt Kingdom Restaurant", "Grand Hisar Turkish Restaurant", "Shawrmat",
    "Peep Coffee", "Soffle", "Koo Dental Clinic",
]
