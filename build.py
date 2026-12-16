#!/usr/bin/env python3
"""
Build script for EKA MAS Home Stay website.

Generates:
  index.html       (English, default)
  id/index.html    (Bahasa Indonesia)
  sitemap.xml
  robots.txt

Run:  python3 build.py
Change SITE below to the real domain before deploying.
"""
import json
import os
from datetime import date
from urllib.parse import quote

# ---------------------------------------------------------------------------
# Business data (verified from the Google Maps listing & real property photos)
# ---------------------------------------------------------------------------
SITE = "https://www.ekamashomestay.com"  # <- replace with the real domain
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
MAPS_EMBED = f"https://www.google.com/maps?q={LAT},{LNG}&z=16&output=embed"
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
                "gallery": "Gallery", "ask": "Services", "location": "Location", "faq": "FAQ"},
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
        "loc_btn_map": "Open in Google Maps",
        "loc_btn_wa": "Chat on WhatsApp",
        "map_title": "Map showing the location of EKA MAS Home Stay on Google Maps",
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
                "gallery": "Galeri", "ask": "Layanan", "location": "Lokasi", "faq": "FAQ"},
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
        "loc_btn_map": "Buka di Google Maps",
        "loc_btn_wa": "Chat WhatsApp",
        "map_title": "Peta lokasi EKA MAS Home Stay di Google Maps",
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
        "@id": url + "#lodging",
        "name": NAME,
        "alternateName": "Eka Mas Homestay",
        "description": t["desc"],
        "url": url,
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
        "hasMap": MAPS_SHORT,
        "sameAs": [MAPS_SHORT],
        "contactPoint": {
            "@type": "ContactPoint",
            "telephone": PHONE_E164,
            "contactType": "reservations",
            "availableLanguage": ["English", "Indonesian"],
        },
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
        "name": NAME,
        "url": SITE + "/",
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
    other_href = (P + "id/index.html") if lang == "en" else "../index.html"
    wa = wa_link(t)
    og_img = SITE + "/images/og-image.webp"

    nav_items = [("about", "#about"), ("rooms", "#rooms"), ("why", "#why"), ("explore", "#explore"),
                 ("gallery", "#gallery"), ("ask", "#services"), ("location", "#location"), ("faq", "#faq")]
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
<link rel="icon" href="{P}favicon.svg" type="image/svg+xml">
<link rel="manifest" href="{P}site.webmanifest">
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
        <address>{t['loc_addr']}</address>
        <p class="plus">Plus Code: <strong>{PLUS_CODE}</strong></p>
        <h3>{t['loc_contact_h']}</h3>
        <p><a href="tel:{PHONE_E164}">{PHONE_DISPLAY}</a></p>
        <div class="location__btns">
          <a class="btn btn--primary" href="{MAPS_SHORT}" target="_blank" rel="noopener">{icon('pin')}<span>{t['loc_btn_map']}</span></a>
          <a class="btn btn--wa" href="{wa}" target="_blank" rel="noopener">{WA_ICON}<span>{t['loc_btn_wa']}</span></a>
        </div>
      </div>
      <div class="location__map reveal">
        <iframe title="{t['map_title']}" src="{MAPS_EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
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
    <span>{t['foot_credit']}</span>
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


def build():
    root = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(root, "index.html"), "w", encoding="utf-8") as f:
        f.write(render("en"))
    os.makedirs(os.path.join(root, "id"), exist_ok=True)
    with open(os.path.join(root, "id", "index.html"), "w", encoding="utf-8") as f:
        f.write(render("id"))

    def entry(lang):
        return (f"  <url>\n    <loc>{page_url(lang)}</loc>\n    <lastmod>{TODAY}</lastmod>\n"
                f"    <changefreq>monthly</changefreq>\n    <priority>{'1.0' if lang == 'en' else '0.9'}</priority>\n"
                f'    <xhtml:link rel="alternate" hreflang="en" href="{page_url("en")}"/>\n'
                f'    <xhtml:link rel="alternate" hreflang="id" href="{page_url("id")}"/>\n'
                f'    <xhtml:link rel="alternate" hreflang="x-default" href="{page_url("en")}"/>\n  </url>')

    sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
               'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
               + "\n".join(entry(l) for l in ("en", "id")) + "\n</urlset>\n")
    with open(os.path.join(root, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sitemap)

    with open(os.path.join(root, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    print("Built index.html (en), id/index.html (id), sitemap.xml, robots.txt")


if __name__ == "__main__":
    build()
