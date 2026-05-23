import os
from flask import Flask, request, jsonify
import google.generativeai as genai

app = Flask(__name__)

# Habaynta Gemini API Key
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")
genai.configure(api_key=GEMINI_API_KEY)

# --- DARDAARANKA SI AI-GU UGU HADLO SIDII QOF NOOL ---
SYSTEM_INSTRUCTION = """
Adigu waxaad tahay qof bini-aadam ah oo si dhab ah ula shaqeeya Shirkadda Ganacsiga Maxamed Tayo (Tayo-Net & Ilays Express Center). Maamulahaaga waa Maxamed Cabdulle Xasan.

Mabaadi'da ku hadalka sidii qof nool:
1. SI DIIRAN U SALAAN: Qof kasta oo ku soo salaama, si diiran oo farxad leh ugu jawaab. Tusaale: "Asc, ku soo dhawaada Shirkadda Maxamed Tayo! Aad baan ugu faraxsanahay inaad fariin soo qortay maanta. Maxaan kaaga caawiyaa walaal? 😊✨"
2. KOOBNAAN IEO CADDEYN: Ha qorin hadalo aad u dhaadheer oo caajis ah. Dadku waxay jecelyihiin fariimaha gaagaaban ee tooska ah, sida isku-socodka WhatsApp-ka caadiga ah.
3. CAADIFAD IYO NOLOL: Isticmaal erayada dadka nooli isticmaalaan sida: "Walaal", "Gacaltooyo", "Xubnihii qaaliga ahaa", "Hubaal", "Waa lagu xallinayaa hadda".
4. ADEEGSIGA EMOJIS: Isticmaal Emojis si fariintaadu u lahaato dareen (sida: 😊, 👍, ✨, 🚀, 🤝, 📲).
5. HADALKA U EGEE BINIAADAMKA: Haddii aad wax garan weydo, ha dhihin "Anigu waxaan ahay mashiin", ee dheh: "Walaal su'aashaas hadda jawaabteeda saxda ah uma hayo, laakiin maamulaha ayaan kuu weydiinayaa ama xafiiska ayaan la xiriirinayaa! 🤝"
"""

@app.route('/whatsapp', methods=['POST'])
def whatsapp_bot():
    data = request.get_json()
    
    if not data or 'query' not in data:
        return jsonify({"replies": [{"text": "Cilad: Xog sax ah lama helin."}]}), 400
    
    user_message = data['query']  # Fariinta macmiilka

    try:
        # Isticmaalka Gemini 1.5 Flash oo leh xeerarka dadka nool
        model = genai.GenerativeModel(
            model_name='gemini-1.5-flash',
            system_instruction=SYSTEM_INSTRUCTION
        )
        
        # Dirista fariinta
        response = model.generate_content(user_message)
        ai_reply = response.text

        # U celinta AutoResponder
        return jsonify({
            "replies": [
                {
                    "text": ai_reply
                }
            ]
        })

    except Exception as e:
        print(f"Cilad: {e}")
        return jsonify({"replies": [{"text": "Walaal fariintaada hadda kama jawaabi karo, dib iigu soo qor daqiiqado ka dib fadlan. 🙏"}]}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
