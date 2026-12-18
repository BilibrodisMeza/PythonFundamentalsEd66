import streamlit as st 

st.title("Especialización en Python for Analytics")
st.sidebar.title("Parámetros")
st.write("Elaborado por: Yosselyn Meza")

modulo = st.selectbox("Seleccione un un modulo",["Listas","Arreglos","Funciones","Poo"])

if modulo == "Listas":
  st.write("Te encuentras en el modulo de Listas")
elif modulo == "Arreglos":
  st.write("Te encuentras en el modulo de Arreglos")
elif modulo == "Funciones":
  st.write("Te encuentras en el modulo de Funciones")
else:
  st.write("Te encuentras en el modulo de POO")
