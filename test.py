from app.services.requirements import generate_requirements_from_text,requeriments_cheklist
from app.services.pdf import extract_text_by_page

#Generar requerimientos:

requerimientos=[]
contenido_hojas=extract_text_by_page('uploads/proposals/EJEMPLO DE CONTRATO - RETO 1.pdf','1')

for hoja in contenido_hojas:
    hoja=contenido_hojas[0]['contenido']
    print('Aqui seguimos')
    requerimientos.append(generate_requirements_from_text(hoja))

print('ya paso a realizar la checklist')
#Generar check-list con propuesta vs requerimientos
propuesta=[{"name": "Multa por retraso", "description": "Multa por retraso del 0.1% diario del valor total.", "type": "economic" },{'name': 'Penalización técnica', 'description': 'Penalización técnica de hasta el 10% de la partida afectada.', 'type': 'economic'}]
checklist = requeriments_cheklist(requerimientos, propuesta)
print(checklist)
