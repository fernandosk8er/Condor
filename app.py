import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime

# Configuración de página
st.set_page_config(
    page_title="Sistema Anti-Pérdidas",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# CSS personalizado
st.markdown("""
<style>
    .main-header {
        font-size: 2.8rem;
        color: #1E3A8A;
        text-align: center;
        margin-bottom: 1rem;
        font-weight: 800;
        padding: 20px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        border-radius: 15px;
        border: 2px solid #E0E7FF;
    }
    .metric-card {
        background: white;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        border-left: 5px solid #EF4444;
        margin-bottom: 30px;
    }
    .metric-value {
        font-size: 2.5rem;
        font-weight: bold;
        color: #DC2626;
    }
    .metric-label {
        font-size: 1rem;
        color: #6B7280;
    }
    .input-card {
        background: #F8FAFC;
        padding: 25px;
        border-radius: 15px;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
        margin-bottom: 20px;
        border: 1px solid #E5E7EB;
    }
    .result-card {
        background: linear-gradient(135deg, #10B981 0%, #059669 100%);
        color: white;
        padding: 30px;
        border-radius: 15px;
        box-shadow: 0 4px 15px rgba(16, 185, 129, 0.3);
        margin-top: 30px;
        text-align: center;
    }
    .result-value {
        font-size: 3rem;
        font-weight: 900;
        margin: 10px 0;
    }
    .result-subtitle {
        font-size: 1.2rem;
        opacity: 0.9;
    }
    .stButton > button {
        background: linear-gradient(135deg, #3B82F6 0%, #1D4ED8 100%);
        color: white;
        font-size: 1.2rem;
        font-weight: bold;
        padding: 20px 40px;
        border-radius: 50px;
        border: none;
        width: 100%;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(59, 130, 246, 0.3);
    }
    .stButton > button:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 25px rgba(59, 130, 246, 0.4);
    }
    .footer {
        text-align: center;
        margin-top: 50px;
        color: #6B7280;
        font-size: 0.9rem;
    }
    .warning-box {
        background: #FEF3C7;
        border-left: 5px solid #F59E0B;
        padding: 15px;
        border-radius: 10px;
        margin: 20px 0;
    }
    .info-box {
        background: #DBEAFE;
        border-left: 5px solid #3B82F6;
        padding: 15px;
        border-radius: 10px;
        margin: 20px 0;
    }
    .week-badge {
        background: #8B5CF6;
        color: white;
        padding: 5px 15px;
        border-radius: 20px;
        font-size: 0.9rem;
        font-weight: bold;
        display: inline-block;
        margin: 5px;
    }
</style>
""", unsafe_allow_html=True)

# Título principal
st.markdown('<h1 class="main-header">🛡️ Sistema Anti-Pérdidas: Aroz Doce - Cóndor Umbara</h1>', unsafe_allow_html=True)

# Separador
st.markdown("---")

# Métrica clave
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-label">PÉRDIDA MENSUAL ACTUAL</div>
        <div class="metric-value">R$ 1.050</div>
        <div style="font-size: 0.9rem; color: #9CA3AF; margin-top: 10px;">
            ⚠️ Reducción del 80% posible con optimización semanal de inventario
        </div>
    </div>
    """, unsafe_allow_html=True)

# Información contextual
st.markdown("""
<div class="info-box">
    💡 <strong>Objetivo del Sistema Semanal:</strong> Calcular el pedido óptimo basado en consumo semanal. 
    <strong>Cobertura objetivo:</strong> 4 semanas (1 mes). <strong>Stock de seguridad:</strong> Expresado en semanas adicionales.
</div>
""", unsafe_allow_html=True)

# Contenedor principal para inputs
st.markdown("### 📊 Parámetros del Inventario (Sistema Semanal)")

# Crear 3 columnas para los inputs
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown('<div class="input-card">', unsafe_allow_html=True)
    consumo_semanal = st.slider(
        "**Consumo promedio semanal (unidades)**",
        min_value=0,
        max_value=200,
        value=35,  # 5 unidades/día * 7 días = 35 unidades/semana
        step=1,
        help="Promedio de unidades consumidas por semana"
    )
    st.markdown(f"<div style='text-align: center; margin-top: 10px; color: #3B82F6; font-weight: bold;'>{consumo_semanal:,} unidades/semana</div>", unsafe_allow_html=True)
    
    # Mostrar equivalente diario
    consumo_diario = consumo_semanal / 7
    st.markdown(f"<div style='text-align: center; font-size: 0.8rem; color: #6B7280; margin-top: 5px;'>(~{consumo_diario:.0f} unidades/día)</div>", unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="input-card">', unsafe_allow_html=True)
    stock_actual = st.slider(
        "**Stock físico actual (unidades)**",
        min_value=0,
        max_value=200,
        value=35,  # 5 unidades/día * 7 días = 35 unidades
        step=1,
        help="Cantidad actual disponible en inventario"
    )
    st.markdown(f"<div style='text-align: center; margin-top: 10px; color: #10B981; font-weight: bold;'>{stock_actual:,} unidades</div>", unsafe_allow_html=True)
    
    # Mostrar en semanas
    semanas_actual = stock_actual / consumo_semanal if consumo_semanal > 0 else 0
    st.markdown(f"<div style='text-align: center; font-size: 0.8rem; color: #6B7280; margin-top: 5px;'>(~{semanas_actual:.1f} semanas de cobertura)</div>", unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

with col3:
    st.markdown('<div class="input-card">', unsafe_allow_html=True)
    semanas_seguridad = st.slider(
        "**Semanas de stock de seguridad**",
        min_value=0.0,
        max_value=2.0,
        value=0.5,  # 2 días ≈ 0.5 semanas
        step=0.1,
        help="Semanas extra de inventario para prevenir desabastecimiento"
    )
    st.markdown(f"<div style='text-align: center; margin-top: 10px; color: #8B5CF6; font-weight: bold;'>{semanas_seguridad} semanas</div>", unsafe_allow_html=True)
    
    # Mostrar en días
    dias_seguridad = semanas_seguridad / 7
    st.markdown(f"<div style='text-align: center; font-size: 0.8rem; color: #6B7280; margin-top: 5px;'>(~{dias_seguridad:.0f} días)</div>", unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

# Botón para calcular
st.markdown("##")
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    calcular = st.button("🚀 **CALCULAR PEDIDO SUGERIDO**", use_container_width=True)

# Lógica de cálculo (SISTEMA SEMANAL)
if calcular:
    # Cálculos en semanas
    semanas_restantes = stock_actual / consumo_semanal if consumo_semanal > 0 else 0
    semanas_objetivo = 1  # Objetivo: stock para 1 semana (si quieres llevarlo a 1 mes, aumenta el numero de semanas objetivo a 4)
    
    # Cálculo del pedido sugerido
    pedido_sugerido = max(0, (semanas_objetivo - semanas_restantes + semanas_seguridad) * consumo_semanal)
    nuevo_stock_total = stock_actual + pedido_sugerido
    semanas_cobertura = nuevo_stock_total / consumo_semanal if consumo_semanal > 0 else 0
    
    # Convertir a días para referencia
    dias_cobertura = semanas_cobertura * 7
    dias_restantes = semanas_restantes * 7
    
    # Redondeo
    pedido_sugerido = round(pedido_sugerido)
    semanas_cobertura = round(semanas_cobertura, 1)
    dias_cobertura = round(dias_cobertura, 1)
    
    # Resultado principal
    st.markdown(f"""
    <div class="result-card">
        <div style="font-size: 1.5rem; margin-bottom: 20px;">📦 PEDIDO SUGERIDO PARA HOY</div>
        <div class="result-value">{pedido_sugerido:,} unidades</div>
        <div class="result-subtitle">
            Esto mantendrá el stock por <strong>{semanas_cobertura} semanas ({dias_cobertura} días)</strong><br>
            y reducirá la pérdida proyectada en un <strong>80%</strong>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Sección de análisis detallado
    st.markdown("### 📈 Análisis Detallado (Sistema Semanal)")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="Semanas de stock actuales",
            value=f"{semanas_restantes:.1f}",
            delta=f"{dias_restantes:.0f} días",
            delta_color="off"
        )
    
    with col2:
        st.metric(
            label="Stock total proyectado",
            value=f"{nuevo_stock_total:,}",
            delta=f"+{pedido_sugerido:,}",
            delta_color="normal"
        )
    
    with col3:
        reduccion_perdida = 1050 * 0.8
        st.metric(
            label="Pérdida evitada",
            value=f"R$ {reduccion_perdida:.0f}",
            delta="-80%",
            delta_color="inverse"
        )
    
    with col4:
        cobertura_meses = semanas_cobertura / 4
        st.metric(
            label="Cobertura total",
            value=f"{semanas_cobertura} sem",
            delta=f"{cobertura_meses:.1f} meses",
            delta_color="off"
        )
    
    # Gráfico de proyección SEMANAL
    st.markdown("#### 📊 Proyección de Stock (8 semanas)")
    
    # Datos para el gráfico
    semanas = list(range(1, 9))  # 8 semanas
    stock_proyectado = []
    stock_actual_proyectado = stock_actual
    
    for semana in semanas:
        stock_proyectado.append(max(0, stock_actual_proyectado))
        stock_actual_proyectado -= consumo_semanal
        if semana == 1:  # Simular recepción de pedido
            stock_actual_proyectado += pedido_sugerido
    
    # Crear gráfico
    fig = go.Figure()
    
    # Línea de stock
    fig.add_trace(go.Scatter(
        x=semanas,
        y=stock_proyectado,
        mode='lines+markers',
        name='Stock disponible',
        line=dict(color='#3B82F6', width=3),
        fill='tozeroy',
        fillcolor='rgba(59, 130, 246, 0.1)'
    ))
    
    # Línea de stock mínimo (seguridad)
    stock_minimo = semanas_seguridad * consumo_semanal
    fig.add_trace(go.Scatter(
        x=[semanas[0], semanas[-1]],
        y=[stock_minimo, stock_minimo],
        mode='lines',
        name=f'Stock de seguridad ({semanas_seguridad} sem)',
        line=dict(color='#EF4444', width=2, dash='dash')
    ))
    
    # Línea de stock objetivo (4 semanas)
    stock_objetivo = 4 * consumo_semanal
    fig.add_trace(go.Scatter(
        x=[semanas[0], semanas[-1]],
        y=[stock_objetivo, stock_objetivo],
        mode='lines',
        name='Stock objetivo (4 semanas)',
        line=dict(color='#10B981', width=2, dash='dot')
    ))
    
    fig.update_layout(
        title="Proyección de inventario por semanas",
        xaxis_title="Semanas",
        yaxis_title="Unidades en stock",
        hovermode='x unified',
        plot_bgcolor='white',
        paper_bgcolor='white',
        showlegend=True
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Tabla de equivalencias
    st.markdown("#### 🔄 Equivalencias y Conversiones")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("##### Semanal a Diario")
        equivalencias_diario = {
            'Consumo': f"{consumo_semanal / 7:.0f} u/día",
            'Stock actual': f"{stock_actual / 7:.0f} días",
            'Stock seguridad': f"{semanas_seguridad * 7:.0f} días",
            'Cobertura': f"{semanas_cobertura * 7:.0f} días"
        }
        for k, v in equivalencias_diario.items():
            st.markdown(f"**{k}:** {v}")
    
    with col2:
        st.markdown("##### Diario a Semanal")
        equivalencias_semanal = {
            'Consumo diario': f"{consumo_diario:.0f} → {consumo_semanal:.0f}",
            'Stock diario': f"{stock_actual / 7:.0f}d → {stock_actual:.0f}u",
            'Pedido sugerido': f"{pedido_sugerido / 7:.0f}u/d → {pedido_sugerido}u"
        }
        for k, v in equivalencias_semanal.items():
            st.markdown(f"**{k}:** {v}")
    
    with col3:
        st.markdown("##### Metas de Cobertura")
        metas = {
            'Mínimo aceptable': f"{semanas_seguridad:.1f} semanas",
            'Óptimo': "4 semanas (1 mes)",
            'Actual': f"{semanas_restantes:.1f} semanas",
            'Proyectado': f"{semanas_cobertura:.1f} semanas"
        }
        for k, v in metas.items():
            badge_color = "#10B981" if "Óptimo" in k else "#3B82F6" if "Proyectado" in k else "#F59E0B" if "Actual" in k else "#EF4444"
            st.markdown(f"<span style='color:{badge_color}; font-weight:bold;'>{k}:</span> {v}")
    
    # Alerta si es necesario
    if semanas_restantes < semanas_seguridad:
        st.markdown(f"""
        <div class="warning-box">
            ⚠️ <strong>ALERTA CRÍTICA:</strong> El stock actual ({semanas_restantes:.1f} semanas) está por debajo del stock de seguridad ({semanas_seguridad} semanas). 
            Se recomienda realizar el pedido <strong>INMEDIATAMENTE</strong>.
        </div>
        """, unsafe_allow_html=True)
    elif semanas_restantes < 2:  # Menos de 2 semanas
        st.markdown(f"""
        <div class="warning-box">
            ⚠️ <strong>ALERTA PREVENTIVA:</strong> El stock actual ({semanas_restantes:.1f} semanas) está por debajo del nivel óptimo (4 semanas). 
            Se recomienda realizar el pedido pronto.
        </div>
        """, unsafe_allow_html=True)
    
    # Tabla de resumen
    st.markdown("#### 📋 Resumen de la Recomendación Semanal")
    
    resumen_data = {
        'Concepto': [
            'Consumo semanal',
            'Consumo diario equivalente',
            'Stock actual disponible',
            'Semanas cubiertas actualmente',
            'Stock de seguridad objetivo',
            'Pedido sugerido',
            'Nuevo stock total',
            'Nuevas semanas de cobertura',
            'Pérdida mensual evitada'
        ],
        'Valor': [
            f'{consumo_semanal:,} unidades',
            f'{consumo_diario:.0f} unidades/día',
            f'{stock_actual:,} unidades',
            f'{semanas_restantes:.1f} semanas',
            f'{semanas_seguridad} semanas',
            f'{pedido_sugerido:,} unidades',
            f'{nuevo_stock_total:,} unidades',
            f'{semanas_cobertura} semanas',
            f'R$ {reduccion_perdida:.0f}'
        ]
    }
    
    df_resumen = pd.DataFrame(resumen_data)
    st.dataframe(df_resumen, use_container_width=True, hide_index=True)

else:
    # Estado inicial
    st.markdown("""
    <div style="text-align: center; padding: 50px; background: #F9FAFB; border-radius: 15px; margin: 30px 0;">
        <h3 style="color: #6B7280;">👆 Configura los parámetros semanales y haz clic en <span style="color: #3B82F6;">"CALCULAR PEDIDO SUGERIDO"</span></h3>
        <p style="color: #9CA3AF;">El sistema calculará automáticamente la cantidad óptima basada en consumo semanal</p>
        <div class="week-badge">Sistema Semanal</div>
        <div class="week-badge" style="background: #10B981;">Objetivo: 4 semanas</div>
        <div class="week-badge" style="background: #F59E0B;">Stock de seguridad configurable</div>
    </div>
    """, unsafe_allow_html=True)

# Pie de página
st.markdown("---")
st.markdown("""
<div class="footer">
    <strong>Sistema Anti-Pérdidas v2.0 (Sistema Semanal)</strong> | Aroz Doce - Cóndor Umbara<br>
    Última actualización: """ + datetime.now().strftime("%d/%m/%Y") + """ | © 2024 Todos los derechos reservados
</div>
""", unsafe_allow_html=True)