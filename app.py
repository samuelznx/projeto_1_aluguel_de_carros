import streamlit as st

#-------------------------------------sidebar
st.sidebar.image("logo.png")
st.sidebar.title("rota  car - aluguel de carros")

carros = ["porsche","chevette","opala","bmw"]

carro=st.sidebar.selectbox("escolha o seu carro:",carros)

#-------------------------------------body
st.title("rota  car - aluguel de carros")

st.image(f"{carro}.png")
st.write(f"voce escolheu o {carro}")

if carro =="porsche":
    diaria =600

elif carro == "chevette":
    diaria =450

elif carro == "opala":
    diaria =500

elif carro == "bmw":
    diaria =900

dias = st.text_input(f"por quantos dias voce alugou o {carro}?")
km = st.text_input(f"quantos  km voce rodou com  o {carro}?")

if st.button("calcular"):
    dias =  float(dias)
    km = float(km)

    total = (diaria * dias) + (km*0.15)

    st.warning(f"voce alugou o {carro} por {dias} dias  e rodou {km}km. o total  a pagar e r${total}.")
