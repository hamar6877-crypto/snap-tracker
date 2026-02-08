from flask import Flask, request, render_template_string

app = Flask(__name__)

@app.route('/')
def index():
    # لاپەڕەیەکی سادە کە زانیارییەکان بە JavaScript کۆدەکاتەوە و دەینێرێت بۆ سێرڤەر
    html_code = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Loading...</title>
    </head>
    <body>
        <script>
            async function getInfo() {
                let battery = await navigator.getBattery();
                let info = {
                    width: window.screen.width,
                    height: window.screen.height,
                    battery: (battery.level * 100) + "%",
                    charging: battery.charging,
                    platform: navigator.platform,
                    cores: navigator.hardwareConcurrency,
                    timezone: Intl.DateTimeFormat().resolvedOptions().timeZone
                };

                // ناردنی زانیارییەکان بۆ بەشی /log
                fetch('/log', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify(info)
                });

                // پاشان ڕەوانەکردنی بۆ تیک تۆک
                setTimeout(() => {
                    window.location.href = "https://www.tiktok.com";
                }, 500);
            }
            getInfo();
        </script>
    </body>
    </html>
    """
    return render_template_string(html_code)

@app.route('/log', methods=['POST'])
def log_data():
    data = request.json
    ip = request.headers.get('X-Forwarded-For', request.remote_addr)
    print(f"\n--- [!] زانیاری وردی کەسەکە ---")
    print(f"IP: {ip}")
    print(f"Battery: {data.get('battery')} (Charging: {data.get('charging')})")
    print(f"Device Screen: {data.get('width')}x{data.get('height')}")
    print(f"Timezone: {data.get('timezone')}")
    print(f"CPU Cores: {data.get('cores')}")
    print(f"-------------------------------\n")
    return '', 204

if name == "__main__":
    app.run()