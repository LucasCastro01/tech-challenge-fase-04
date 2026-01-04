from flask import Flask, request, jsonify
from pydantic import BaseModel, ValidationError
import joblib


app = Flask(__name__)

@app.route("/predict",methods=["POST"])
def predict():
    try:
        modelo = joblib.load('modelo_obesidade.pkl')
    except Exception as e:
        return jsonify({"error": f"Erro ao carregar modelo: {str(e)}"}), 500
    
    try:
        dados = request.get_json()
        import pandas as pd
        dados_entrada = pd.DataFrame([dados])
        
        resultado_numerico = modelo.predict(dados_entrada)[0]
        mapa_resultado = {
            0: 'Peso Insuficiente ⚠️',
            1: 'Peso Normal ✅',
            2: 'Sobrepeso Nível I ⚠️',
            3: 'Sobrepeso Nível II ⚠️',
            4: 'Obesidade Tipo I 🚨',
            5: 'Obesidade Tipo II 🚨',
            6: 'Obesidade Tipo III 🚨🚨'
        }
        resultado_final = mapa_resultado.get(resultado_numerico, "Erro na classificação.")
        
        return jsonify({"resultado": resultado_final}), 200
    except Exception as e:
        return jsonify({"error": f"Erro na previsão: {str(e)}"}), 400



if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)