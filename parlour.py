import streamlit as st
from pathlib import Path
from urllib.parse import quote

# ==========================================================
# SHEENA BEAUTY PARLOUR | Luxury Landing Page
# Keep this file (parlour.py) beside the "images" folder.
# Run: streamlit run parlour.py
# ==========================================================

st.set_page_config(
    page_title="Sheena Beauty Parlour",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed",
)

PHONE = "8465866134"
WHATSAPP = "918465866134"
BASE_DIR = Path(__file__).resolve().parent
IMAGE_DIR = BASE_DIR / "images"

def img(name: str) -> str:
    candidates = [
        IMAGE_DIR / name,
        BASE_DIR / name
    ]

    for path in candidates:
        if path.is_file():
            return str(path)

    st.error(f"Image not found: {name}")
    return None


    """Return the local image path and fail clearly if an asset is missing."""
    path = IMAGE_DIR / name
    if not path.exists():
        st.warning(f"Image file not found: images/{name}")
        return ""
    return str(path)

def wa_link(message: str) -> str:
    return f"https://wa.me/{WHATSAPP}?text={quote(message)}"

# -------------------------- DESIGN --------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600;700&family=DM+Sans:wght@400;500;600;700&display=swap');

:root {
  --wine: #32121f;
  --wine2: #5a2638;
  --gold: #d9b875;
  --cream: #fff8f2;
  --ink: #3e2930;
  --muted: #806e70;
}
.stApp {
  background: linear-gradient(180deg, #fffaf6 0%, #f7eae2 52%, #fffaf6 100%);
  color: var(--ink);
  font-family: 'DM Sans', sans-serif;
}
#MainMenu, footer, header {visibility: hidden;}
.block-container {max-width: 1380px; padding-top: 1.1rem; padding-bottom: 3rem;}
h1,h2,h3 {font-family: 'Cormorant Garamond', serif !important;}
.brand {
  text-align:center; padding:22px 12px 20px; border-radius:18px;
  background:linear-gradient(115deg,#210b16,#60283a,#250e19);
  border:1px solid var(--gold); box-shadow:0 14px 38px #32121f25;
}
.brand-kicker {font-size:10px; letter-spacing:4px; color:#ead19e; text-transform:uppercase;}
.brand-title {
  color:#f2d9a7; font-family:'Cormorant Garamond',serif;
  font-size:clamp(52px,7vw,82px); font-weight:600; letter-spacing:8px; line-height:1;
  text-shadow:0 3px 18px #e1bd7650;
}
.brand-sub {color:#fff7ee; font-family:'Cormorant Garamond',serif; font-size:25px; font-style:italic;}
.brand-rule {height:1px; width:190px; margin:12px auto; background:linear-gradient(90deg,transparent,#d9b875,transparent);}
.navline {
  text-align:center; padding:12px 4px; margin:12px 0 22px;
  color:#704b50; font-size:10px; letter-spacing:2px; text-transform:uppercase;
  border-top:1px solid #ddc6a6; border-bottom:1px solid #ddc6a6;
}
.hero-wrap {
  background:linear-gradient(120deg,#2b101d,#633044);
  border:1px solid #d4b16d; border-radius:20px; padding:30px;
  box-shadow:0 18px 42px #32121f20;
}
.hero-title {font-family:'Cormorant Garamond',serif; color:#f2d7a2; font-size:clamp(45px,6vw,72px); line-height:.95; margin:10px 0;}
.hero-copy {color:#fff4ec; font-size:14px; line-height:1.9;}
.hero-note {color:#e9c98d; font-size:10px; letter-spacing:3px; text-transform:uppercase;}
.section-head {text-align:center; padding:42px 0 18px;}
.section-kicker {font-size:9px; color:#a47b5a; letter-spacing:4px; text-transform:uppercase;}
.section-head h2 {font-size:clamp(36px,4vw,50px); color:#542638; margin:5px 0;}
.section-head p {font-size:12px; color:var(--muted); line-height:1.8;}
.service-card {
  background:#fffdfb; border:1px solid #ead8cb; border-radius:15px;
  padding:10px 10px 15px; margin-bottom:18px;
  box-shadow:0 9px 24px #48232d12; height:100%;
}
.service-card h3 {font-size:25px; color:#552638; margin:10px 5px 3px;}
.service-card p {font-size:11px; color:#806f6d; line-height:1.65; margin:0 5px;}
.tag {font-size:8px; letter-spacing:2px; color:#a47b48; text-transform:uppercase; margin:9px 5px 0;}
.facial-card {
  background:#fffdfb; border:1px solid #ead8cb; border-radius:14px;
  padding:9px 9px 14px; text-align:center; box-shadow:0 8px 22px #48232d10;
}
.facial-card h3 {font-size:25px; color:#552638; margin:9px 0 2px;}
.facial-card p {font-size:10px; color:#806f6d; margin:0;}
.bridal-panel {
  background:linear-gradient(130deg,#2c101c,#602b3b); border:1px solid #d4b16d;
  border-radius:18px; padding:24px; color:#fff7ef; height:100%;
}
.bridal-panel h2 {color:#f0d49c; font-size:39px; margin:4px 0 12px;}
.bridal-panel p {font-size:12px; line-height:2;}
.booking-intro {
  background:linear-gradient(120deg,#2b101d,#633044); border:1px solid #d4b16d;
  border-radius:17px; text-align:center; padding:24px; color:#fff5ec;
}
.booking-intro h2 {font-size:42px; color:#f1d7a5; margin:0;}
.booking-intro p {font-size:12px; line-height:1.7;}
div[data-testid="stForm"] {
  background:#fffdfb; border:1px solid #ead8cb; border-radius:16px; padding:22px;
}
.stFormSubmitButton button {
  background:#552638 !important; color:white !important; border:0 !important;
  border-radius:7px !important; font-weight:700 !important; min-height:48px;
}
.contact-panel {
  background:linear-gradient(120deg,#210b16,#60283a,#210b16);
  border:1px solid #d4b16d; border-radius:18px; padding:30px 15px;
  text-align:center; color:white;
}
.contact-panel h2 {font-size:42px; color:#f1d7a5; margin:5px;}
.contact-number {font-size:25px; letter-spacing:3px; color:white; font-weight:600;}
.footer {text-align:center; padding:25px 0 5px; color:#927d76; font-size:9px; letter-spacing:1.5px; line-height:2;}
div[data-testid="stImage"] img {border-radius:11px; object-fit:cover;}
a {text-decoration:none;}
@media(max-width:700px) {
 .hero-wrap {padding:18px;}
 .navline {font-size:8px; letter-spacing:1px; line-height:2;}
 .brand-title {letter-spacing:4px;}
}
</style>
""", unsafe_allow_html=True)

# -------------------------- BRAND HEADER --------------------------
st.markdown("""
<div class="brand">
  <div class="brand-kicker">✦ Beauty • Elegance • Confidence ✦</div>
  <div class="brand-title">SHEENA</div>
  <div class="brand-rule"></div>
  <div class="brand-sub">Beauty Parlour</div>
  <div class="brand-kicker" style="margin-top:10px">Your Beauty, Our Passion</div>
</div>
<div class="navline">HOME　✦　SERVICES　✦　BRIDAL STUDIO　✦　GALLERY　✦　BOOK APPOINTMENT　✦　CONTACT</div>
""", unsafe_allow_html=True)

# -------------------------- HERO --------------------------
left, right = st.columns([1, 1.15], gap="large")
with left:
    st.markdown("""
    <div class="hero-wrap">
      <div class="hero-note">Beauty care & bridal artistry</div>
      <div class="hero-title">Make Time<br><i>For Yourself</i></div>
      <div class="hero-copy">
        Thoughtful beauty care, elegant hairstyles and special-occasion makeup.
        Enjoy personal attention and quality beauty services for every occasion.
      </div>
      <br>
      <a href="#booking" style="display:inline-block;background:linear-gradient(120deg,#f3dca9,#c39a5a);
      color:#30131e;padding:13px 22px;border-radius:25px;font-weight:700;font-size:11px;letter-spacing:1px;">
      ✦ BOOK YOUR APPOINTMENT</a>
    </div>
    """, unsafe_allow_html=True)
with right:
    st.image(img("facial.jpg"), use_container_width=True)

# -------------------------- SERVICES --------------------------
st.markdown("""
<div class="section-head">
  <div class="section-kicker">The Sheena beauty menu</div>
  <h2>Our Signature Services</h2>
  <p>Professional beauty care for everyday confidence and special occasions.</p>
</div>
""", unsafe_allow_html=True)

services = [
    ("Facial & Skin Care", "FACIAL", "Relaxing facial treatment and personalized skin care.", "facial.jpg"),
    ("Eyebrow Threading", "THREADING", "Careful eyebrow shaping with professional threading.", "threading.jpg"),
    ("Waxing", "WAXING", "Professional waxing care for smooth-looking skin.", "waxing.jpg"),
    ("Hair Styling", "HAIR", "Blow-dry, curls and elegant occasion hairstyles.", "hair_styling.jpg"),
    ("Hair Cut", "HAIR", "Haircut and finishing with scissors and comb.", "hair_cut.jpg"),
    ("Hair Spa", "HAIR SPA", "Relaxing hair wash and scalp-care treatment.", "hair_spa.jpg"),
    ("Bridal Makeup", "BRIDAL", "Traditional bridal makeup with jewellery and floral hair styling.", "bridal_makeup.jpg"),
    ("Eye Makeup", "MAKEUP", "Detailed eye makeup for a beautiful finished look.", "eye_makeup.jpg"),
    ("Saree Draping", "TRADITIONAL", "Neat silk saree pleats and traditional draping.", "saree_draping.jpg"),
    ("Manicure", "NAILS", "Nail shaping, hand care and polish application.", "manicure.jpg"),
    ("Pedicure", "NAILS", "Foot soak, nail care and relaxing pedicure.", "pedicure.jpg"),
    ("Nail Art", "NAIL ART", "Beautiful nail colours and detailed nail art.", "nail_art.jpg"),
]

for start in range(0, len(services), 3):
    cols = st.columns(3, gap="medium")
    for col, (title, tag, description, filename) in zip(cols, services[start:start+3]):
        with col:
            st.markdown('<div class="service-card">', unsafe_allow_html=True)
            st.image(img(filename), use_container_width=True)
            st.markdown(
                f'<div class="tag">{tag}</div><h3>{title}</h3><p>{description}</p>',
                unsafe_allow_html=True
            )
            st.markdown('</div>', unsafe_allow_html=True)

# -------------------------- FACIAL COLLECTION --------------------------
st.markdown("""
<div class="section-head">
  <div class="section-kicker">The premium skin edit</div>
  <h2>Signature Facial Collection</h2>
  <p>Choose a facial experience to discuss with our beautician.</p>
</div>
""", unsafe_allow_html=True)

facials = [
    ("Gold Facial", "gold_facial.jpg", "A glow-focused pampering facial."),
    ("Diamond Facial", "diamond_facial.jpg", "A premium facial-care experience."),
    ("Pearl Facial", "pearl_facial.jpg", "A soft, luminous-look facial ritual."),
]
cols = st.columns(3, gap="medium")
for col, (title, filename, description) in zip(cols, facials):
    with col:
        st.markdown('<div class="facial-card">', unsafe_allow_html=True)
        st.image(img(filename), use_container_width=True)
        st.markdown(f"<h3>{title}</h3><p>{description}</p>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

# -------------------------- BRIDAL STUDIO --------------------------
st.markdown("""
<div class="section-head">
  <div class="section-kicker">The bridal studio</div>
  <h2>Beautifully Ready for Your Big Day</h2>
  <p>Bridal makeup, floral hairstyle, jewellery finishing and traditional saree draping.</p>
</div>
""", unsafe_allow_html=True)

b1, b2 = st.columns([1.05, 1], gap="large")
with b1:
    st.image(img("bridal_makeup.jpg"), use_container_width=True)
with b2:
    st.markdown("""
    <div class="bridal-panel">
      <div class="section-kicker">A special day, a beautiful you</div>
      <h2>Bridal Studio</h2>
      <p>
        ✦ Bridal Makeup & Jewellery Styling<br>
        ✦ Floral Bridal Hairstyle / Poola Jada Look<br>
        ✦ Engagement Makeup<br>
        ✦ Reception Makeup<br>
        ✦ Party Makeup<br>
        ✦ Silk Saree Draping
      </p>
    </div>
    """, unsafe_allow_html=True)

# -------------------------- GALLERY --------------------------
st.markdown("""
<div class="section-head">
  <div class="section-kicker">Beauty inspiration</div>
  <h2>Bridal, Party & Traditional Gallery</h2>
  <p>Looks for weddings, celebrations and special occasions.</p>
</div>
""", unsafe_allow_html=True)

gallery = [
    ("Bridal Makeup", "bridal_makeup.jpg"),
    ("Eye Makeup", "eye_makeup.jpg"),
    ("Traditional Saree Look", "saree_draping.jpg"),
    ("Hair Styling", "hair_styling.jpg"),
]
cols = st.columns(4, gap="small")
for col, (title, filename) in zip(cols, gallery):
    with col:
        st.image(img(filename), use_container_width=True)
        st.markdown(f"<p style='text-align:center;font-family:Cormorant Garamond,serif;font-size:20px;color:#542638'>{title}</p>", unsafe_allow_html=True)

# -------------------------- BOOKING --------------------------
st.markdown('<div id="booking"></div>', unsafe_allow_html=True)
st.markdown("""
<div class="section-head">
  <div class="section-kicker">Reserve your beauty moment</div>
  <h2>Book Your Appointment</h2>
  <p>Fill in your details. WhatsApp will open with your booking request ready to send.</p>
</div>
""", unsafe_allow_html=True)

with st.form("sheena_booking_form", clear_on_submit=False):
    c1, c2 = st.columns(2)
    with c1:
        customer_name = st.text_input("Your Full Name *", placeholder="Enter your name")
    with c2:
        customer_mobile = st.text_input("Your Mobile / WhatsApp Number *", placeholder="10-digit mobile number")

    c3, c4 = st.columns(2)
    with c3:
        location = st.selectbox("Where do you need the service?", [
            "Visit Sheena Beauty Parlour",
            "Home Service (subject to availability)"
        ])
    with c4:
        service_choice = st.selectbox("Choose Service", [
            "Facial & Skin Care", "Eyebrow Threading", "Waxing",
            "Hair Styling", "Hair Cut", "Hair Spa", "Bridal Makeup",
            "Eye Makeup", "Saree Draping", "Manicure", "Pedicure",
            "Nail Art", "Gold Facial", "Diamond Facial", "Pearl Facial",
            "Bridal Makeup + Saree Draping", "Party Makeup"
        ])

    c5, c6 = st.columns(2)
    with c5:
        preferred_date = st.date_input("Preferred Date")
    with c6:
        preferred_time = st.selectbox("Preferred Time", [
            "Morning (10:00 AM – 1:00 PM)",
            "Afternoon (1:00 PM – 4:00 PM)",
            "Evening (4:00 PM – 7:00 PM)",
            "Flexible – Please confirm"
        ])

    notes = st.text_area("Home Service Address / Special Notes", placeholder="Area, landmark or special request")
    submitted = st.form_submit_button("SEND BOOKING REQUEST ON WHATSAPP", use_container_width=True)

if submitted:
    digits = "".join(ch for ch in customer_mobile if ch.isdigit())
    if not customer_name.strip() or len(digits) < 10:
        st.error("Please enter your name and a valid mobile number.")
    else:
        message = (
            "Hello Sheena Beauty Parlour! I would like to request an appointment.\\n\\n"
            f"Name: {customer_name.strip()}\\n"
            f"Customer Mobile: {customer_mobile.strip()}\\n"
            f"Service Location: {location}\\n"
            f"Service: {service_choice}\\n"
            f"Preferred Date: {preferred_date.strftime('%d-%m-%Y')}\\n"
            f"Preferred Time: {preferred_time}\\n"
            f"Address / Notes: {notes.strip() or 'Not provided'}\\n\\n"
            "Please confirm availability and pricing. Thank you."
        )
        st.success("Your booking request is ready.")
        st.link_button("OPEN WHATSAPP TO SEND BOOKING", wa_link(message), use_container_width=True)

# -------------------------- CONTACT --------------------------
st.markdown(f"""
<div class="section-head">
  <div class="section-kicker">We would love to welcome you</div>
  <h2>Contact Sheena Beauty Parlour</h2>
  <p>Call or message us for appointments and service enquiries.</p>
</div>
<div class="contact-panel">
  <div class="brand-kicker">SHEENA BEAUTY PARLOUR</div>
  <h2>Make Time for You</h2>
  <div class="contact-number">+91 {PHONE}</div>
  <p style="font-size:12px;color:#f4e8df">Beauty • Elegance • Confidence</p>
  <a href="https://wa.me/{WHATSAPP}" target="_blank"
     style="display:inline-block;background:#218653;color:white;padding:13px 22px;border-radius:25px;margin:7px;font-weight:700;font-size:11px;">
     WHATSAPP US
  </a>
  <a href="tel:+{WHATSAPP}"
     style="display:inline-block;background:linear-gradient(120deg,#f3dca9,#c39a5a);color:#30131e;padding:13px 22px;border-radius:25px;margin:7px;font-weight:700;font-size:11px;">
     CALL NOW
  </a>
</div>
<div class="footer">
  <div style="font-family:Cormorant Garamond,serif;font-size:31px;letter-spacing:5px;color:#542638">SHEENA</div>
  BEAUTY PARLOUR<br>
  © 2026 SHEENA BEAUTY PARLOUR. ALL RIGHTS RESERVED.
</div>
""", unsafe_allow_html=True)
