import streamlit as st
import pandas as pd
import requests

st.set_page_config(page_title="Preditor de Obesidade", layout="centered")

st.title("⚖️ Preditor de Nível de Obesidade")
st.write("Preencha os dados abaixo para que a IA analise o perfil de saúde.")


with st.form("formulario_saude"):
    
    st.subheader("👤 Dados Pessoais")
    col1, col2 = st.columns(2)
    
    with col1:
        genero = st.selectbox("Gênero", ["Feminino", "Masculino"])
        idade = st.number_input("Idade", min_value=10, max_value=100, value=25)
        familia = st.radio("Histórico Familiar de Obesidade?", ["Não", "Sim"])
    
    with col2:
        altura = st.number_input("Altura (m)", min_value=1.0, max_value=2.5, value=1.70)
        peso = st.number_input("Peso (kg)", min_value=30.0, max_value=200.0, value=70.0)
        fuma = st.radio("Fuma?", ["Não", "Sim"])

    st.subheader("🍎 Hábitos Alimentares")
    col3, col4 = st.columns(2)
    
    with col3:
        favc = st.radio("Consome alta caloria frequentemente?", ["Não", "Sim"])
        fcvc = st.slider("Frequência de Vegetais (1=Pouco, 3=Muito)", 1, 3, 2)
        ncp = st.slider("Número de Refeições Principais", 1, 4, 3)
        caec = st.selectbox("Come entre refeições?", ["Não", "Às vezes", "Frequentemente", "Sempre"])

    with col4:
        ch2o = st.slider("Consumo de Água (1=Pouco, 3=Muito)", 1, 3, 2)
        calc = st.selectbox("Consome Álcool?", ["Não", "Às vezes", "Frequentemente", "Sempre"])
        scc = st.radio("Monitora calorias ingeridas?", ["Não", "Sim"])

    st.subheader("🏃 Atividade e Rotina")
    faf = st.slider("Frequência de Atividade Física (0=Nada, 3=Alta)", 0, 3, 1)
    tue = st.slider("Tempo em Dispositivos Eletrônicos (0=Baixo, 2=Alto)", 0, 2, 1)
    transporte = st.selectbox("Principal Meio de Transporte", 
                              ["Automóvel", "Moto", "Bicicleta", "Transporte Público", "A pé"])

    botao_enviar = st.form_submit_button("Calcular Previsão")

if botao_enviar:
    dict_binario = {"Não": 0, "Sim": 1, "Feminino": 0, "Masculino": 1}
    dict_frequencia = {"Não": 0, "Às vezes": 1, "Frequentemente": 2, "Sempre": 3} 
    mtrans_auto = 1 if transporte == "Automóvel" else 0
    mtrans_bike = 1 if transporte == "Bicicleta" else 0
    mtrans_moto = 1 if transporte == "Moto" else 0
    mtrans_pub  = 1 if transporte == "Transporte Público" else 0
    mtrans_walk = 1 if transporte == "A pé" else 0

    dados_entrada = pd.DataFrame({
        'Gender': [dict_binario[genero]],
        'Age': [idade],
        'Height': [altura],
        'Weight': [peso],
        'family_history': [dict_binario[familia]],
        'FAVC': [dict_binario[favc]],
        'FCVC': [fcvc],
        'NCP': [ncp],
        'CAEC': [dict_frequencia[caec]],
        'SMOKE': [dict_binario[fuma]],
        'CH2O': [ch2o],
        'SCC': [dict_binario[scc]],
        'FAF': [faf],
        'TUE': [tue],
        'CALC': [dict_frequencia[calc]],
        'MTRANS_Automobile': [mtrans_auto],
        'MTRANS_Bike': [mtrans_bike],
        'MTRANS_Motorbike': [mtrans_moto],
        'MTRANS_Public_Transportation': [mtrans_pub],
        'MTRANS_Walking': [mtrans_walk]
    })

    try:
        dados_json = dados_entrada.to_dict('records')[0]
        api_url = "http://localhost:5000/predict"

        with st.spinner("🔄 Analisando seu perfil de saúde..."):
            r = requests.post(api_url, json=dados_json, timeout=5)
        
        if r.status_code == 200:
            resposta = r.json()
            resultado_texto = resposta.get('resultado', 'Erro ao obter resultado')
            st.success(f"Resultado da Análise: **{resultado_texto}**")
        else:
            erro = r.json().get('error', 'Erro desconhecido')
            st.error(f"Erro ao processar: {erro}")
            
    except requests.exceptions.ConnectionError:
        st.error("❌ Não foi possível conectar à API. Verifique se a API está rodando.")
    except requests.exceptions.Timeout:
        st.error("⏱️ Tempo limite excedido ao tentar conectar à API.")
    except Exception as e:
        st.error(f"Erro ao realizar a previsão: {e}")