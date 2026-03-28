from flask import Flask, render_template_string, request

app = Flask(__name__)

# --- DATA ---
sweets_menu = [
    {"name": "Gulab Jamun", "price": 400, "image": "https://images.unsplash.com/photo-1589119908995-c6837fa14848?w=500"},
    {"name": "Kaju Katli", "price": 900, "image": "https://images.unsplash.com/photo-1605197509437-09d288739424?w=500"},
    {"name": "Motichoor Laddu", "price": 500, "image": "https://images.unsplash.com/photo-1626132647523-66f5bf380027?w=500"},
    {"name": "Rasgulla", "price": 350, "image": "https://images.unsplash.com/photo-1593708602862-cf459493e735?w=500"},
    {"name": "Milk Cake", "price": 600, "image": "https://images.unsplash.com/photo-1528975604071-b4dc52a2d18c?w=500"},
    {"name": "Jalebi", "price": 300, "image": "https://images.unsplash.com/photo-1625938146369-adc83368bda7?w=500"}
]

# --- DARK NEON BASE TEMPLATE ---
BASE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Gopal Sweets | Dark Neon</title>
    <style>
        :root { 
            --neon-blue: #00f2ff;
            --neon-pink: #ff00ff;
            --neon-green: #39ff14;
            --bg-black: #0a0a0a;
            --card-bg: #151515;
            --text-main: #ffffff;
        }
        
        body { 
            font-family: 'Segoe UI', Roboto, sans-serif; 
            margin: 0; 
            background: var(--bg-black); 
            color: var(--text-main); 
            line-height: 1.6;
        }
        
        /* Navigation */
        nav { 
            background: rgba(10, 10, 10, 0.9); 
            backdrop-filter: blur(10px);
            padding: 15px 5%; 
            display: flex; 
            justify-content: space-between; 
            align-items: center; 
            border-bottom: 2px solid var(--neon-blue); 
            position: sticky; 
            top: 0; 
            z-index: 1000;
            box-shadow: 0 0 20px rgba(0, 242, 255, 0.2);
        }
        .logo { 
            font-size: clamp(1.2rem, 5vw, 1.6rem); 
            font-weight: 900; 
            color: var(--text-main); 
            letter-spacing: 1px;
            text-shadow: 0 0 10px var(--neon-blue);
        }
        .nav-links { display: flex; gap: 15px; }
        nav a { 
            text-decoration: none; 
            color: var(--text-main); 
            font-weight: 600; 
            transition: 0.3s; 
            text-transform: uppercase; 
            font-size: 0.75rem; 
            letter-spacing: 1px;
        }
        nav a:hover { color: var(--neon-pink); text-shadow: 0 0 8px var(--neon-pink); }

        /* Hero Section */
        .hero { 
            height: 60vh; 
            min-height: 400px;
            background: linear-gradient(rgba(0,0,0,0.85), rgba(0,0,0,0.85)), url('https://images.unsplash.com/photo-1505253149613-112d21d9f6a9?w=1200'); 
            background-size: cover; 
            background-position: center;
            display: flex; 
            flex-direction: column; 
            justify-content: center; 
            align-items: center; 
            text-align: center; 
            border-bottom: 2px solid var(--neon-pink);
            padding: 0 20px;
        }
        .hero h1 { 
            font-size: clamp(2.5rem, 10vw, 4.5rem); 
            margin: 0; 
            color: var(--text-main); 
            text-shadow: 0 0 15px var(--neon-pink), 0 0 30px var(--neon-pink);
            text-transform: uppercase;
            line-height: 1.1;
        }
        .hero p { 
            font-size: clamp(1rem, 4vw, 1.4rem); 
            margin: 20px 0; 
            color: var(--neon-blue); 
            font-weight: bold; 
            text-shadow: 0 0 5px rgba(0, 242, 255, 0.5);
        }

        /* General Layout */
        .container { padding: 40px 5%; max-width: 1200px; margin: auto; }
        .section-title { 
            text-align: center; 
            font-size: clamp(1.8rem, 6vw, 2.8rem); 
            margin-bottom: 40px; 
            color: var(--text-main);
            text-shadow: 0 0 10px var(--neon-green); 
            text-transform: uppercase;
        }

        /* Menu Grid */
        .grid { 
            display: grid; 
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); 
            gap: 30px; 
        }
        .card { 
            background: var(--card-bg); 
            border-radius: 12px; 
            overflow: hidden; 
            border: 1px solid #333; 
            transition: 0.3s;
            height: 100%;
            display: flex;
            flex-direction: column;
        }
        .card:hover { 
            transform: translateY(-8px); 
            border-color: var(--neon-blue); 
            box-shadow: 0 0 25px rgba(0, 242, 255, 0.3); 
        }
        .card img { width: 100%; height: 220px; object-fit: cover; opacity: 0.7; transition: 0.4s; }
        .card:hover img { opacity: 1; filter: saturate(1.3); }
        .card-body { padding: 25px; text-align: center; flex-grow: 1; }
        .price { 
            font-size: 1.4rem; 
            font-weight: 900; 
            color: var(--neon-green); 
            margin: 10px 0; 
            text-shadow: 0 0 8px rgba(57, 255, 20, 0.4); 
        }

        /* Form Styling */
        .form-container { 
            background: var(--card-bg); 
            padding: 30px 20px; 
            border-radius: 15px; 
            border: 2px solid var(--neon-blue); 
            box-shadow: 0 0 30px rgba(0, 242, 255, 0.1);
            max-width: 600px; 
            margin: auto; 
        }
        label { color: var(--neon-blue); font-weight: bold; font-size: 0.75rem; letter-spacing: 1.5px; text-transform: uppercase; }
        input, select, textarea { 
            width: 100%; 
            padding: 14px; 
            margin: 8px 0 20px; 
            border: 1px solid #444; 
            border-radius: 8px; 
            box-sizing: border-box; 
            font-size: 1rem; 
            background: #1a1a1a; 
            color: white; 
            transition: 0.3s;
        }
        input:focus, textarea:focus { border-color: var(--neon-pink); outline: none; box-shadow: 0 0 12px var(--neon-pink); }
        
        .btn { 
            background: transparent; 
            color: var(--text-main); 
            padding: 14px 30px; 
            border-radius: 4px; 
            text-decoration: none; 
            font-weight: bold; 
            border: 2px solid var(--neon-pink); 
            cursor: pointer; 
            display: inline-block; 
            transition: 0.3s; 
            font-size: 0.9rem; 
            text-transform: uppercase;
            box-shadow: 0 0 10px var(--neon-pink);
            text-align: center;
        }
        .btn:hover { background: var(--neon-pink); color: black; box-shadow: 0 0 25px var(--neon-pink); transform: scale(1.02); }

        /* Responsive Fixes */
        @media (max-width: 600px) {
            nav { flex-direction: column; gap: 10px; padding: 15px 20px; }
            .nav-links { gap: 12px; }
            .hero { height: 50vh; }
            .container { padding: 30px 15px; }
        }

        footer { 
            background: #000; 
            color: #555; 
            text-align: center; 
            padding: 40px 20px; 
            margin-top: 60px; 
            border-top: 1px solid var(--neon-blue);
            font-size: 0.8rem;
            letter-spacing: 1px;
        }
    </style>
</head>
<body>

<nav>
    <div class="logo">GOPAL SWEETS</div>
    <div class="nav-links">
        <a href="/">Home</a>
        <a href="/menu">Menu</a>
        <a href="/order">Order</a>
    </div>
</nav>

{{ content | safe }}

<footer>
    <p>&copy; 2026 GOPAL SWEETS MOHALI // PROTOCOL NEON-X</p>
</footer>

</body>
</html>
"""

@app.route('/')
def home():
    content = """
    <div class="hero">
        <h1>Pure Desi Ghee</h1>
        <p>TRADITION REWIRED FOR THE FUTURE</p>
        <a href="/menu" class="btn">Enter The Menu</a>
    </div>
    
    <div class="container">
        <h2 class="section-title">The Neon Standard</h2>
        <div class="grid">
            <div class="card" style="padding: 30px; text-align: center;">
                <h3 style="color:var(--neon-pink); margin-top:0;">Premium Quality</h3>
                <p style="color:#888; font-size: 0.9rem;">Only the highest grade cashews and saffron, handled with digital precision.</p>
            </div>
            <div class="card" style="padding: 30px; text-align: center;">
                <h3 style="color:var(--neon-blue); margin-top:0;">Fresh Daily</h3>
                <p style="color:#888; font-size: 0.9rem;">Prepared at dawn, delivered by dusk. Zero lag in freshness.</p>
            </div>
            <div class="card" style="padding: 30px; text-align: center;">
                <h3 style="color:var(--neon-green); margin-top:0;">Iconic Taste</h3>
                <p style="color:#888; font-size: 0.9rem;">The legendary Mohali flavor that synchronizes every celebration.</p>
            </div>
        </div>
    </div>
    """
    return render_template_string(BASE, content=content)

@app.route('/menu')
def menu():
    items_html = ""
    for item in sweets_menu:
        items_html += f"""
        <div class="card">
            <img src="{item['image']}" alt="{item['name']}">
            <div class="card-body">
                <h3 style="margin:0; text-transform:uppercase; letter-spacing:1px;">{item['name']}</h3>
                <p class="price">₹{item['price']} / kg</p>
                <a href="/order?item={item['name']}" class="btn" style="padding: 10px 20px; font-size:0.75rem;">Order Now</a>
            </div>
        </div>
        """
    content = f'<div class="container"><h1 class="section-title">Signature Collection</h1><div class="grid">{items_html}</div></div>'
    return render_template_string(BASE, content=content)

@app.route('/order')
def order():
    selected = request.args.get("item", "")
    options = "".join([f'<option {"selected" if i["name"]==selected else ""} value="{i["name"]}">{i["name"]}</option>' for i in sweets_menu])

    content = f"""
    <div class="container">
        <div class="form-container">
            <h1 style="text-align:center; margin-top:0; color:var(--text-main); text-shadow: 0 0 10px var(--neon-blue); font-size: 1.6rem;">Place Your Order</h1>
            <p style="text-align:center; color: #666; margin-bottom:30px; font-size: 0.85rem;">Transmission will open your email client</p>
            <form id="orderForm">
                <label>Full Name</label>
                <input name="name" placeholder="OPERATOR NAME" required>
                
                <label>Phone Number</label>
                <input name="phone" id="phone" type="tel" placeholder="10-DIGIT MOBILE" required>
                
                <label>Select Sweet</label>
                <select name="sweet">{options}</select>
                
                <label>Quantity (kg)</label>
                <input type="number" name="qty" value="1" min="1">
                
                <label>Delivery Address</label>
                <textarea name="address" placeholder="DESTINATION COORDINATES..." required rows="3"></textarea>

                <button type="submit" class="btn" style="width:100%; margin-top: 10px;">Transmit Order</button>
            </form>
        </div>
    </div>

    <script>
    document.getElementById("orderForm").addEventListener("submit", function(e) {{
        e.preventDefault();

        let name = this.name.value;
        let phone = this.phone.value;
        let address = this.address.value;
        let sweet = this.sweet.value;
        let qty = this.qty.value;

        if(phone.length < 10){{
            alert("Protocol Error: Valid 10-digit phone number required.");
            return;
        }}

        let subject = "NEON-X ORDER: " + sweet + " 🍬";
        let body = `ORDER UPLOAD INITIATED\\n` +
                   `---------------------------\\n` +
                   `User: ${{name}}\\n` +
                   `Contact: ${{phone}}\\n` +
                   `Loc: ${{address}}\\n\\n` +
                   `PAYLOAD SUMMARY\\n` +
                   `---------------------------\\n` +
                   `Item: ${{sweet}}\\n` +
                   `Qty: ${{qty}} kg`;

        window.location.href = `mailto:aayushmadaan51@gmail.com?subject=${{encodeURIComponent(subject)}}&body=${{encodeURIComponent(body)}}`;
    }});
    </script>
    """
    return render_template_string(BASE, content=content)

if __name__ == "__main__":
    import os
    # Railway provides a PORT environment variable
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)