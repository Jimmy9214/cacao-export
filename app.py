import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import os

# --- CONFIGURACIÓN GENERAL ---
st.set_page_config(
    page_title="Indusecurity S.A.S",
    layout="wide",
    page_icon="🍫"
)

# --- ESTILOS VISUALES (CSS) ---
st.markdown("""
    <style>
    .stApp { background-color: #FAFAFA; }
    
    /* 1. MENÚ SUPERIOR (TIPO BOTONES) */
    div.row-widget.stRadio > div {
        flex-direction: row;
        justify-content: center;
        gap: 10px;
        background-color: white;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0px 4px 6px rgba(0,0,0,0.05);
        width: 100%;
    }
    
   
    
    /* 2. CONTROL DE IMÁGENES */
    img {
        max-height: 700px;       /* Altura controlada para que sea banner y no gigante */
        width: 100%;             /* Ancho total */
        object-fit: cover;       /* Cubre el espacio sin estirarse */
        object-position: center;    /* <--- ¡IMPORTANTE! Alinea la foto ARRIBA (donde están las caras) */
        border-radius: 5px;
    }
            

    /* Títulos */
    h1, h2 { color: #3E2723; text-align: center; }
    h3 { color: #5D4037; }
    
    /* Botones */
    .stButton>button {
        background-color: #4E342E;
        color: white;
        border-radius: 5px;
        width: 100%;
    }
    </style>
    """, unsafe_allow_html=True)

# --- GESTIÓN DE NAVEGACIÓN ---
if 'navegacion' not in st.session_state:
    st.session_state['navegacion'] = "🏢 Nuestra Empresa"

def ir_al_cotizador():
    st.session_state['navegacion'] = "💼 Cotizador B2B"

# --- FUNCIÓN IMÁGENES ---
def cargar_imagen(nombre_archivo, url_backup):
    ruta_local = os.path.join("img", nombre_archivo)
    if os.path.exists(ruta_local):
        return ruta_local
    return url_backup

# --- DATOS PRODUCTOS ---
PRODUCTOS = {
    "Pasta/Licor de Cacao": {
        "precio_kg": 12.25, "capacidad_feli": 22500, "cajas_pallet": 45, "peso_caja": 25,
        "img_file": "pasta.png",
        "img_url": "https://images.unsplash.com/photo-1548907040-4baa42d10919?ixlib=rb-1.2.1&auto=format&fit=crop&w=800&q=80",
        "desc": "Licor puro. Base esencial para chocolates."
    },
    "Manteca de Cacao": {
        "precio_kg": 16.15, "capacidad_feli": 24840, "cajas_pallet": 54, "peso_caja": 23,
        "img_file": "manteca.png",
        "img_url": "https://joannaswiboda.com/wp-content/uploads/2019/08/cocoa-butter-chunks-w-beans.jpg",
        "desc": "Grasa natural prensada y desodorizada."
    },
    "Polvo de Cacao": {
        "precio_kg": 6.15, "capacidad_feli": 21600, "cajas_pallet": 54, "peso_caja": 20,
        "img_file": "polvo.png",
        "img_url": "https://images.unsplash.com/photo-1546548970-71785318a17b?ixlib=rb-1.2.1&auto=format&fit=crop&w=800&q=80",
        "desc": "Sólidos alcalinizados para bebidas."
    },
    "Cacao en Grano (Grado 3)": {
        "precio_kg": 9.50, "capacidad_feli": 25000, "cajas_pallet": 0, "peso_caja": 69,
        "img_file": "grano.png",
        "img_url": "https://images.unsplash.com/photo-1620189507187-1cc72a42d872?ixlib=rb-1.2.1&auto=format&fit=crop&w=800&q=80",
        "desc": "Grano fermentado seco. Origen Ecuador."
    }
}

# --- MENÚ SUPERIOR (TABS/BOTONES) ---
col_logo, col_menu = st.columns([1, 6])
with col_logo:
    st.image("https://cdn-icons-png.flaticon.com/512/2003/2003846.png", width=70) # Logo pequeño
with col_menu:
    menu = st.radio(
        "", 
        ["🏢 Nuestra Empresa", "🌍 El Cacao de Ecuador", "📦 Catálogo & Servicios", "💼 Cotizador B2B"],
        key='navegacion',
        horizontal=True, # ESTO HACE QUE SEAN BOTONES UNO AL LADO DEL OTRO
        label_visibility="collapsed"
    )

st.markdown("---")

# ==========================================
# 1. SECCIÓN EMPRESA (CONTENIDO ORIGINAL + FOTO ANCHA)
# ==========================================
if menu == "🏢 Nuestra Empresa":
    
    # IMAGEN HERO: ANCHA (use_container_width=True)
    # El CSS arriba (max-height: 500px) evitará que se haga gigante si tu foto es cuadrada.
    st.image(
        cargar_imagen("hero.png", "https://images.unsplash.com/photo-1511381939415-e44015466834?ixlib=rb-1.2.1&auto=format&fit=crop&w=1600&q=80"),
        use_container_width=True 
    )
    
    st.title("Conectando el Origen con la Industria Global")
    
    # TEXTO COMPLETO (INTERMEDIARIO/CONSOLIDATOR)
    c1, c2 = st.columns([2, 1])
    with c1:
        st.markdown("""
        ### ¿Quiénes Somos?
        **INDUSECURITY S.A.S** es una firma ecuatoriana especializada en la **gestión integral de la cadena de suministro del cacao**. 
        
        No somos solo vendedores; somos su socio estratégico en origen. Operamos como un **centro de consolidación**, articulando la producción de una red selecta de plantas procesadoras y cooperativas agrícolas en la zona de Santo Domingo y el trópico ecuatoriano.
        
        ### Nuestro Modelo de Negocio
        Actuamos como el puente de confianza entre el productor local y el comprador internacional, garantizando:
        1.  **Auditoría de Calidad:** Supervisamos *in situ* los procesos de fermentación y secado en nuestras plantas aliadas.
        2.  **Logística Unificada:** Consolidamos volúmenes de múltiples orígenes para cumplir con grandes contratos (Contenedores FCL).
        3.  **Trazabilidad:** Gestionamos la documentación completa (Fitosanitarios, Origen, Calidad) para exportación a la UE.
        """)
    
    with c2:
        st.info("""
        **Ficha Corporativa**
        * **Sede:** Santo Domingo, Ecuador.
        * **Trayectoria:** +4 años consolidando exportaciones.
        * **Capacidad de Gestión:** +100 TM mensuales.
        * **Mercados Objetivo:** Unión Europea, Europa del Este.
        """)
        
    st.markdown("---")
    # Métricas
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Plantas Aliadas", "5", "Red de Acopio")
    m2.metric("Familias", "120+", "Beneficiadas")
    m3.metric("Capacidad", "100 TM", "Mensual")
    m4.metric("Calidad", "INEN 176", "Grado 3")


# ==========================================
# 2. SECCIÓN EDUCACIÓN
# ==========================================
elif menu == "🌍 El Cacao de Ecuador":
    st.title("El Oro Negro del Ecuador")
    st.markdown("Ecuador es líder mundial en la producción de Cacao Fino de Aroma.")
    
    tab1, tab2 = st.tabs(["Historia y Origen", "Proceso Industrial"])
    
    with tab1:
        c_text, c_img = st.columns([2,1])
        with c_text:
            st.markdown("""
            **La Leyenda del 'Arriba'**
            Históricamente, el cacao de Ecuador se conoce como "Cacao Arriba". El nombre nació en el siglo XIX, cuando los compradores europeos preguntaban a los locales de dónde venía ese grano con aroma floral tan distintivo. Los nativos respondían "de río arriba" (refiriéndose a la cuenca del Río Guayas).
            
            **Características Sensoriales**
            Nuestro cacao no se busca solo por volumen, sino por perfil.
            * *Notas:* Florales, frutales, nuez y toques de especias.
            * *Grasa:* Alto contenido de manteca (50-54%), ideal para prensado industrial.
            """)
        with c_img:
            # Aquí usamos width para controlar el tamaño en esta sección específica
            st.image("https://images.unsplash.com/photo-1615485925694-a69ea5fd643a?q=80&w=800", width=400)

    with tab2:
        st.markdown("### De la Finca al Puerto")
        pasos = [
            "1. Cosecha Selectiva (Solo mazorcas maduras).",
            "2. Fermentación en cajones de madera (5-6 días para desarrollar precursores de aroma).",
            "3. Secado solar o mecánico controlado (Humedad final < 7%).",
            "4. Limpieza y Clasificación (Eliminación de impurezas y granos defectuosos).",
            "5. Ensacado y Paletizado (Sacos de yute 69kg)."
        ]
        for paso in pasos:
            st.text(paso)


# ==========================================
# 3. CATÁLOGO (IMÁGENES PEQUEÑAS + REDIRECCIÓN)
# ==========================================
elif menu == "📦 Catálogo & Servicios":
    st.title("Portafolio de Exportación")
    
    col1, col2 = st.columns(2)
    items = list(PRODUCTOS.items())
    
    def mostrar_tarjeta(item):
        nombre, data = item
        ruta = cargar_imagen(data["img_file"], data["img_url"])
        
        with st.container(border=True):
            # Usamos columnas para centrar la imagen pequeña
            c_img_peq, _ = st.columns([1, 0.1])
            with c_img_peq:
                # WIDTH=300 ES LA CLAVE PARA QUE SE VEAN PEQUEÑAS
                st.image(ruta, width=300) 
            
            st.subheader(nombre)
            st.write(data["desc"])
            st.caption(f"📦 Caja: {data['peso_caja']}kg | Pallet: {data['cajas_pallet']} cajas")
            
            # BOTÓN QUE LLEVA AL COTIZADOR
            if st.button(f"Cotizar {nombre}", key=nombre, on_click=ir_al_cotizador):
                pass 

    with col1:
        mostrar_tarjeta(items[0])
        mostrar_tarjeta(items[2])
    with col2:
        mostrar_tarjeta(items[1])
        mostrar_tarjeta(items[3])


# ==========================================
# 4. COTIZADOR B2B
# ==========================================
elif menu == "💼 Cotizador B2B":
    st.title("Simulador de Inversión (Ex Works)")
    st.info("Herramienta interactiva para cálculo de volumen y capital.")
    
    col_izq, col_der = st.columns([1,1])
    
    with col_izq:
        st.markdown("### 1. Carga")
        prod_sel = st.selectbox("Producto:", list(PRODUCTOS.keys()))
        data = PRODUCTOS[prod_sel]
        
        modo = st.radio("Unidad:", ["Contenedores (FELI)", "Kilogramos"], horizontal=True)
        
        if modo == "Contenedores (FELI)":
            qty = st.number_input("Cant. Contenedores:", 1, 10, 1)
            kilos = qty * data["capacidad_feli"]
            st.write(f"⚖️ Volumen: **{kilos:,.0f} Kg**")
        else:
            kilos = st.number_input("Cant. Kg:", 1000, 100000, 5000, step=500)
    
    with col_der:
        st.markdown("### 2. Finanzas")
        total = kilos * data["precio_kg"]
        st.success(f"Total FOB Ref: ${total:,.2f}")
        
        c1, c2 = st.columns(2)
        c1.metric("Anticipo (80%)", f"${total*0.8:,.2f}")
        c2.metric("Saldo (20%)", f"${total*0.2:,.2f}")
        
    st.markdown("---")
    if "Grano" not in prod_sel:
        cajas = kilos / data["peso_caja"]
        pallets = cajas / data["cajas_pallet"]
        st.progress(min(pallets/20, 1.0), text=f"Logística: {pallets:.1f} Pallets")
    else:
        st.write(f"🚚 Sacos de yute requeridos: {int(kilos/69)}")

# --- FOOTER ---
st.markdown("<br><div style='text-align: center; color: grey;'>© 2025 INDUSECURITY S.A.S</div>", unsafe_allow_html=True)