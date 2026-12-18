"""Uy ta’mirlash ustalari: boshlang‘ich matn, katalog va savol-javoblar.

Admin panelda profil, katalog yoki savollar kiritilsa, saytda o‘shalar ko‘rinadi.
Narxlar namuna sifatida berilgan: ishga tushirishdan oldin haqiqiysiga almashtiring.
"""

# items: (nomi, tavsifi, narxi, bo‘limi, qisqa ma’lumot)   faq: (savol, javob)
SITE = {'slug': 'home-repair',
 'title': 'Uy ta’mirlash ustalari',
 'category': 'Elektr, santexnika va mayda ta’mir',
 'color': '#e85d12',
 'hero': 'Nima buzildi? Uyda ko‘rsating',
 'description': 'Elektrchi, santexnik va mayda ta’mir ustasi bir telefonda. Usta asboblari bilan keladi, narx ishdan oldin aytiladi.',
 'phone': '+998 90 000 00 00',
 'address': 'Toshkent shahri',
 'hours': 'Har kuni, 08:00–22:00',
 'fonts': 'family=Barlow+Semi+Condensed:wght@600;700;800&family=Barlow:wght@400;500;600',
 'payments': True,
 'has_script': False,
 'labels': {'catalog': 'Ishlar va narxlar',
            'cta': 'Usta chaqirish',
            'item': 'Usta chaqirish',
            'contact': 'Usta chaqirish',
            'contact_text': 'Nima buzilganini va manzilni yozing. Usta qo‘ng‘iroq qilib, kelish vaqtini aytadi.',
            'catalog_text': 'Narx ish haqi uchun. Material alohida, xohlasangiz o‘zingiz olasiz yoki usta olib keladi.',
            'details': 'Qanday ish?',
            'submit': 'Ustani chaqirish',
            'faq': 'Ko‘p so‘raladigan savollar',
            'visit': 'Shoshilinch bo‘lsa, qo‘ng‘iroq qiling',
            'visit_text': 'Suv oqayotgan yoki tok urayotgan bo‘lsa, avval kranni yoki avtomatni o‘chiring.',
            'search': 'Rozetka, kran, eshik...',
            'note': ''},
 'items': [('Rozetka yoki kalit o‘rnatish', 'Eskisini almashtirish yoki yangi joyga o‘rnatish.', '60 000 so‘m', 'Elektr', '1 dona'),
           ('Lyustra osish', 'Yig‘ish va ulash bilan.', '120 000 so‘m', 'Elektr', '1 dona'),
           ('Avtomat almashtirish', 'Shchitdagi avtomat yoki UZO.', '100 000 so‘m', 'Elektr', '1 dona'),
           ('Kran almashtirish', 'Oshxona yoki hammom krani.', '90 000 so‘m', 'Santexnika', '1 dona'),
           ('Unitaz o‘rnatish', 'Eskisini olib, yangisini ulash.', '250 000 so‘m', 'Santexnika', '2 soat'),
           ('Quvur oqishini tuzatish', 'Sababini topib, oqishni to‘xtatish.', '150 000 so‘mdan', 'Santexnika', '1 soat'),
           ('Eshik qulfini almashtirish', 'Kirish yoki xona eshigi.', '120 000 so‘m', 'Mayda ta’mir', '1 dona'),
           ('Javon yoki karniz osish', 'Beton yoki g‘isht devorga.', '80 000 so‘m', 'Mayda ta’mir', '1 dona')],
 'faq': [('Usta qancha vaqtda keladi?', 'Shahar ichida odatda 1–3 soat ichida. Kechki va dam olish kunlari ham ishlaymiz.'),
         ('Chaqiruv pullikmi?', 'Ish bajarilsa, chaqiruv bepul. Faqat ko‘rib ketilsa, 50 000 so‘m.'),
         ('Materialni kim oladi?', 'Xohlasangiz o‘zingiz, xohlasangiz usta chek bilan olib keladi.'),
         ('Ishga kafolat bormi?', 'Ha, bajarilgan ishga 6 oy kafolat beramiz.')]}
