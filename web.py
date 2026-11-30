
from flask import Flask, render_template_string, request, url_for, Response
from markupsafe import escape

app = Flask(__name__)

# פרטי העסק
BUSINESS_NAME = "עיצובים שיפוץ ובנייה"
PHONE = "0549542130"
WHATSAPP_PHONE = "972549542130"
CITY = "ראשון לציון"

HTML = """
<!DOCTYPE html>
<html lang="he" dir="rtl">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">

    <title>{{ name }} | קבלן שיפוצים בראשון לציון</title>

    <meta name="description"
          content="{{ name }} – שיפוצים כלליים, בנייה, מטבחים,
          חדרי אמבטיה ושיפוץ דירות בראשון לציון והסביבה.">

    <meta name="robots" content="index, follow">
    <meta name="theme-color" content="#765b3d">

    <link rel="canonical" href="{{ canonical }}">
    
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>

    <link href="https://fonts.googleapis.com/css2?family=Heebo:wght@300;400;500;600;700;800&family=Assistant:wght@300;400;500;600;700;800&display=swap"
    rel="stylesheet">

    <style>
        * {
            box-sizing: border-box;
            scroll-behavior: smooth;
        }

        body {
            margin: 0;
            font-family: 'Heebo', sans-serif;
            color: #292929;
            background: #faf9f6;
        }

        header {
            background: white;
            padding: 18px 7%;
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            box-shadow: 0 2px 10px #0000000c;
        }

        header h2 {
            color: #96734c;
            margin: 0;
        }

        nav a {
            color: #333;
            text-decoration: none;
            margin: 8px;
            font-weight: bold;
        }

        nav a:hover {
            color: #96734c;
        }

        .hero {
            min-height: 550px;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            text-align: center;
            padding: 80px 20px;
            color: white;

            background:
                linear-gradient(#0008, #0008),
                url("/static/images/main.jpg")
                center/cover no-repeat;
        }

        .hero h1 {
            font-size: 45px;
            margin-bottom: 15px;
        }

        .hero p {
            font-size: 21px;
            line-height: 1.8;
            max-width: 700px;
        }

        .btn {
            display: inline-block;
            background: #96734c;
            color: white;
            padding: 15px 30px;
            border-radius: 30px;
            text-decoration: none;
            margin-top: 20px;
            border: none;
            cursor: pointer;
            font-size: 17px;
        }

        .btn:hover {
            background: #765b3d;
        }

        section {
            padding: 65px 8%;
            text-align: center;
        }

        section h2 {
            font-size: 32px;
            color: #765b3d;
            margin-bottom: 35px;
        }

        .about {
            max-width: 850px;
            margin: auto;
            font-size: 19px;
            line-height: 2;
        }

        .services {
            display: grid;
            grid-template-columns:
                repeat(auto-fit, minmax(230px, 1fr));
            gap: 22px;
        }

        .service {
            background: white;
            padding: 30px;
            border-radius: 15px;
            box-shadow: 0 3px 15px #0000000a;
        }

        .service h3 {
            color: #96734c;
        }

        .gallery {
            display: grid;
            grid-template-columns:
                repeat(auto-fit, minmax(240px, 1fr));
            gap: 20px;
        }

        .gallery img {
            width: 100%;
            height: 240px;
            object-fit: cover;
            border-radius: 14px;
            box-shadow: 0 3px 12px #00000015;
            transition: transform 0.3s;
        }

        .gallery img:hover {
            transform: scale(1.03);
        }

        .contact {
            background: #eee5d9;
        }

        input, textarea {
            display: block;
            width: 100%;
            max-width: 450px;
            margin: 12px auto;
            padding: 15px;
            border: 1px solid #ddd;
            border-radius: 8px;
            font-size: 16px;
            font-family: Arial;
        }

        textarea {
            min-height: 120px;
        }

        footer {
            background: #333;
            color: white;
            text-align: center;
            padding: 30px;
        }

        .floating-whatsapp {
            position: fixed;
            bottom: 20px;
            left: 20px;
            z-index: 1000;
            background: #25D366;
            color: white;
            text-decoration: none;
            padding: 15px 20px;
            border-radius: 40px;
            font-weight: bold;
            box-shadow: 0 3px 12px #0003;
        }

        @media(max-width: 600px) {
            header {
                flex-direction: column;
                gap: 15px;
            }

            nav {
                text-align: center;
            }

            nav a {
                display: inline-block;
                margin: 6px;
            }

            .hero {
                min-height: 430px;
            }

            .hero h1 {
                font-size: 31px;
            }

            .hero p {
                font-size: 18px;
            }

            section {
                padding: 45px 6%;
            }
        }
    </style>
</head>

<body>

<header>
    <h2>{{ name }}</h2>

    <nav>
        <a href="#home">בית</a>
        <a href="#about">אודות</a>
        <a href="#services">שירותים</a>
        <a href="#gallery">גלריית עבודות</a>
        <a href="#contact">יצירת קשר</a>
    </nav>
</header>

<div class="hero" id="home">
    <h1>{{ name }}</h1>

    <p>
        שיפוצים ובנייה ברמה גבוהה.
        מקצועיות, אמינות ויחס אישי לכל לקוח.
    </p>

    <a class="btn" href="#contact">לקבלת הצעת מחיר</a>
</div>

<section id="about">
    <h2>קצת עלינו</h2>

    <div class="about">
        <p>
            34 שנות ניסיון.<br>
            אנחנו מתמחים בעבודות שיפוץ ובנייה,
            תוך הקפדה על איכות, גימור מקצועי
            והתאמה אישית לצרכים של כל לקוח.
        </p>

        <p>
            מעניקים שירות בכל איזור המרכז.<br>
            נשמח ללוות אתכם מהתכנון ועד לתוצאה הסופית.<br>
            <br>איתור נזילות באמצעים מתקדמים וייבוש תת רצפתי במכונות ייבוש מתקדמות.
            הצעות מחיר ללא התחייבות.
        </p>
    </div>
</section>

<section id="services">
    <h2>השירותים שלנו</h2>

    <div class="services">

        <div class="service">
            <h3>שיפוצים כלליים</h3>
            <p>שיפוץ דירות ובתים מהיסוד ועד הגימור.</p>
        </div>

        <div class="service">
            <h3>עבודות גמר</h3>
            <p>ריצוף, חיפויים, גבס וצבע.</p>
        </div>

        <div class="service">
            <h3>חדרי אמבטיה</h3>
            <p>שדרוג חדרי רחצה ועיצוב מחדש.</p>
        </div>

        <div class="service">
            <h3>שיפוץ מטבחים</h3>
            <p>חידוש ושדרוג מטבחים.</p>
        </div>

    </div>
</section>

<section id="gallery">
    <h2>גלריית עבודות</h2>

    <p>הצצה לעבודות, לעיצובים ולרעיונות שלנו.</p>

    <div class="gallery">

        <img src="{{ url_for('static', filename='images/living-room.jpg') }}"
             alt="עיצוב סלון">

        <img src="{{ url_for('static', filename='images/kitchen.jpg') }}"
             alt="שיפוץ מטבח">

        <img src="{{ url_for('static', filename='images/bathroom.jpg') }}"
             alt="שיפוץ חדר אמבטיה">

        <img src="{{ url_for('static', filename='images/flooring.jpg') }}"
             alt="עבודות ריצוף">

        <img src="{{ url_for('static', filename='images/renovation.jpg') }}"
             alt="עבודות שיפוץ">

    </div>
</section>

<section class="contact" id="contact">
    <h2>בואו נדבר על השיפוץ שלכם</h2>

    <p>השאירו פרטים ונפתח עבורכם הודעת WhatsApp.</p>

    <form id="contactForm">

        <input id="customerName"
               placeholder="השם שלך"
               maxlength="80"
               required>

        <input id="customerPhone"
               type="tel"
               placeholder="מספר טלפון"
               maxlength="20"
               required>

        <textarea id="message"
                  placeholder="במה אפשר לעזור לך?"
                  maxlength="1000"></textarea>

        <button class="btn" type="submit">
            שליחת הודעה בוואטסאפ
        </button>

    </form>

    <p>
        טלפון:
        <a href="tel:{{ phone }}">{{ phone }}</a>
    </p>
</section>

<footer>
    <p>{{ name }} | {{ city }}</p>
    <p>כל הזכויות שמורות ©</p>
</footer>

<a class="floating-whatsapp"
   href="https://wa.me/{{ wa_phone }}"
   target="_blank"
   rel="noopener">
   WhatsApp
</a>

<script>
document.getElementById("contactForm")
.addEventListener("submit", function(event) {

    event.preventDefault();

    const customerName =
        document.getElementById("customerName").value.trim();

    const customerPhone =
        document.getElementById("customerPhone").value.trim();

    const message =
        document.getElementById("message").value.trim();

    if (!customerName || !customerPhone) {
        alert("נא למלא שם ומספר טלפון");
        return;
    }

    const text =
        "שלום, קוראים לי " + customerName +
        ". הטלפון שלי: " + customerPhone +
        ". " + message;

    const url =
        "https://wa.me/{{ wa_phone }}?text=" +
        encodeURIComponent(text);

    window.open(url, "_blank");

});
</script>

</body>
</html>
"""


@app.route("/")
def home():
    canonical = request.url_root.rstrip("/") + "/"

    return render_template_string(
        HTML,
        name=BUSINESS_NAME,
        phone=PHONE,
        wa_phone=WHATSAPP_PHONE,
        city=CITY,
        canonical=canonical
    )


@app.route("/robots.txt")
def robots():
    content = (
        "User-agent: *\\n"
        "Allow: /\\n"
        "Sitemap: " + request.url_root.rstrip("/") + "/sitemap.xml"
    )

    return Response(content, mimetype="text/plain")


@app.route("/sitemap.xml")
def sitemap():
    domain = escape(request.url_root.rstrip("/"))

    content = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
    <url>
        <loc>{domain}/</loc>
    </url>
</urlset>
"""

    return Response(content, mimetype="application/xml")


if __name__ == "__main__":
    app.run(debug=False)

