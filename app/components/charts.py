# gantt_component.py
import datetime
import random
import matplotlib.pyplot as plt
from matplotlib.dates import datestr2num, DateFormatter, DayLocator
from matplotlib.ticker import AutoMinorLocator
from matplotlib.patches import Patch
import streamlit as st
def random_color():
    return "#{:06x}".format(random.randint(0, 0xFFFFFF))

def gantt_chart(tasks, start_dates, end_dates, task_types):
    """
    Renderiza un diagrama de Gantt en Streamlit.

    Args:
        tasks (list[str]): Nombres de tareas.
        start_dates (list[str]): Fechas de inicio formato "YYYY-MM-DD".
        end_dates (list[str]): Fechas de fin formato "YYYY-MM-DD".
        task_types (list[str]): Categoría de cada tarea, ej: 'planning', 'development', 'testing'.
    """

    # Paleta de colores para categorías
   
    # Convertir fechas
    start_num = [datestr2num(d) for d in start_dates]
    end_num = [datestr2num(d) for d in end_dates]
    durations = [end - start for start, end in zip(start_num, end_num)]

    # Asignar colores según categoría
    task_colors = [ "#322b99"]

    # Crear figura
    fig, ax = plt.subplots(figsize=(15, 8), facecolor="#25253c")
    ax.set_facecolor("#25253c")

    # Barras
    ax.barh(y=tasks, width=durations, left=start_num, height=0.8, color=task_colors)
    ax.invert_yaxis()

    # Ejes
    ax.set_xlim(start_num[0], end_num[-1])
    ax.xaxis.set_major_formatter(DateFormatter("%Y-%m-%d"))
    ax.xaxis.set_major_locator(DayLocator(interval=10))
    ax.xaxis.set_minor_locator(AutoMinorLocator(5))
    ax.tick_params(axis='x', which='minor', length=2, color='white', labelsize=6)
    ax.get_yaxis().set_visible(False)

    # Grillas
    ax.grid(True, axis='x', linestyle='-', color='#FFFFFF', alpha=0.2, which='major')
    ax.grid(True, axis='x', linestyle='-', color='#FFFFFF', alpha=0.05, which='minor')
    ax.set_axisbelow(True)

    # Etiquetas de tareas
    for i, task in enumerate(tasks):
        ax.text(start_num[i], i, f'  {task}', ha='left', va='center', color='white', fontsize=12, fontweight='bold')

    # Línea de hoy
    today_num = datestr2num(datetime.datetime.now().strftime("%Y-%m-%d"))
    ax.axvline(today_num, color='red', alpha=0.8)

    # Estilo
    ax.tick_params(axis='both', colors='white')
    ax.set_xlabel('Fecha', color='white', fontsize=12)
    ax.set_title('Cronograma', color='white', fontsize=14)
    ax.spines['left'].set_visible(False)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

    # Leyenda
    # legend_elements = [Patch(facecolor=color, label=phase.capitalize()) for phase, color in phase_colors.items()]
    # ax.legend(handles=legend_elements, loc='upper right', facecolor='white', edgecolor='white', fontsize=10, title='Fases', title_fontsize=12, frameon=True)

    # Mostrar en Streamlit
    st.pyplot(fig, use_container_width=True)
