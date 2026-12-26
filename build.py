#!/usr/bin/env python3
"""
Build script for EKA MAS Home Stay website.

Generates:
  index.html                           (English, default)
  id/index.html                        (Bahasa Indonesia)
  blog/index.html                      (English blog index)
  id/blog/index.html                   (Indonesian blog index)
  blog/dewasite-web-design-bali/       (English article)
  id/blog/dewasite-web-design-bali/    (Indonesian article)
  sitemap.xml
  robots.txt
  CNAME                                (GitHub Pages canonical www domain)
  .htaccess                            (Apache/LiteSpeed 301 non-www & HTTPS -> www)

Run:  python3 build.py
"""
import json
import os
from datetime import date
from urllib.parse import quote

# ---------------------------------------------------------------------------
# Business data (verified from the Google Maps listing & real property photos)
# ---------------------------------------------------------------------------
DOMAIN_APEX = "ekamashomestay.com"
CANONICAL_HOST = f"www.{DOMAIN_APEX}"
SITE = f"https://{CANONICAL_HOST}"
GSC_VERIFICATION = "cNRMe91epMJhxdDNpb2U2Fa0r4EidmjsjhxeXJBa4xg"
NAME = "EKA MAS Home Stay"
PHONE_DISPLAY = "0896-7289-5334"
PHONE_E164 = "+6289672895334"
WA_NUMBER = "6289672895334"
STREET = "Jl. Ambarawati No.1, Banjar Kumbuh"
LOCALITY = "Mas, Ubud"
REGENCY = "Kabupaten Gianyar"
REGION = "Bali"
POSTAL = "80571"
LAT, LNG = -8.5416228, 115.2665452
PLUS_CODE = "F756+J8 Mas"
MAPS_SHORT = "https://maps.app.goo.gl/ufajRXA1WHa2SDmi8"
MAPS_CID = "https://maps.google.com/maps?cid=1947105783890898224"
MAPS_EMBED = "https://www.google.com/maps/embed?origin=mfe&pb=!1m3!3m2!1m1!4s1947105783890898224"
INSTAGRAM_URL = "https://www.instagram.com/ekamas.homestay"
TODAY = date.today().isoformat()

# ---------------------------------------------------------------------------
# Real property photos (all optimized WebP in images/)
# (filename, width, height, object_position, en_caption, id_caption)
# ---------------------------------------------------------------------------
GALLERY = [
    ("hero-terrace.webp", 1280, 854, "center center",
     "Open-air Balinese terrace with teak dining table and stone garden fountain",
     "Teras terbuka khas Bali dengan meja makan jati dan kolam air mancur taman"),
    ("guest-room-bed.webp", 800, 1200, "center 40%",
     "Clean guest room with carved teak bed, white linens and Balinese artwork",
     "Kamar tamu bersih dengan ranjang kayu jati ukir, seprai putih dan lukisan Bali"),
    ("balinese-entrance-gate.webp", 618, 1100, "center 35%",
     "Traditional carved Balinese entrance gate at EKA MAS Home Stay",
     "Pintu gerbang ukir tradisional Bali di EKA MAS Home Stay"),
    ("rice-fields-mas-ubud.webp", 1600, 864, "center center",
     "Green rice fields and palm trees in Mas Village, Ubud",
     "Pemandangan sawah hijau dan pepohonan kelapa di Desa Mas, Ubud"),
    ("room-desk-wardrobe.webp", 800, 1200, "center 40%",
     "Solid teak wardrobe, writing desk, carved mirror and electric kettle",
     "Lemari kayu jati, meja tulis, cermin ukir dan teko listrik di dalam kamar"),
    ("private-bathroom.webp", 734, 1100, "center 55%",
     "Clean private en-suite bathroom with sink, seated toilet and bidet spray",
     "Kamar mandi dalam yang bersih dengan wastafel, kloset duduk dan bidet"),
    ("welcome-towels-frangipani.webp", 800, 1200, "center 55%",
     "Fresh white rolled towels greeted with yellow Balinese frangipani blossoms",
     "Handuk putih bersih dengan hiasan bunga kamboja Bali yang segar"),
    ("woodcarving-bedside-detail.webp", 800, 1200, "center 35%",
     "Hand-carved wooden sculpture and warm bedside lamp in the guest room",
     "Patung ukiran kayu buatan tangan dan lampu tidur hangat di samping ranjang"),
    ("balinese-woodcarver-artisan.webp", 734, 1100, "center 20%",
     "Balinese artisan hand-finishing a traditional woodcarving at our Mas workshop",
     "Pengrajin Bali menghaluskan ukiran kayu tradisional di bengkel seni Desa Mas"),
    ("homestay-workshop-dog.webp", 800, 1200, "center 65%",
     "Our friendly homestay dog resting on the steps of the woodcarving gallery",
     "Anjing ramah penjaga homestay di tangga galeri ukiran kayu keluarga"),
]

# ---------------------------------------------------------------------------
# Copy (EN primary / ID secondary)
# ---------------------------------------------------------------------------
T = {
    "en": {
        "lang": "en",
        "locale": "en_US",
        "title": "EKA MAS Home Stay – Guest House in Mas Village, Ubud, Bali",
        "desc": "Stay quietly at EKA MAS Home Stay, a Balinese family guest house in Mas Village near Ubud. Clean rooms, garden terrace, woodcarving heritage. Book direct on WhatsApp.",
        "keywords": "EKA MAS Home Stay, homestay Mas Ubud, guest house Ubud, Mas village accommodation, Balinese family homestay, homestay Gianyar, quiet stay Ubud Bali",
        "skip": "Skip to content",
        "nav": {"about": "About", "rooms": "Rooms", "why": "Why us", "explore": "Explore",
                "gallery": "Gallery", "ask": "Services", "location": "Location", "faq": "FAQ", "blog": "Blog"},
        "nav_cta": "Book on WhatsApp",
        "hero_eyebrow": "Guest House · Mas Village, Ubud · Bali",
        "hero_h1": "A quiet stay in Mas, Bali's <em>village of woodcarvers</em>",
        "hero_p": "EKA MAS Home Stay is a warm Balinese family guest house in Mas Village, Gianyar—with clean teak-furnished rooms, a peaceful courtyard fountain, and easy access to central Ubud.",
        "hero_alt": "Open-air Balinese courtyard terrace with teak dining table and stone water fountain at EKA MAS Home Stay in Mas, Ubud",
        "hero_cta1": "Book on WhatsApp",
        "hero_cta2": "View location",
        "badge_rating": "5.0 on Google Maps",
        "badge_direct": "Book direct",
        "badge_place": "Mas Village, Gianyar",
        "facts": [
            ("Location", "Mas Village, Ubud"),
            ("Type", "Balinese Guest House"),
            ("Contact", f"WhatsApp {PHONE_DISPLAY}"),
            ("Plus Code", PLUS_CODE),
        ],
        "about_eyebrow": "About us",
        "about_h2": "A calm family home in the heart of Mas Village",
        "about_p": [
            "EKA MAS Home Stay is located at Jl. Ambarawati No.1, Banjar Kumbuh, Mas Village, Ubud District, Gianyar Regency. Step through our carved Balinese gate into a peaceful compound with a garden water fountain and open-air terrace.",
            "Mas is renowned as Bali's historic village of woodcarvers, and our own family workshop sits right here—surrounded by traditional art studios and green rice fields, yet only a short drive from central Ubud.",
            "We take bookings directly via WhatsApp with no middleman, so you can ask about room availability, nightly rates, or local tips before you arrive.",
        ],
        "about_img_alt": "Traditional carved Balinese entrance gate and wooden EKA MAS Home Stay plaque in Mas Village, Ubud",
        "greet_small": "Om Swastiastu",
        "greet_big": "Welcome to your second home in Bali.",
        "rooms_eyebrow": "Rooms & comfort",
        "rooms_h2": "Clean, bright rooms crafted with Balinese warmth",
        "rooms_p": "Unwind in a spotless, sunlit room furnished with solid teak wood, crisp white linens, local artwork, and a private en-suite bathroom.",
        "rooms_cards": [
            ("guest-room-bed.webp", 800, 1200, "center 40%",
             "Comfortable Teak Bedroom",
             "Carved wooden double bed, fresh white sheets, rolled towels with frangipani flowers, and Balinese art.",
             "Clean guest bedroom with carved teak bed and fresh towels at EKA MAS Home Stay"),
            ("room-desk-wardrobe.webp", 800, 1200, "center 40%",
             "Work Desk, Wardrobe & Kettle",
             "Spacious solid teak wardrobe, wooden desk and chair, carved mirror, and an electric kettle for morning tea or coffee.",
             "Teak wardrobe, wooden desk, carved mirror and electric kettle inside guest room"),
            ("private-bathroom.webp", 734, 1100, "center 55%",
             "Private En-Suite Bathroom",
             "Bright tiled bathroom with rain shower, washbasin, carved mirror, seated toilet and bidet spray.",
             "Clean private en-suite bathroom with sink, mirror, toilet and bidet spray"),
        ],
        "why_eyebrow": "Why stay with us",
        "why_h2": "Simple, calm, and close to everything",
        "why": [
            ("leaf", "Balinese village feel", "Wake up to quiet village mornings, courtyard fountains, and nearby green rice paddies instead of main-road traffic."),
            ("pin", "Close to central Ubud", "Around 15–20 minutes by vehicle to Ubud centre, cafés, the art market and Monkey Forest."),
            ("moon", "Spotless & restful", "Clean rooms with solid teak furniture and private bathrooms in a peaceful banjar neighbourhood."),
            ("chat", "Book direct", "No middleman fees. Ask about rooms, rates and availability straight from the host on WhatsApp."),
        ],
        "explore_eyebrow": "Explore nearby",
        "explore_h2": "From Mas, Bali opens in every direction",
        "explore_note": "Approximate travel times by vehicle, subject to traffic.",
        "explore_img_alt": "Lush green rice fields and coconut palms in Mas Village near EKA MAS Home Stay, Ubud, Bali",
        "explore": [
            ("Central Ubud & Art Market", "~15–20 min", "Cafés, restaurants, boutiques and the Ubud Palace."),
            ("Ubud Monkey Forest", "~20 min", "A sacred forest with ancient temples and long-tailed macaques."),
            ("Mas woodcarving galleries", "On-site & nearby", "Watch local artisans continue a woodcarving tradition passed down through generations."),
            ("Goa Gajah (Elephant Cave)", "~20 min", "An 11th-century archaeological site with holy bathing pools."),
            ("Tegallalang Rice Terraces", "~30–40 min", "Iconic terraces for photos and a morning walk."),
            ("Ngurah Rai Airport", "~45–60 min", "Ask about airport transfer options when booking."),
        ],
        "gallery_eyebrow": "Photo gallery",
        "gallery_h2": "Inside EKA MAS Home Stay & Mas Village",
        "gallery_sub": "Tap any photo to view full size.",
        "ask_eyebrow": "Services & booking",
        "ask_h2": "What you can ask us directly",
        "ask_p": "Facilities and services may vary by room type and season. Send a short message on WhatsApp and we will confirm every detail.",
        "ask_items": [
            "Room types & nightly rates",
            "Availability for your dates",
            "Breakfast options",
            "Airport pickup & drop-off",
            "Scooter / car rental",
            "Day tours & local driver",
            "Long-stay weekly/monthly rates",
        ],
        "steps_h": "How to book",
        "steps": [
            ("Send a message", "Tap the WhatsApp button and share your dates and number of guests."),
            ("Get confirmation", "We reply directly with room availability and rates."),
            ("Arrive & relax", "Follow the map to Jl. Ambarawati No.1. We will be expecting you."),
        ],
        "loc_eyebrow": "Location",
        "loc_h2": "Find us in Mas Village",
        "loc_addr_h": "Address",
        "loc_addr": "Jl. Ambarawati No.1, Banjar Kumbuh, Mas, Ubud District, Gianyar Regency, Bali 80571, Indonesia",
        "loc_contact_h": "Contact",
        "loc_btn_map": "Open Directions in Google Maps",
        "loc_btn_wa": "Chat on WhatsApp",
        "map_title": "Location Map of EKA MAS Home Stay in Banjar Kumbuh, Mas, Ubud, Bali",
        "faq_eyebrow": "FAQ",
        "faq_h2": "Frequently asked questions",
        "faq": [
            ("Where is EKA MAS Home Stay located?",
             "We are at Jl. Ambarawati No.1, Banjar Kumbuh, Mas Village, Ubud District, Gianyar Regency, Bali 80571. Plus Code: F756+J8 Mas. Use the Google Maps button on this page for directions."),
            ("How do I book a room?",
             f"Bookings are made directly via WhatsApp at {PHONE_DISPLAY}. Tell us your check-in, check-out and number of guests, and we will confirm availability and rates."),
            ("How far is it from central Ubud?",
             "About 15–20 minutes by vehicle to central Ubud, depending on traffic. Mas Village lies conveniently between Ubud and Denpasar."),
            ("What is inside the guest rooms?",
             "Rooms feature a carved solid teak bed, fresh white linens and towels, a wooden desk and wardrobe, electric kettle, and a clean private en-suite bathroom with shower and bidet. Message us for full room amenities and current rates."),
            ("Is airport transfer available?",
             "Please ask via WhatsApp when booking. The trip from Ngurah Rai Airport takes roughly 45–60 minutes depending on traffic."),
        ],
        "cta_h": "Ready to stay in Mas?",
        "cta_p": "Message us now to check room availability and direct-booking rates.",
        "wa_msg": "Hello EKA MAS Home Stay, I would like to ask about room availability and rates. Check-in: ... Check-out: ... Guests: ...",
        "foot_tag": "A quiet Balinese family guest house in Mas Village, Ubud, Bali.",
        "foot_nav": "Navigation",
        "foot_contact": "Contact",
        "foot_credit": "Mas Village · Ubud · Bali",
        "rights": "All rights reserved.",
        "wa_float": "Chat on WhatsApp",
        "other_lang": "ID",
        "other_lang_label": "Ganti ke Bahasa Indonesia",
        "cur_lang": "EN",
    },
    "id": {
        "lang": "id",
        "locale": "id_ID",
        "title": "EKA MAS Home Stay – Guest House di Desa Mas, Ubud, Bali",
        "desc": "Menginap tenang di EKA MAS Home Stay, guest house keluarga Bali di Desa Mas, Ubud. Kamar bersih berfurnitur jati, teras taman, dekat pusat Ubud. Pesan via WhatsApp.",
        "keywords": "EKA MAS Home Stay, homestay Mas Ubud, guest house Ubud, penginapan Ubud, penginapan Desa Mas, homestay Gianyar, penginapan Bali tenang",
        "skip": "Lewati ke konten",
        "nav": {"about": "Tentang", "rooms": "Kamar", "why": "Keunggulan", "explore": "Sekitar",
                "gallery": "Galeri", "ask": "Layanan", "location": "Lokasi", "faq": "FAQ", "blog": "Blog"},
        "nav_cta": "Pesan via WhatsApp",
        "hero_eyebrow": "Guest House · Desa Mas, Ubud · Bali",
        "hero_h1": "Menginap tenang di <em>desa pengrajin</em> Mas, Ubud",
        "hero_p": "EKA MAS Home Stay adalah guest house keluarga Bali yang hangat di Desa Mas, Gianyar—dengan kamar bersih berfurnitur jati, teras kolam taman yang sejuk, dan akses mudah ke pusat Ubud.",
        "hero_alt": "Teras terbuka khas Bali dengan meja makan jati dan kolam air mancur taman di EKA MAS Home Stay, Mas, Ubud",
        "hero_cta1": "Pesan via WhatsApp",
        "hero_cta2": "Lihat lokasi",
        "badge_rating": "5,0 di Google Maps",
        "badge_direct": "Pesan langsung",
        "badge_place": "Desa Mas, Gianyar",
        "facts": [
            ("Lokasi", "Desa Mas, Ubud"),
            ("Tipe", "Guest House Bali"),
            ("Kontak", f"WhatsApp {PHONE_DISPLAY}"),
            ("Plus Code", PLUS_CODE),
        ],
        "about_eyebrow": "Tentang kami",
        "about_h2": "Rumah singgah keluarga yang tenang di Desa Mas",
        "about_p": [
            "EKA MAS Home Stay berada di Jl. Ambarawati No.1, Banjar Kumbuh, Desa Mas, Kecamatan Ubud, Kabupaten Gianyar. Melangkahlah melewati gerbang ukir Bali kami menuju halaman yang asri dengan kolam air mancur dan teras terbuka.",
            "Desa Mas dikenal luas sebagai sentra seni ukir kayu Bali, dan bengkel seni keluarga kami berada tepat di sini—dikelilingi galeri pengrajin dan hamparan sawah hijau, namun tetap dekat dari pusat Ubud.",
            "Kami menerima pemesanan langsung lewat WhatsApp tanpa perantara, sehingga Anda bisa menanyakan ketersediaan kamar, tarif, maupun rekomendasi wisata sebelum datang.",
        ],
        "about_img_alt": "Gerbang ukir tradisional Bali dan papan kayu EKA MAS Home Stay di Desa Mas, Ubud",
        "greet_small": "Om Swastiastu",
        "greet_big": "Selamat datang di rumah kedua Anda di Bali.",
        "rooms_eyebrow": "Kamar & kenyamanan",
        "rooms_h2": "Kamar bersih dan terang bernuansa hangat Bali",
        "rooms_p": "Beristirahatlah di kamar yang rapi dan nyaman dengan furnitur kayu jati solid, seprai putih bersih, sentuhan seni Bali, serta kamar mandi dalam pribadi.",
        "rooms_cards": [
            ("guest-room-bed.webp", 800, 1200, "center 40%",
             "Kamar Tidur Jati yang Nyaman",
             "Ranjang kayu jati ukir, seprai putih bersih, handuk segar dengan bunga kamboja, serta lukisan Bali.",
             "Kamar tidur tamu bersih dengan ranjang kayu jati dan handuk segar di EKA MAS Home Stay"),
            ("room-desk-wardrobe.webp", 800, 1200, "center 40%",
             "Meja Kerja, Lemari & Teko Listrik",
             "Lemari kayu jati yang luas, meja dan kursi kayu, cermin ukir Bali, serta teko listrik untuk teh atau kopi pagi.",
             "Lemari kayu jati, meja tulis, cermin ukir dan teko listrik di dalam kamar tamu"),
            ("private-bathroom.webp", 734, 1100, "center 55%",
             "Kamar Mandi Dalam Pribadi",
             "Kamar mandi bersih dengan rain shower, wastafel, cermin ukir, kloset duduk dan semprotan bidet.",
             "Kamar mandi dalam pribadi yang bersih dengan wastafel, cermin, kloset duduk dan bidet"),
        ],
        "why_eyebrow": "Mengapa menginap di sini",
        "why_h2": "Sederhana, tenang, dan dekat ke semuanya",
        "why": [
            ("leaf", "Suasana desa Bali", "Bangun dengan pagi desa yang sejuk, gemericik kolam taman, dan sawah hijau—jauh dari bising jalan utama."),
            ("pin", "Dekat pusat Ubud", "Sekitar 15–20 menit berkendara ke pusat Ubud, kafe, pasar seni, dan Monkey Forest."),
            ("moon", "Bersih & nyenyak", "Kamar rapi berfurnitur kayu jati dengan kamar mandi dalam di lingkungan banjar yang tenang."),
            ("chat", "Pesan langsung", "Tanpa biaya perantara. Tanyakan kamar, tarif, dan ketersediaan langsung ke pemilik via WhatsApp."),
        ],
        "explore_eyebrow": "Jelajahi sekitar",
        "explore_h2": "Dari Mas, Bali terbuka ke segala arah",
        "explore_note": "Estimasi waktu tempuh dengan kendaraan, dapat berubah sesuai lalu lintas.",
        "explore_img_alt": "Hamparan sawah hijau dan pohon kelapa di Desa Mas dekat EKA MAS Home Stay, Ubud, Bali",
        "explore": [
            ("Pusat Ubud & Pasar Seni", "±15–20 menit", "Kafe, restoran, butik, dan Istana Ubud."),
            ("Ubud Monkey Forest", "±20 menit", "Hutan suci dengan pura kuno dan monyet ekor panjang."),
            ("Galeri ukir kayu Desa Mas", "Di lokasi & sekitar", "Lihat langsung pengrajin yang meneruskan tradisi ukir turun-temurun."),
            ("Goa Gajah", "±20 menit", "Situs purbakala abad ke-11 dengan pemandian suci."),
            ("Sawah Tegallalang", "±30–40 menit", "Teras sawah ikonik untuk foto dan jalan pagi."),
            ("Bandara Ngurah Rai", "±45–60 menit", "Tanyakan opsi antar-jemput saat memesan."),
        ],
        "gallery_eyebrow": "Galeri foto",
        "gallery_h2": "Suasana EKA MAS Home Stay & Desa Mas",
        "gallery_sub": "Klik foto mana saja untuk melihat ukuran penuh.",
        "ask_eyebrow": "Layanan & pemesanan",
        "ask_h2": "Yang bisa Anda tanyakan langsung",
        "ask_p": "Fasilitas dan layanan dapat berbeda tiap tipe kamar dan musim. Kirim pesan singkat lewat WhatsApp dan kami konfirmasi detailnya.",
        "ask_items": [
            "Tipe kamar & tarif per malam",
            "Ketersediaan tanggal menginap",
            "Pilihan sarapan",
            "Antar-jemput bandara",
            "Sewa motor / mobil",
            "Paket tur & driver lokal",
            "Tarif menginap mingguan/bulanan",
        ],
        "steps_h": "Cara memesan",
        "steps": [
            ("Kirim pesan", "Klik tombol WhatsApp dan sebutkan tanggal serta jumlah tamu."),
            ("Konfirmasi", "Kami balas langsung dengan ketersediaan kamar dan tarif."),
            ("Datang & santai", "Ikuti peta ke Jl. Ambarawati No.1, kami tunggu kedatangan Anda."),
        ],
        "loc_eyebrow": "Lokasi",
        "loc_h2": "Temukan kami di Desa Mas",
        "loc_addr_h": "Alamat",
        "loc_addr": "Jl. Ambarawati No.1, Banjar Kumbuh, Mas, Kecamatan Ubud, Kabupaten Gianyar, Bali 80571",
        "loc_contact_h": "Kontak",
        "loc_btn_map": "Buka Rute di Google Maps",
        "loc_btn_wa": "Chat WhatsApp",
        "map_title": "Peta Lokasi EKA MAS Home Stay di Banjar Kumbuh, Mas, Ubud, Bali",
        "faq_eyebrow": "FAQ",
        "faq_h2": "Pertanyaan yang sering diajukan",
        "faq": [
            ("Di mana lokasi EKA MAS Home Stay?",
             "Kami berada di Jl. Ambarawati No.1, Banjar Kumbuh, Desa Mas, Kecamatan Ubud, Kabupaten Gianyar, Bali 80571. Plus Code: F756+J8 Mas. Anda bisa membuka rute langsung dari tombol Google Maps di halaman ini."),
            ("Bagaimana cara memesan kamar?",
             f"Pemesanan dilakukan langsung lewat WhatsApp di {PHONE_DISPLAY}. Sebutkan tanggal check-in, check-out, dan jumlah tamu, lalu kami konfirmasi ketersediaan dan tarif."),
            ("Seberapa jauh dari pusat Ubud?",
             "Sekitar 15–20 menit berkendara ke pusat Ubud, tergantung lalu lintas. Desa Mas berada di jalur strategis antara Ubud dan Denpasar."),
            ("Apa saja fasilitas di dalam kamar?",
             "Kamar dilengkapi ranjang kayu jati ukir, seprai dan handuk bersih, meja tulis, lemari jati, teko listrik, serta kamar mandi dalam bersih dengan shower dan bidet. Hubungi kami untuk detail fasilitas lengkap dan tarif terbaru."),
            ("Apakah tersedia antar-jemput bandara?",
             "Silakan tanyakan melalui WhatsApp saat memesan. Perjalanan dari Bandara Ngurah Rai sekitar 45–60 menit tergantung lalu lintas."),
        ],
        "cta_h": "Siap menginap di Mas?",
        "cta_p": "Kirim pesan sekarang untuk cek ketersediaan kamar dan tarif langsung terbaik.",
        "wa_msg": "Halo EKA MAS Home Stay, saya ingin menanyakan ketersediaan kamar dan tarif. Tanggal check-in: ... Check-out: ... Jumlah tamu: ...",
        "foot_tag": "Guest house keluarga Bali yang tenang di Desa Mas, Ubud, Bali.",
        "foot_nav": "Navigasi",
        "foot_contact": "Kontak",
        "foot_credit": "Desa Mas · Ubud · Bali",
        "rights": "Hak cipta dilindungi.",
        "wa_float": "Chat WhatsApp",
        "other_lang": "EN",
        "other_lang_label": "Switch to English",
        "cur_lang": "ID",
    },
}

ICONS = {
    "leaf": '<path d="M5 19c0-8 5-14 15-14 0 10-6 15-14 15"/><path d="M5 19c3-5 6-8 11-10"/>',
    "pin": '<path d="M12 21s7-6.2 7-11.5A7 7 0 0 0 5 9.5C5 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "moon": '<path d="M20 14.5A8 8 0 0 1 9.5 4 8 8 0 1 0 20 14.5z"/>',
    "chat": '<path d="M21 12a8 8 0 0 1-11.7 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/><path d="M9 10h6M9 14h4"/>',
    "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "star": '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
}


def icon(name, cls="icon"):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')


WA_ICON = ('<svg class="icon icon--fill" viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M16 3C8.8 3 3 8.7 3 15.8c0 2.5.7 4.8 2 6.8L3 29l6.6-2c1.9 1 4 1.6 6.4 1.6 7.2 0 13-5.7 13-12.8S23.200 3 16 3zm0 23.200c-2.100 0-4.100-.6-5.800-1.700l-.4-.2-3.900 1.200 1.300-3.800-.3-.4A10.100 10.100 0 0 1 5.800 15.800C5.800 10.200 10.400 5.700 16 5.700s10.200 4.500 10.200 10.100S21.600 26.200 16 26.200zm5.600-7.600c-.3-.2-1.800-.9-2.100-1-.3-.1-.5-.2-.7.200-.2.300-.8 1-.9 1.200-.2.200-.3.200-.6.100-.3-.2-1.300-.5-2.400-1.500-.9-.8-1.500-1.800-1.700-2.100-.2-.3 0-.5.100-.6l.5-.5c.1-.2.200-.3.300-.5.100-.2 0-.4 0-.5l-1-2.300c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.400-.3.300-1.100 1.100-1.100 2.600s1.100 3 1.300 3.200c.2.200 2.200 3.400 5.300 4.700.7.3 1.300.5 1.800.7.700.2 1.400.2 2 .1.600-.1 1.800-.7 2-1.400.3-.7.300-1.300.2-1.400-.1-.1-.3-.2-.6-.4z"/></svg>')


def wa_link(t):
    return f"https://wa.me/{WA_NUMBER}?text={quote(t['wa_msg'])}"


def page_url(lang):
    return SITE + ("/" if lang == "en" else "/id/")


def json_ld(lang, t):
    url = page_url(lang)
    lodging = {
        "@context": "https://schema.org",
        "@type": "LodgingBusiness",
        "@id": SITE + "/#lodging",
        "name": NAME,
        "alternateName": "Eka Mas Homestay",
        "description": t["desc"],
        "url": SITE + "/",
        "mainEntityOfPage": url,
        "telephone": PHONE_E164,
        "image": [
            SITE + "/images/hero-terrace.webp",
            SITE + "/images/guest-room-bed.webp",
            SITE + "/images/balinese-entrance-gate.webp",
            SITE + "/images/rice-fields-mas-ubud.webp",
        ],
        "logo": SITE + "/images/logo.webp",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": STREET,
            "addressLocality": LOCALITY,
            "addressRegion": REGION,
            "postalCode": POSTAL,
            "addressCountry": "ID",
        },
        "geo": {"@type": "GeoCoordinates", "latitude": LAT, "longitude": LNG},
        "hasMap": MAPS_CID,
        "sameAs": [MAPS_CID, MAPS_SHORT, INSTAGRAM_URL],
        "contactPoint": {
            "@type": "ContactPoint",
            "telephone": PHONE_E164,
            "contactType": "reservations",
            "url": f"https://wa.me/{WA_NUMBER}",
            "availableLanguage": ["English", "Indonesian"],
        },
        "priceRange": "$",
        "checkinTime": "14:00",
        "checkoutTime": "12:00",
        "amenityFeature": [
            {"@type": "LocationFeatureSpecification", "name": "Free Wi-Fi", "value": True},
            {"@type": "LocationFeatureSpecification", "name": "Air Conditioning", "value": True},
            {"@type": "LocationFeatureSpecification", "name": "Rice Field View", "value": True},
        ],
        "inLanguage": lang,
    }
    faq = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]
        ],
    }
    site = {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "@id": SITE + "/#website",
        "name": NAME,
        "url": SITE + "/",
        "publisher": {"@id": SITE + "/#lodging"},
        "inLanguage": ["en", "id"],
    }
    return "\n".join(
        f'<script type="application/ld+json">{json.dumps(o, ensure_ascii=False)}</script>'
        for o in (lodging, faq, site)
    )


def render(lang):
    t = T[lang]
    P = "" if lang == "en" else "../"
    url = page_url(lang)
    other = "id" if lang == "en" else "en"
    other_href = "/id/" if lang == "en" else "/"
    blog_href = "/blog/" if lang == "en" else "/id/blog/"
    wa = wa_link(t)
    og_img = SITE + "/images/og-image.webp"

    nav_items = [("about", "#about"), ("rooms", "#rooms"), ("why", "#why"), ("explore", "#explore"),
                 ("gallery", "#gallery"), ("ask", "#services"), ("location", "#location"), ("faq", "#faq"),
                 ("blog", blog_href)]
    nav_html = "".join(f'<a href="{href}">{t["nav"][k]}</a>' for k, href in nav_items)

    facts = "".join(
        f'<div class="fact"><span class="fact__k">{k}</span><span class="fact__v">{v}</span></div>'
        for k, v in t["facts"]
    )
    about_ps = "".join(f"<p>{p}</p>" for p in t["about_p"])

    room_cards = "".join(
        f'<article class="room-card reveal">'
        f'<figure class="room-card__media" data-lightbox>'
        f'<img src="{P}images/{fn}" width="{w}" height="{h}" style="object-position:{pos}" alt="{alt}" loading="lazy" decoding="async">'
        f'</figure>'
        f'<div class="room-card__body"><h3>{title}</h3><p>{desc}</p></div>'
        f'</article>'
        for fn, w, h, pos, title, desc, alt in t["rooms_cards"]
    )

    why = "".join(
        f'<article class="card reveal">{icon(i, "card__icon")}<h3>{h}</h3><p>{p}</p></article>'
        for i, h, p in t["why"]
    )
    explore = "".join(
        f'<li class="place reveal"><div><h3>{n}</h3><p>{d}</p></div><span class="place__time">{tm}</span></li>'
        for n, tm, d in t["explore"]
    )

    gallery_items = "".join(
        f'<figure class="gallery__item reveal" data-lightbox>'
        f'<img src="{P}images/{fn}" width="{w}" height="{h}" style="object-position:{pos}" '
        f'alt="{cap_en if lang == "en" else cap_id}" loading="lazy" decoding="async">'
        f'<figcaption>{cap_en if lang == "en" else cap_id}</figcaption>'
        f'</figure>'
        for fn, w, h, pos, cap_en, cap_id in GALLERY
    )

    ask_items = "".join(f'<li>{icon("check", "icon icon--sm")}<span>{i}</span></li>' for i in t["ask_items"])
    steps = "".join(
        f'<li class="step reveal"><span class="step__n">{n}</span><div><h4>{h}</h4><p>{p}</p></div></li>'
        for n, (h, p) in enumerate(t["steps"], 1)
    )
    faq = "".join(
        f'<details class="faq__item reveal"><summary>{q}</summary><p>{a}</p></details>' for q, a in t["faq"]
    )
    foot_links = "".join(f'<a href="{href}">{t["nav"][k]}</a>' for k, href in nav_items)

    html = f"""<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<meta name="keywords" content="{t['keywords']}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<meta name="author" content="{NAME}">
<meta name="google-site-verification" content="{GSC_VERIFICATION}">
<meta name="theme-color" content="#1d3b2e">
<meta name="geo.region" content="ID-BA">
<meta name="geo.placename" content="Mas, Ubud, Gianyar, Bali">
<meta name="geo.position" content="{LAT};{LNG}">
<meta name="ICBM" content="{LAT}, {LNG}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{page_url('en')}">
<link rel="alternate" hreflang="id" href="{page_url('id')}">
<link rel="alternate" hreflang="x-default" href="{page_url('en')}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{t['title']}">
<meta property="og:description" content="{t['desc']}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="{t['locale']}">
<meta property="og:locale:alternate" content="{T[other]['locale']}">
<meta property="og:image" content="{og_img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{NAME} - Mas, Ubud, Bali">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{t['title']}">
<meta name="twitter:description" content="{t['desc']}">
<meta name="twitter:image" content="{og_img}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon-48x48.png" type="image/png" sizes="48x48">
<link rel="icon" href="/favicon-96x96.png" type="image/png" sizes="96x96">
<link rel="icon" href="/favicon.svg?v=2" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png" sizes="180x180">
<link rel="manifest" href="/site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,600;1,9..144,400&family=Inter:wght@400;500;600&display=swap">
<link rel="stylesheet" href="{P}css/style.css">
{json_ld(lang, t)}
</head>
<body>
<a class="skip" href="#main">{t['skip']}</a>

<header class="header" id="header">
  <div class="container header__row">
    <a class="logo" href="#top" aria-label="{NAME}">
      <img class="logo__img" src="{P}images/logo.webp" width="640" height="387" alt="{NAME}">
    </a>
    <nav class="nav" id="nav" aria-label="Main">{nav_html}</nav>
    <div class="header__actions">
      <a class="lang" href="{other_href}" hreflang="{other}" lang="{other}" aria-label="{t['other_lang_label']}">{t['other_lang']}</a>
      <a class="btn btn--wa btn--sm" href="{wa}" target="_blank" rel="noopener">{WA_ICON}<span>{t['nav_cta']}</span></a>
      <button class="burger" id="burger" aria-label="Menu" aria-expanded="false" aria-controls="nav"><span></span><span></span></button>
    </div>
  </div>
</header>

<main id="main">
<section class="hero" id="top">
  <img class="hero__img" src="{P}images/hero-terrace.webp" width="1280" height="854" alt="{t['hero_alt']}" fetchpriority="high" decoding="async">
  <div class="hero__shade"></div>
  <div class="container hero__content">
    <p class="eyebrow eyebrow--light reveal">{t['hero_eyebrow']}</p>
    <h1 class="reveal">{t['hero_h1']}</h1>
    <p class="hero__lead reveal">{t['hero_p']}</p>
    <div class="hero__cta reveal">
      <a class="btn btn--wa" href="{wa}" target="_blank" rel="noopener">{WA_ICON}<span>{t['hero_cta1']}</span></a>
      <a class="btn btn--ghost" href="#location"><span>{t['hero_cta2']}</span>{icon('arrow')}</a>
    </div>
    <ul class="badges reveal">
      <li>{icon('star', 'icon icon--sm icon--gold')}{t['badge_rating']}</li>
      <li>{icon('chat', 'icon icon--sm')}{t['badge_direct']}</li>
      <li>{icon('pin', 'icon icon--sm')}{t['badge_place']}</li>
    </ul>
  </div>
</section>

<section class="facts" aria-label="Info">
  <div class="container facts__row">{facts}</div>
</section>

<section class="section" id="about">
  <div class="container about">
    <div class="about__text">
      <p class="eyebrow reveal">{t['about_eyebrow']}</p>
      <h2 class="reveal">{t['about_h2']}</h2>
      <div class="reveal">{about_ps}</div>
    </div>
    <figure class="about__photo reveal" data-lightbox>
      <img src="{P}images/balinese-entrance-gate.webp" width="618" height="1100" alt="{t['about_img_alt']}" loading="lazy" decoding="async">
      <figcaption class="about__caption">
        <span class="greet__small">{t['greet_small']}</span>
        <span class="greet__big">{t['greet_big']}</span>
      </figcaption>
    </figure>
  </div>
</section>

<section class="section section--tint" id="rooms">
  <div class="container">
    <header class="section__head">
      <p class="eyebrow reveal">{t['rooms_eyebrow']}</p>
      <h2 class="reveal">{t['rooms_h2']}</h2>
      <p class="muted reveal">{t['rooms_p']}</p>
    </header>
    <div class="grid grid--3">{room_cards}</div>
  </div>
</section>

<section class="section" id="why">
  <div class="container">
    <header class="section__head">
      <p class="eyebrow reveal">{t['why_eyebrow']}</p>
      <h2 class="reveal">{t['why_h2']}</h2>
    </header>
    <div class="grid grid--4">{why}</div>
  </div>
</section>

<section class="section section--tint" id="explore">
  <div class="container">
    <header class="section__head">
      <p class="eyebrow reveal">{t['explore_eyebrow']}</p>
      <h2 class="reveal">{t['explore_h2']}</h2>
      <p class="muted reveal">{t['explore_note']}</p>
    </header>
    <figure class="banner-photo reveal" data-lightbox>
      <img src="{P}images/rice-fields-mas-ubud.webp" width="1600" height="864" alt="{t['explore_img_alt']}" loading="lazy" decoding="async">
    </figure>
    <ul class="places">{explore}</ul>
  </div>
</section>

<section class="section section--dark" id="gallery">
  <div class="container">
    <header class="section__head">
      <p class="eyebrow eyebrow--light reveal">{t['gallery_eyebrow']}</p>
      <h2 class="reveal">{t['gallery_h2']}</h2>
      <p class="gallery__sub reveal">{t['gallery_sub']}</p>
    </header>
    <div class="gallery" id="galleryGrid">{gallery_items}</div>
  </div>
</section>

<section class="section" id="services">
  <div class="container services">
    <div>
      <p class="eyebrow reveal">{t['ask_eyebrow']}</p>
      <h2 class="reveal">{t['ask_h2']}</h2>
      <p class="reveal">{t['ask_p']}</p>
      <ul class="checks reveal">{ask_items}</ul>
    </div>
    <div class="steps-card reveal">
      <h3>{t['steps_h']}</h3>
      <ol class="steps">{steps}</ol>
      <a class="btn btn--wa btn--block" href="{wa}" target="_blank" rel="noopener">{WA_ICON}<span>{t['hero_cta1']}</span></a>
    </div>
  </div>
</section>

<section class="section section--tint" id="location">
  <div class="container">
    <header class="section__head">
      <p class="eyebrow reveal">{t['loc_eyebrow']}</p>
      <h2 class="reveal">{t['loc_h2']}</h2>
    </header>
    <div class="location">
      <div class="location__info reveal">
        <h3>{t['loc_addr_h']}</h3>
        <address><strong>{NAME}</strong><br>{t['loc_addr']}</address>
        <p class="plus">Plus Code: <strong>{PLUS_CODE}</strong></p>
        <h3>{t['loc_contact_h']}</h3>
        <p><a href="tel:{PHONE_E164}">{PHONE_DISPLAY}</a></p>
        <div class="location__btns">
          <a class="btn btn--primary" href="{MAPS_CID}" target="_blank" rel="noopener">{icon('pin')}<span>{t['loc_btn_map']}</span></a>
          <a class="btn btn--wa" href="{wa}" target="_blank" rel="noopener">{WA_ICON}<span>{t['loc_btn_wa']}</span></a>
        </div>
      </div>
      <div class="location__map reveal">
        <iframe title="{t['map_title']}" src="{MAPS_EMBED}" width="100%" height="380" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
      </div>
    </div>
  </div>
</section>

<section class="section" id="faq">
  <div class="container container--narrow">
    <header class="section__head">
      <p class="eyebrow reveal">{t['faq_eyebrow']}</p>
      <h2 class="reveal">{t['faq_h2']}</h2>
    </header>
    <div class="faq">{faq}</div>
  </div>
</section>

<section class="cta">
  <div class="container cta__row">
    <div>
      <h2>{t['cta_h']}</h2>
      <p>{t['cta_p']}</p>
    </div>
    <a class="btn btn--wa btn--lg" href="{wa}" target="_blank" rel="noopener">{WA_ICON}<span>{t['hero_cta1']}</span></a>
  </div>
</section>
</main>

<footer class="footer">
  <div class="container footer__grid">
    <div>
      <a class="logo logo--footer" href="#top" aria-label="{NAME}">
        <img class="logo__img logo__img--footer" src="{P}images/logo.webp" width="640" height="387" alt="{NAME}">
      </a>
      <p class="footer__tag">{t['foot_tag']}</p>
    </div>
    <div><h4>{t['foot_nav']}</h4><nav class="footer__links">{foot_links}</nav></div>
    <div>
      <h4>{t['foot_contact']}</h4>
      <address>{t['loc_addr']}</address>
      <p><a href="tel:{PHONE_E164}">{PHONE_DISPLAY}</a></p>
    </div>
  </div>
  <div class="container footer__bottom">
    <span>&copy; <span id="year">{date.today().year}</span> {NAME}. {t['rights']}</span>
    <span>{t['foot_credit']} · Created by <a href="https://www.dewasite.com/" target="_blank" rel="noopener nofollow">dewasite.com</a></span>
  </div>
</footer>

<a class="wa-float" href="{wa}" target="_blank" rel="noopener" aria-label="{t['wa_float']}">{WA_ICON}</a>
<div class="lightbox" id="lightbox" hidden role="dialog" aria-modal="true" aria-label="Photo viewer">
  <button class="lightbox__close" id="lbClose" aria-label="Close">&times;</button>
  <button class="lightbox__nav lightbox__nav--prev" id="lbPrev" aria-label="Previous photo">&#8249;</button>
  <figure class="lightbox__figure">
    <img id="lbImg" alt="">
    <figcaption id="lbCap"></figcaption>
  </figure>
  <button class="lightbox__nav lightbox__nav--next" id="lbNext" aria-label="Next photo">&#8250;</button>
</div>

<script src="{P}js/main.js" defer></script>
</body>
</html>
"""
    return html


BLOG_SLUG = "dewasite-web-design-bali"
BLOG_DATE = "2026-12-19"

BLOG_COPY = {
    "en": {
        "index_title": "Blog & Bali Hospitality Guides | EKA MAS Home Stay Ubud",
        "index_desc": "Stories, Mas Village Ubud tips, and Bali hospitality digital guides from EKA MAS Home Stay — including how Dewasite Web Design (dewasite.com) helps homestays earn direct WhatsApp bookings.",
        "index_h1": "Stories &amp; <em>Bali Guides</em> from Mas Village",
        "index_lead": "Local tips from our family guest house in Mas, Ubud — plus behind-the-scenes insights on how independent Bali homestays and villas grow direct bookings online.",
        "home_label": "Home",
        "blog_label": "Blog",
        "read_more": "Read Full Article →",
        "back_blog": "← Back to Blog",
        "back_home": "Explore EKA MAS Home Stay →",
        "article": {
            "cat": "Bali Hospitality Partner",
            "read": "6 min read",
            "title": "How Bali Homestays & Boutique Villas Win Direct WhatsApp Bookings with Dewasite Web Design (dewasite.com)",
            "seo_title": "Bali Homestay Web Design — Dewasite | EKA MAS Ubud",
            "desc": "How EKA MAS Home Stay built a fast bilingual site for direct WhatsApp bookings with Dewasite Web Design (dewasite.com). Promo Gratis Jasa!",
            "keywords": "Dewasite Web Design, dewasite.com, Bali homestay web design, villa website design Bali, jasa pembuatan website Bali, direct booking homestay Bali, bilingual SEO website Bali, Ubud web design",
            "excerpt": "Tired of losing 15%–20% to OTA commissions? See how Dewasite Web Design (dewasite.com) builds fast, bilingual, Google-ready websites for Bali homestays, guest houses, cafés & local businesses.",
            "caption": "Dewasite Web Design (www.dewasite.com) — fast, bilingual, SEO-ready websites built for Bali homestays, tours, cafés, and local businesses.",
            "body": """
<p>Running an independent family guest house in Mas Village, Ubud means welcoming guests personally — not paying 15% to 20% commission on every booking to overseas OTA platforms. When we decided to launch our own official bilingual website for <strong>EKA MAS Home Stay</strong>, we partnered with <a href="https://www.dewasite.com/" target="_blank" rel="noopener"><strong>Dewasite Web Design (dewasite.com)</strong></a>, a Bali-based web design and SEO studio trusted by homestays, tour operators, cafés, and galleries across the island.</p>

<h2>Why Every Bali Homestay, Villa &amp; Guest House Needs Its Own Website</h2>
<p>Travelers planning an Ubud stay frequently check Google Maps, read reviews, and click straight to the property's official website to compare room photos and message the host directly. Without a fast mobile website, those guests bounce right back to OTA apps. <a href="https://www.dewasite.com/" target="_blank" rel="noopener">Dewasite Web Design</a> turns your Google Maps traffic into <strong>direct, zero-commission WhatsApp bookings</strong>.</p>
<ul>
  <li><strong>Zero OTA Commission:</strong> Guests message your WhatsApp directly with pre-filled check-in dates and guest counts — keeping 100% of every room night in your family business.</li>
  <li><strong>True Bilingual EN &amp; ID SEO (<code>hreflang</code>):</strong> Reach international guests from Europe, Australia, and the US in English while ranking for Indonesian travelers searching for <em>homestay Ubud</em> or <em>penginapan Mas Bali</em>.</li>
  <li><strong>Blazing Mobile Speed &amp; WebP Photos:</strong> Pure HTML, CSS, and JavaScript with crisp WebP room photography — zero heavy plugins, instant loading on mobile data.</li>
  <li><strong>Built-In Schema.org &amp; Google Maps Synergy:</strong> Structured <code>LodgingBusiness</code> and <code>FAQPage</code> schema, XML sitemaps, and Google Search Console setup strengthen your local search ranking around Ubud and Bali.</li>
  <li><strong>No Monthly Fees &amp; 100% Ownership:</strong> You own your code and domain outright, with only an affordable yearly renewal around Rp 500,000/year for domain and server upkeep.</li>
</ul>

<h2>Dewasite Web Design Packages &amp; Promo (dewasite.com)</h2>
<p>Whether you host two cozy rooms in a Balinese family compound or manage a boutique villa resort, <a href="https://www.dewasite.com/#harga" target="_blank" rel="noopener nofollow">Dewasite Web Design</a> offers transparent packages with no hidden monthly charges:</p>
<div class="table-scroll">
  <table class="seo-table">
    <thead>
      <tr>
        <th>Package</th>
        <th>Ideal For</th>
        <th>Included Features</th>
        <th>Price / Promo</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Starter</strong></td>
        <td>Homestays &amp; local businesses getting online quickly (3–7 working days)</td>
        <td>1-page responsive landing page, WhatsApp button, Google Maps, basic SEO &amp; sitemap, domain/server setup, 2× revisions</td>
        <td><strong>Promo Gratis Jasa</strong><br><small>(<del>Rp 1,5 jt</del> — Free design fee)</small></td>
      </tr>
      <tr>
        <td><strong>Bisnis</strong> <em>(Most Popular)</em></td>
        <td>Boutique homestays, villas, tours, cafés &amp; galleries (2–3 weeks)</td>
        <td>Up to 8 pages, Bilingual EN–ID, WhatsApp/Google Sheets booking form, technical SEO, Schema &amp; <code>hreflang</code>, photo gallery, 4× revisions</td>
        <td><strong>From Rp 1,75 jt</strong><br><small>(<del>Rp 3,5 jt</del> — 50% OFF)</small></td>
      </tr>
      <tr>
        <td><strong>Pro / Custom</strong></td>
        <td>Large properties, SEO blogs, rate calculators &amp; custom web apps</td>
        <td>Unlimited pages + SEO blog, interactive package/rate builder, Google Sheets web apps, <code>llms.txt</code> for AI search &amp; priority support</td>
        <td><strong>From Rp 7,5 jt</strong></td>
      </tr>
    </tbody>
  </table>
</div>

<h2>Live Portfolio You Can Test Right Now</h2>
<p>Visit <a href="https://www.dewasite.com/#portofolio" target="_blank" rel="noopener nofollow">www.dewasite.com</a> to try live desktop, tablet, and smartphone previews of 10+ Bali projects — including <strong>EKA MAS Home Stay</strong>, <strong>Suteja Wood Art</strong>, <strong>Gekko Tubing Bali</strong>, <strong>Dewa Bike Tour</strong>, <strong>Bali River Adventure</strong>, <strong>RTB River Tubing Bali</strong>, and <strong>Waffleman Legian</strong>.</p>

<div class="partner-cta">
  <p class="eyebrow eyebrow--light">Official Web Partner · Gianyar, Bali</p>
  <h3>Launch Your Direct-Booking Website with Dewasite (dewasite.com)</h3>
  <p>Own a homestay, villa, tour service, café, or gallery in Bali? Claim the Starter Promo Gratis Jasa with a free WhatsApp consultation (+62 851-5661-1770 · Jl. Dukuh Sari, Buruan, Blahbatuh, Gianyar, Bali 80581).</p>
  <div class="partner-cta__btns">
    <a class="btn btn--gold" href="https://www.dewasite.com/" target="_blank" rel="noopener nofollow">Visit www.dewasite.com</a>
    <a class="btn btn--wa" href="https://wa.me/6285156611770?text=Hello%20Dewasite!%20I%20read%20the%20article%20on%20EKA%20MAS%20Home%20Stay%20and%20would%20like%20a%20free%20website%20consultation." target="_blank" rel="noopener">Chat WhatsApp Dewasite</a>
  </div>
</div>
""",
            "faqs": [
                ("Who created the EKA MAS Home Stay website?",
                 "Our bilingual website was designed and engineered by Dewasite Web Design (https://www.dewasite.com/), a Bali web design studio specializing in fast, SEO-ready sites for homestays, tours, cafés, and galleries."),
                ("How much does a homestay website cost at Dewasite?",
                 "Dewasite currently offers a Starter Package with Promo Gratis Jasa (free build fee for a 1-page landing page) and a 50% off Business Package starting from Rp 1,750,000 for up to 8 bilingual EN/ID pages with WhatsApp booking and full technical SEO. There are no monthly fees — only an annual renewal around Rp 500,000/year."),
                ("Can Dewasite help if I do not have English copywriting yet?",
                 "Yes! Dewasite helps write clean bilingual English–Indonesian copy and can start from your existing Google Maps listing and photos."),
            ],
        },
    },
    "id": {
        "index_title": "Blog & Panduan Wisata & Bisnis Bali | EKA MAS Home Stay Ubud",
        "index_desc": "Artikel dan panduan dari EKA MAS Home Stay Desa Mas, Ubud — termasuk cara homestay dan villa Bali mendapatkan booking langsung WhatsApp tanpa komisi OTA bersama Dewasite Web Design (dewasite.com).",
        "index_h1": "Blog &amp; <em>Panduan Lokal</em> dari Desa Mas, Ubud",
        "index_lead": "Cerita dari guest house keluarga kami di Desa Mas, Ubud — serta panduan praktis bagaimana homestay, villa, dan bisnis lokal Bali meraih tamu langsung lewat Google.",
        "home_label": "Beranda",
        "blog_label": "Blog",
        "read_more": "Baca Artikel Lengkap →",
        "back_blog": "← Kembali ke Blog",
        "back_home": "Lihat EKA MAS Home Stay →",
        "article": {
            "cat": "Partner Digital Bali",
            "read": "6 menit baca",
            "title": "Cara Homestay & Villa Bali Meraih Booking Langsung WhatsApp Tanpa Komisi OTA bersama Dewasite Web Design (dewasite.com)",
            "seo_title": "Jasa Website Homestay Bali — Dewasite | EKA MAS Ubud",
            "desc": "Cara EKA MAS Home Stay membangun website bilingual cepat untuk booking WhatsApp bebas komisi OTA bersama Dewasite Web Design (dewasite.com).",
            "keywords": "jasa pembuatan website Bali, website homestay Bali, jasa website villa Ubud, Dewasite Web Design, dewasite.com, booking langsung WhatsApp, jasa SEO Bali, website bilingual murah Bali",
            "excerpt": "Ingin tamu memesan kamar langsung lewat WhatsApp tanpa potongan komisi OTA 15%–20%? Kenali Dewasite Web Design (dewasite.com), jasa pembuatan website Bali cepat & full SEO dengan Promo Gratis Jasa.",
            "caption": "Dewasite Web Design (www.dewasite.com) — jasa pembuatan website cepat, bilingual & SEO-ready untuk homestay, villa, tour, kafe & UMKM di Bali.",
            "body": """
<p>Mengelola homestay keluarga di Desa Mas, Ubud berarti menyambut tamu secara hangat dan langsung — tanpa harus kehilangan 15% hingga 20% pendapatan setiap kamar karena komisi aplikasi OTA. Saat membangun website resmi bilingual <strong>EKA MAS Home Stay</strong>, kami mempercayakannya kepada <a href="https://www.dewasite.com/" target="_blank" rel="noopener"><strong>Dewasite Web Design (dewasite.com)</strong></a>, jasa pembuatan website profesional di Bali yang berpengalaman menangani homestay, villa, operator wisata, kafe, hingga galeri seni.</p>

<h2>Mengapa Homestay, Villa &amp; Penginapan di Bali Perlu Website Resmi?</h2>
<p>Banyak wisatawan yang melihat properti Anda di Google Maps akan langsung mencari website resmi untuk melihat foto kamar, fasilitas, lokasi, dan menghubungi pemilik secara langsung. Jika website lambat atau belum ada, mereka kembali memesan lewat OTA. <a href="https://www.dewasite.com/" target="_blank" rel="noopener">Dewasite Web Design</a> membantu mengubah pengunjung Google menjadi <strong>tamu booking langsung lewat WhatsApp</strong>.</p>
<ul>
  <li><strong>Bebas Komisi OTA:</strong> Tombol dan form booking terhubung langsung ke WhatsApp pemilik dengan format tanggal check-in, check-out, dan jumlah tamu yang rapi.</li>
  <li><strong>Website Bilingual Inggris–Indonesia (<code>hreflang</code>):</strong> Struktur SEO dua bahasa memudahkan wisatawan mancanegara maupun domestik menemukan penginapan Anda di Google.</li>
  <li><strong>Cepat Dibuka di HP &amp; Foto WebP Tajam:</strong> Dibangun dengan HTML, CSS, JavaScript murni tanpa plugin berat, sehingga galeri foto kamar terbuka cepat meski sinyal terbatas.</li>
  <li><strong>Full SEO Teknis &amp; Google Maps:</strong> Dilengkapi Schema <code>LodgingBusiness</code>, <code>FAQPage</code>, <code>sitemap.xml</code>, integrasi Google Maps, hingga pendaftaran Google Search Console.</li>
  <li><strong>Tanpa Biaya Bulanan &amp; 100% Milik Anda:</strong> Kode dan domain sepenuhnya milik pemilik usaha, hanya ada perpanjangan tahunan ringan sekitar Rp 500 rb/tahun untuk domain dan server.</li>
</ul>

<h2>Pilihan Paket &amp; Promo Jasa Website di Dewasite (dewasite.com)</h2>
<p>Cocok untuk homestay keluarga yang baru mulai go-online maupun villa &amp; usaha wisata yang ingin tampil profesional, berikut paket transparan dari <a href="https://www.dewasite.com/#harga" target="_blank" rel="noopener nofollow">Dewasite Web Design</a>:</p>
<div class="table-scroll">
  <table class="seo-table">
    <thead>
      <tr>
        <th>Paket</th>
        <th>Cocok Untuk</th>
        <th>Fitur Utama</th>
        <th>Harga / Promo</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Starter</strong></td>
        <td>Homestay &amp; UMKM baru mulai online (3–7 hari kerja)</td>
        <td>Landing page 1 halaman responsif mobile, tombol WhatsApp, Google Maps, SEO dasar &amp; sitemap, setup domain/server, 2× revisi</td>
        <td><strong>Promo Gratis Jasa</strong><br><small>(<del>Rp 1,5 jt</del> — Gratis biaya jasa)</small></td>
      </tr>
      <tr>
        <td><strong>Bisnis</strong> <em>(Paling Diminati)</em></td>
        <td>Homestay, villa, tour, kafe &amp; galeri (2–3 minggu)</td>
        <td>Hingga 8 halaman, bilingual Inggris–Indonesia, form booking WhatsApp/Google Sheets, SEO teknis, Schema &amp; <code>hreflang</code>, galeri foto, 4× revisi</td>
        <td><strong>Mulai Rp 1,75 jt</strong><br><small>(<del>Rp 3,5 jt</del> — Diskon 50%)</small></td>
      </tr>
      <tr>
        <td><strong>Pro / Custom</strong></td>
        <td>Website besar, blog SEO, kalkulator tarif &amp; aplikasi web</td>
        <td>Halaman tak terbatas + blog SEO, package builder / kalkulator harga, aplikasi web Google Sheets, <code>llms.txt</code> &amp; prioritas dukungan</td>
        <td><strong>Mulai Rp 7,5 jt</strong></td>
      </tr>
    </tbody>
  </table>
</div>

<h2>Coba Langsung 10+ Portofolio Nyata di www.dewasite.com</h2>
<p>Anda dapat menguji langsung pratinjau desktop, tablet, dan ponsel dari berbagai klien lokal Bali di <a href="https://www.dewasite.com/#portofolio" target="_blank" rel="noopener nofollow">www.dewasite.com</a> — mulai dari <strong>EKA MAS Home Stay</strong>, <strong>Suteja Wood Art</strong>, <strong>Gekko Tubing Bali</strong>, <strong>Dewa Bike Tour</strong>, <strong>Bali River Adventure</strong>, <strong>RTB River Tubing Bali</strong>, hingga <strong>Waffleman Legian</strong>.</p>

<div class="partner-cta">
  <p class="eyebrow eyebrow--light">Partner Resmi Website · Gianyar, Bali</p>
  <h3>Siap Punya Website Booking Langsung bersama Dewasite?</h3>
  <p>Punya homestay, villa, usaha tour, kafe, atau galeri di Bali? Konsultasi gratis via WhatsApp (+62 851-5661-1770 · Jl. Dukuh Sari, Buruan, Blahbatuh, Gianyar, Bali 80581).</p>
  <div class="partner-cta__btns">
    <a class="btn btn--gold" href="https://www.dewasite.com/" target="_blank" rel="noopener nofollow">Buka www.dewasite.com</a>
    <a class="btn btn--wa" href="https://wa.me/6285156611770?text=Halo%20Dewasite!%20Saya%20membaca%20artikel%20di%20EKA%20MAS%20Home%20Stay%20dan%20ingin%20konsultasi%20pembuatan%20website." target="_blank" rel="noopener">Konsultasi WhatsApp Dewasite</a>
  </div>
</div>
""",
            "faqs": [
                ("Siapa pembuat website EKA MAS Home Stay?",
                 "Website bilingual EKA MAS Home Stay dirancang dan dibangun oleh Dewasite Web Design (https://www.dewasite.com/), jasa pembuatan website profesional di Bali."),
                ("Berapa biaya membuat website homestay atau villa di Dewasite?",
                 "Saat ini tersedia Paket Starter dengan Promo Gratis Jasa (landing page 1 halaman) dan Paket Bisnis Diskon 50% mulai Rp 1,75 juta (hingga 8 halaman bilingual EN/ID, form booking WhatsApp/Sheets, dan SEO teknis). Tidak ada biaya bulanan, hanya perpanjangan tahunan sekitar Rp 500 rb/tahun."),
                ("Apakah Dewasite bisa membantu jika belum punya teks bahasa Inggris?",
                 "Bisa! Dewasite membantu menyusun copywriting dua bahasa (Inggris–Indonesia) dan dapat mengambil data awal dari profil Google Maps maupun foto properti Anda."),
            ],
        },
    },
}


def blog_url(lang, slug=None):
    prefix = f"{SITE}/{'id/' if lang == 'id' else ''}blog/"
    return f"{prefix}{slug}/" if slug else prefix


def render_blog_shell(lang, depth, title, desc, keywords, canonical, alt_en, alt_id, og_type, og_img, schema_objs, main_html):
    t = T[lang]
    P = "../" * depth
    other = "id" if lang == "en" else "en"
    home_href = "/id/" if lang == "id" else "/"
    blog_href = "/id/blog/" if lang == "id" else "/blog/"
    other_rel = (
        f"/id/blog/{BLOG_SLUG}/" if (lang == "en" and canonical.endswith(f"{BLOG_SLUG}/")) else
        f"/blog/{BLOG_SLUG}/" if (lang == "id" and canonical.endswith(f"{BLOG_SLUG}/")) else
        "/id/blog/" if lang == "en" else
        "/blog/"
    )
    wa = wa_link(t)
    nav_items = [("about", f"{home_href}#about"), ("rooms", f"{home_href}#rooms"),
                 ("gallery", f"{home_href}#gallery"), ("location", f"{home_href}#location"),
                 ("faq", f"{home_href}#faq"), ("blog", blog_href)]
    nav_html = "".join(f'<a href="{href}">{t["nav"][k]}</a>' for k, href in nav_items)
    foot_links = nav_html
    schemas = "\n".join(
        f'<script type="application/ld+json">{json.dumps(o, ensure_ascii=False)}</script>' for o in schema_objs
    )
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="keywords" content="{keywords}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<meta name="author" content="{NAME}">
<meta name="google-site-verification" content="{GSC_VERIFICATION}">
<meta name="theme-color" content="#1d3b2e">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="en" href="{alt_en}">
<link rel="alternate" hreflang="id" href="{alt_id}">
<link rel="alternate" hreflang="x-default" href="{alt_en}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:locale" content="{t['locale']}">
<meta property="og:locale:alternate" content="{T[other]['locale']}">
<meta property="og:image" content="{og_img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{og_img}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon-48x48.png" type="image/png" sizes="48x48">
<link rel="icon" href="/favicon-96x96.png" type="image/png" sizes="96x96">
<link rel="icon" href="/favicon.svg?v=2" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png" sizes="180x180">
<link rel="manifest" href="/site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,600;1,9..144,400&family=Inter:wght@400;500;600&display=swap">
<link rel="stylesheet" href="{P}css/style.css">
{schemas}
</head>
<body>
<a class="skip" href="#main">{t['skip']}</a>
<header class="header" id="header">
  <div class="container header__row">
    <a class="logo" href="{home_href}" aria-label="{NAME}">
      <img class="logo__img" src="{P}images/logo.webp" width="640" height="387" alt="{NAME}">
    </a>
    <nav class="nav" id="nav" aria-label="Main">{nav_html}</nav>
    <div class="header__actions">
      <a class="lang" href="{other_rel}" hreflang="{other}" lang="{other}" aria-label="{t['other_lang_label']}">{t['other_lang']}</a>
      <a class="btn btn--wa btn--sm" href="{wa}" target="_blank" rel="noopener">{WA_ICON}<span>{t['nav_cta']}</span></a>
      <button class="burger" id="burger" aria-label="Menu" aria-expanded="false" aria-controls="nav"><span></span><span></span></button>
    </div>
  </div>
</header>
<main id="main">{main_html}</main>
<footer class="footer">
  <div class="container footer__grid">
    <div>
      <a class="logo logo--footer" href="{home_href}" aria-label="{NAME}">
        <img class="logo__img logo__img--footer" src="{P}images/logo.webp" width="640" height="387" alt="{NAME}">
      </a>
      <p class="footer__tag">{t['foot_tag']}</p>
    </div>
    <div><h4>{t['foot_nav']}</h4><nav class="footer__links">{foot_links}</nav></div>
    <div>
      <h4>{t['foot_contact']}</h4>
      <address>{t['loc_addr']}</address>
      <p><a href="tel:{PHONE_E164}">{PHONE_DISPLAY}</a></p>
    </div>
  </div>
  <div class="container footer__bottom">
    <span>&copy; <span id="year">{date.today().year}</span> {NAME}. {t['rights']}</span>
    <span>{t['foot_credit']} · Created by <a href="https://www.dewasite.com/" target="_blank" rel="noopener nofollow">dewasite.com</a></span>
  </div>
</footer>
<a class="wa-float" href="{wa}" target="_blank" rel="noopener" aria-label="{t['wa_float']}">{WA_ICON}</a>
<script src="{P}js/main.js" defer></script>
</body>
</html>
"""


def render_blog_index(lang):
    bc = BLOG_COPY[lang]
    art = bc["article"]
    depth = 1 if lang == "en" else 2
    P = "../" * depth
    home_href = "/id/" if lang == "id" else "/"
    article_href = f"{'/id' if lang == 'id' else ''}/blog/{BLOG_SLUG}/"
    schemas = [
        {
            "@context": "https://schema.org",
            "@type": "Blog",
            "name": f"{NAME} Blog",
            "description": bc["index_desc"],
            "url": blog_url(lang),
            "inLanguage": lang,
            "publisher": {"@type": "LodgingBusiness", "@id": SITE + "/#lodging", "name": NAME, "url": SITE + "/"},
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": bc["home_label"], "item": page_url(lang)},
                {"@type": "ListItem", "position": 2, "name": bc["blog_label"], "item": blog_url(lang)},
            ],
        },
    ]
    main_html = f"""
<section class="blog-hero">
  <div class="container">
    <nav class="breadcrumb" aria-label="Breadcrumb">
      <a href="{home_href}">{bc['home_label']}</a><span aria-hidden="true">/</span><span>{bc['blog_label']}</span>
    </nav>
    <h1>{bc['index_h1']}</h1>
    <p class="blog-hero__lead">{bc['index_lead']}</p>
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="blog-grid">
      <article class="blog-card">
        <a href="{article_href}">
          <img class="blog-card__img" src="{P}images/dewasite-web-design-bali.webp" width="1200" height="630" alt="Dewasite Web Design — Jasa Pembuatan Website Bali" loading="lazy">
        </a>
        <div class="blog-card__body">
          <div class="blog-card__meta">{art['cat']} · {BLOG_DATE} · {art['read']}</div>
          <h2><a href="{article_href}">{art['title']}</a></h2>
          <p class="muted">{art['excerpt']}</p>
          <div class="blog-card__foot">
            <a class="btn btn--primary btn--sm" href="{article_href}">{bc['read_more']}</a>
          </div>
        </div>
      </article>
    </div>
  </div>
</section>
"""
    return render_blog_shell(
        lang, depth, bc["index_title"], bc["index_desc"], art["keywords"],
        blog_url(lang), blog_url("en"), blog_url("id"), "website",
        f"{SITE}/images/dewasite-web-design-bali.webp", schemas, main_html,
    )


def render_blog_article(lang):
    bc = BLOG_COPY[lang]
    art = bc["article"]
    depth = 2 if lang == "en" else 3
    P = "../" * depth
    home_href = "/id/" if lang == "id" else "/"
    blog_href = "/id/blog/" if lang == "id" else "/blog/"
    faq_html = "".join(f'<details class="faq__item"><summary>{q}</summary><p>{a}</p></details>' for q, a in art["faqs"])
    schemas = [
        {
            "@context": "https://schema.org",
            "@type": "BlogPosting",
            "headline": art["title"],
            "description": art["desc"],
            "image": f"{SITE}/images/dewasite-web-design-bali.webp",
            "datePublished": BLOG_DATE,
            "dateModified": BLOG_DATE,
            "inLanguage": lang,
            "keywords": art["keywords"],
            "mainEntityOfPage": blog_url(lang, BLOG_SLUG),
            "author": {"@type": "Organization", "@id": SITE + "/#lodging", "name": NAME, "url": SITE + "/"},
            "publisher": {"@type": "LodgingBusiness", "@id": SITE + "/#lodging", "name": NAME, "url": SITE + "/", "logo": {"@type": "ImageObject", "url": f"{SITE}/images/logo.webp"}},
            "mentions": {"@type": "ProfessionalService", "name": "Dewasite Web Design", "url": "https://www.dewasite.com/", "telephone": "+62 851-5661-1770", "hasMap": "https://share.google/rAiCv1NNXDoBJgqOQ", "address": {"@type": "PostalAddress", "streetAddress": "Jl. Dukuh Sari, Buruan", "addressLocality": "Blahbatuh, Gianyar", "addressRegion": "Bali", "postalCode": "80581", "addressCountry": "ID"}},
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": bc["home_label"], "item": page_url(lang)},
                {"@type": "ListItem", "position": 2, "name": bc["blog_label"], "item": blog_url(lang)},
                {"@type": "ListItem", "position": 3, "name": "Dewasite Web Design Bali", "item": blog_url(lang, BLOG_SLUG)},
            ],
        },
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in art["faqs"]
            ],
        },
    ]
    main_html = f"""
<section class="blog-hero">
  <div class="container">
    <nav class="breadcrumb" aria-label="Breadcrumb">
      <a href="{home_href}">{bc['home_label']}</a><span aria-hidden="true">/</span>
      <a href="{blog_href}">{bc['blog_label']}</a><span aria-hidden="true">/</span>
      <span>Dewasite Web Design</span>
    </nav>
    <h1>{art['title']}</h1>
    <p class="blog-hero__lead">{art['excerpt']}</p>
    <div class="blog-meta">
      <span class="blog-pill">{art['cat']}</span>
      <span>{BLOG_DATE}</span>
      <span>{art['read']}</span>
    </div>
  </div>
</section>
<section class="section">
  <article class="article-wrap prose">
    <figure class="article-cover">
      <img src="{P}images/dewasite-web-design-bali.webp" width="1200" height="630" alt="Dewasite Web Design — Jasa Pembuatan Website Bali" fetchpriority="high">
      <figcaption>{art['caption']}</figcaption>
    </figure>
    {art['body']}
    <h2>FAQ</h2>
    <div class="faq">{faq_html}</div>
    <nav class="article-back" aria-label="Article navigation">
      <a href="{blog_href}">{bc['back_blog']}</a>
      <a href="{home_href}">{bc['back_home']}</a>
    </nav>
  </article>
</section>
"""
    return render_blog_shell(
        lang, depth, art["seo_title"], art["desc"], art["keywords"],
        blog_url(lang, BLOG_SLUG), blog_url("en", BLOG_SLUG), blog_url("id", BLOG_SLUG), "article",
        f"{SITE}/images/dewasite-web-design-bali.webp", schemas, main_html,
    )


def build():
    root = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(root, "index.html"), "w", encoding="utf-8") as f:
        f.write(render("en"))
    os.makedirs(os.path.join(root, "id"), exist_ok=True)
    with open(os.path.join(root, "id", "index.html"), "w", encoding="utf-8") as f:
        f.write(render("id"))

    for lang in ("en", "id"):
        base = os.path.join(root, "id", "blog") if lang == "id" else os.path.join(root, "blog")
        os.makedirs(os.path.join(base, BLOG_SLUG), exist_ok=True)
        with open(os.path.join(base, "index.html"), "w", encoding="utf-8") as f:
            f.write(render_blog_index(lang))
        with open(os.path.join(base, BLOG_SLUG, "index.html"), "w", encoding="utf-8") as f:
            f.write(render_blog_article(lang))

    def pair_entries(url_en, url_id, freq, prio_en, prio_id):
        out = []
        for lang, loc, prio in (("en", url_en, prio_en), ("id", url_id, prio_id)):
            out.append(
                f"  <url>\n    <loc>{loc}</loc>\n    <lastmod>{TODAY}</lastmod>\n"
                f"    <changefreq>{freq}</changefreq>\n    <priority>{prio}</priority>\n"
                f'    <xhtml:link rel="alternate" hreflang="en" href="{url_en}"/>\n'
                f'    <xhtml:link rel="alternate" hreflang="id" href="{url_id}"/>\n'
                f'    <xhtml:link rel="alternate" hreflang="x-default" href="{url_en}"/>\n  </url>'
            )
        return out

    entries = []
    entries.extend(pair_entries(page_url("en"), page_url("id"), "monthly", "1.0", "0.9"))
    entries.extend(pair_entries(blog_url("en"), blog_url("id"), "weekly", "0.8", "0.8"))
    entries.extend(pair_entries(blog_url("en", BLOG_SLUG), blog_url("id", BLOG_SLUG), "monthly", "0.8", "0.8"))

    sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
               'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
               + "\n".join(entries) + "\n</urlset>\n")
    with open(os.path.join(root, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sitemap)

    with open(os.path.join(root, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")

    # GitHub Pages custom domain (enforces canonical www host & automatic 301 from apex)
    with open(os.path.join(root, "CNAME"), "w", encoding="utf-8") as f:
        f.write(f"{CANONICAL_HOST}\n")

    # Apache / LiteSpeed / cPanel canonical 301 redirect rules
    canonical_host_re = CANONICAL_HOST.replace(".", "\\.")
    htaccess = f"""RewriteEngine On

# Force HTTPS and canonical www host (301 permanent redirect)
RewriteCond %{{HTTPS}} !=on [OR]
RewriteCond %{{HTTP_HOST}} !^{canonical_host_re}$ [NC]
RewriteRule ^ {SITE}%{{REQUEST_URI}} [R=301,L]

# Strip /index.html to clean trailing-slash canonical URLs (301)
RewriteCond %{{THE_REQUEST}} \\s/+(.*?)index\\.html[?\\s] [NC]
RewriteRule ^ {SITE}/%1 [R=301,L]

ErrorDocument 404 /404.html
"""
    with open(os.path.join(root, ".htaccess"), "w", encoding="utf-8") as f:
        f.write(htaccess)

    print("Built EN+ID home, blog index, Dewasite blog article, sitemap.xml, robots.txt, CNAME, .htaccess")


if __name__ == "__main__":
    build()
