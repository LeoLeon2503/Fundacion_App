import streamlit as st
import pandas as pd
import numpy as np

# Configuración de la página
# Decidi usar layout 'wide' para que el dashboard ocupe toda la pantalla y se vea mas profesional
st.set_page_config(page_title="Fundación Ayuda Mutua", layout="wide")

# --- ESTILOS CSS ---
# Aqui estoy inyectando CSS para forzar los colores de la fundación.
# Elegi el azul (#0F52BA) porque transmite confianza y seriedad para los donantes.
st.markdown("""
    <style>
    .main {
        background-color: #FFFFFF;
    }
    h1, h2, h3 {
        color: #0F52BA; 
    }
    /* Puse el boton verde para que resalte la accion de guardar */
    .stButton>button {
        background-color: #2E8B57;
        color: white;
        border-radius: 8px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- MENÚ LATERAL ---
# Use un sidebar para que la navegacion sea facil y no estorbe en la pantalla principal
# CORRECCION: Uso una URL directa para no depender de archivos locales en la nube
st.sidebar.image("https://cdn-icons-png.flaticon.com/512/2913/2913520.png", width=100)
st.sidebar.title("Menú Principal")
st.sidebar.info("Panel de Control v1.0")
# Aveses el usuario se pierde, asi que puse opciones claras
opcion = st.sidebar.radio("Navegar a:", ["Inicio", "Registrar Donativo", "Reportes Financieros"])

# --- SECCIÓN 1: PANTALLA DE INICIO ---
if opcion == "Inicio":
    st.title("🏛️ Sistema de Gestión 'Ayuda Mutua'")
    st.markdown("### Bienvenido al Sistema.")
    
    # Explicacion breve para que el voluntario sepa que hacer
    st.info("Desde aquí puedes gestionar los eventos y controlar los ingresos de la fundación.")
    
    col1, col2 = st.columns(2)
    with col1:
        # Imagen representativa de eventos (URL Web)
        st.image("https://images.unsplash.com/photo-1593113598332-cd288d649433?ixlib=rb-1.2.1&auto=format&fit=crop&w=1350&q=80")
    with col2:
        st.write("#### 🔔 Estado Actual")
        st.warning("⚠️ Recordatorio: Revisar el stock de alimentos.")
        st.success("✅ La base de datos esta conectada y funcionando.")

# --- SECCIÓN 2: COMPONENTES (Formulario) ---
elif opcion == "Registrar Donativo":
    st.title("📝 Registro de Donativo")
    st.write("Diligencia los datos del donante. Todos los campos son obligatorios para la transparencia.")
    
    # Uso un form para que la pagina no se recarge cada vez que escribo una letra
    with st.form("form_donativo"):
        c1, c2 = st.columns(2)
        with c1:
            nombre = st.text_input("Nombre del Donante")
            email = st.text_input("Correo de Contacto")
        with c2:
            monto = st.number_input("Monto ($ MXN)", min_value=0.0)
            programa = st.selectbox("Asignar a:", ["Lectura", "Alimentos", "Salud", "General"])
        
        obs = st.text_area("Notas Adicionales")
        
        # Boton de envio
        boton_guardar = st.form_submit_button("Guardar Registro")
        
        if boton_guardar:
            # Aqui simulo que se guarda en la BD, despues conectare el SQL real
            st.success(f"¡Listo! Se registro el donativo de ${monto} para el programa {programa}.")
            st.balloons()

# --- SECCIÓN 3: FUNCIONES (Dashboard) ---
elif opcion == "Reportes Financieros":
    st.title("📊 Reporte de Transparencia")
    
    # Metricas clave (KPIs) para que el director vea rapido los numeros
    k1, k2, k3 = st.columns(3)
    k1.metric("Recaudado este Mes", "$45,200", "+12%")
    k2.metric("Meta Mensual", "$50,000", "-$4,800")
    k3.metric("Nuevos Donantes", "15", "+2")
    
    st.markdown("---")
    
    # Graficas generadas con datos aleatorios para probar el diseño
    c_graf1, c_graf2 = st.columns(2)
    
    with c_graf1:
        st.subheader("Distribución por Programa")
        datos_barras = pd.DataFrame({
            'Programa': ["Lectura", "Alimentos", "Salud"],
            'Fondos': [12000, 25000, 8200]
        })
        st.bar_chart(datos_barras, x="Programa", y="Fondos")
        
    with c_graf2:
        st.subheader("Historial de Ingresos")
        # Genero datos random para simular la tendencia
        datos_linea = pd.DataFrame(
            np.random.randn(10, 2) + [20, 20],
            columns=['Ingresos', 'Gastos']
        )
        st.line_chart(datos_linea)