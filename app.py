import streamlit as st 

st.title("Especialización en Python for Analytics")
st.sidebar.title("Parámetros")
st.write("Elaborado por: Yosselyn Meza")

if modulo == "Listas":
  st.write("Te encuentras en el modulo de Listas")
  valor_incial = st.number_input("Ingresa el valor incial de tu lista", value =0)
  valor_final = st.number_input("Ingresa el valor final de tu lista", value =10)
  lista = list(range(valor_inicial, valor_final))
  st.write(lista)
  
modulo = st.selectbox("Seleccione un un modulo",["Listas","Arreglos","Funciones","Poo"])

if modulo == "Listas":
  st.write("Te encuentras en el modulo de Listas")
elif modulo == "Arreglos":
  st.write("Te encuentras en el modulo de Arreglos")
elif modulo == "Funciones":
  st.write("Te encuentras en el modulo de Funciones")
else:
  st.write("Te encuentras en el modulo de POO")


