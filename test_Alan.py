from app.services.requirements import requeriments_cheklist,generate_requirements
from app.services.pdf import extract_text_by_page

#Generar requerimientos:
'''
requerimientos=[]
contenido_hojas=extract_text_by_page('uploads/proposals/EJEMPLO DE CONTRATO - RETO 1.pdf','1')

for hoja in contenido_hojas:
    requerimientos.append(generate_requirements_from_text(hoja['contenido']))

print(requerimientos)

print('ya paso a realizar la checklist')
#Generar check-list con propuesta vs requerimientos
propuesta=[{"name": "Multa por atraso", "description": "Multa por retraso del 0.1% diario del valor total.", "type": "economic" },{'name': 'Penalización técnica', 'description': 'Penalización técnica de hasta el 10% de la partida afectada.', 'type': 'economic'}]
checklist = requeriments_cheklist(requerimientos, propuesta)
print(checklist)


[
    {'name': 'Objeto del contrato', 'description': "Ejecución de la obra denominada 'Ampliación de la Vía Samborondón – Asfaltado completo de 10 carriles', conforme a los estudios técnicos, planos, especificaciones y cronograma aprobado.", 'type': 'legal', 'status': 'No Cumple'}, 
    {'name': 'Monto del contrato', 'description': 'El valor total del contrato asciende a USD 20,000,000.00, incluido IVA, cubriendo costos directos, indirectos, supervisión, garantías y contingencias.', 'type': 'economic', 'status': 'No Cumple'}, 
    {'name': 'Plazo de ejecución', 'description': 'La obra se ejecutará en un plazo de doce (12) meses, contados desde la firma del acta de inicio.', 'type': 'legal','status': 'No Cumple'}, 
    {'name': 'Garantía de fiel cumplimiento', 'description': 'EDIFIKA S.A. deberá presentar una garantía de fiel cumplimiento del 5% del contrato.', 'type': 'legal', 'status': 'No Cumple'}, 
    {'name': 'Garantía de buen uso del anticipo', 'description': 'EDIFIKA S.A. deberá presentar una garantía de buen uso del anticipo del 100% del anticipo.', 'type': 'legal', 'status': 'No Cumple'}, 
    {'name': 'Garantía por vicios ocultos', 'description': 'EDIFIKA S.A. deberá presentar una garantía por vicios ocultos del 5% del contrato, vigente por 12 meses.', 'type': 'legal', 'status': 'No Cumple'}, 
    {'name': 'Anticipo', 'description': 'La contratante entregará un anticipo del 30% del contrato (USD 6,000,000.00), amortizable desde el mes 2 al mes 9.', 'type': 'economic', 'status': 'No Cumple'}, 
    {'name': 'Multa por retraso', 'description': 'Multa por retraso del 0.1% diario del valor total del contrato.', 'type': 'economic', 'status': 'Cumple'}, 
    {'name': 'Penalización técnica', 'description': 'Penalización técnica de hasta el 10% de la partida afectada.', 'type': 'economic', 'status': 'Cumple'}, 
    {'name': 'Causales de terminación', 'description': 'Causales de terminación incluyen abandono, incumplimiento grave y falsedad documental.', 'type': 'legal', 'status': 'No Cumple'}
]
'''
#Caso de enviar cosas diferentes:
'''
requeriments=[]
texto_licitation=[{"id": "1","page": '1',"contenido": "Si tu me atrasas del tiempo que estamos acordando trabajar juntos como siempre, se te deberá cobrar el 0.1% de lo que me pagarás"},
                {"id": "3","page": '3',"contenido": "Necesito que acabes el proyecto en 12 meses"},
                {"id": "4","page": '4',"contenido": "Deben tener una licencia internacional sobre la proteccion ambiental de tipo 55"}
               ]
propuesta=[]
texto_propuesta=[{"id": "10","page": '1',"contenido": "Si, acepto a que se me cobre la multa de 0.1%"},
           {"id": "25","page": '3',"contenido": "Necesitaré 2 años para finalizarlo"},
           {"id": "101","page": '4',"contenido": "Si tengo la licencia ambiental de 55"},
           {"id": "20","page": '5',"contenido": "Soy el mejor del mercado trabajando con montañas grandes"}
           ]

for hoja in texto_licitation:
    requeriments.append(generate_requirements_from_text(hoja['contenido']))
    
for hoja in texto_propuesta:
    propuesta.append(generate_requirements_from_text(hoja['contenido']))

checklist = requeriments_cheklist(requeriments, propuesta)
print(checklist)

[
    {'name': 'Penalización por retraso', 'description': 'Se cobrará un 0.1% del monto acordado si hay un retraso en el tiempo de trabajo', 'type': 'legal', 'status': 'Cumple'}, 
    {'name': 'Plazo de entrega', 'description': 'El proyecto debe ser completado en un plazo de 12 meses.', 'type': 'legal', 'status': 'No Cumple'}, 
    {'name': 'Licencia internacional sobre la protección ambiental', 'description': 'Se requiere una licencia internacional de tipo 55 que garantice el cumplimiento de las normativas ambientales.', 'type': 'legal', 'status': 'Revisar'}, 
    {'name': 'Multa por incumplimiento', 'description': 'Aceptación de la multa del 0.1% en caso de incumplimiento', 'type': 'legal', 'status': 'Cumple'}, 
    {'name': 'Tiempo de finalización', 'description': 'Se requiere un plazo de 2 años para completar el proyecto', 'type': 'technic', 'status': 'No Cumple'}, 
    {'name': 'Licencia Ambiental', 'description': 'Licencia necesaria para operar en cumplimiento con las normativas ambientales vigentes.', 'type': 'legal', 'status': 'Revisar'}]

[
    {'name': 'Penalización por retraso', 'description': 'Se cobrará un 0.1% del monto acordado si hay un retraso en el tiempo de trabajo', 'type': 'legal', 'status': 'No Cumple'}, 
    {'name': 'Plazo de entrega', 'description': 'El proyecto debe ser completado en un plazo de 12 meses', 'type': 'legal', 'status': 'No Cumple'}, 
    {'name': 'Licencia internacional sobre la protección ambiental', 'description': 'Se requiere una licencia internacional que garantice el cumplimiento de las normativas de protección ambiental de tipo 55.', 'type': 'legal', 'status': 'Revisar'}, 
    {'name': 'Tiempo de finalización', 'description': 'Se requiere un plazo de 2 años para completar el proyecto', 'type': 'technic', 'status': 'No Cumple'}, 
    {'name': 'Licencia Ambiental', 'description': 'Licencia que autoriza la realización de actividades que pueden afectar el medio ambiente.', 'type': 'legal', 'status': 'Revisar'}]

[
    {'name': 'Penalización por retraso', 'description': 'Si hay un atraso en el tiempo acordado, se cobrará el 0.1% del monto a pagar.', 'type': 'legal', 'status': 'Cumple'}, 
    {'name': 'Duración del proyecto', 'description': 'Necesito que acabes el proyecto en 12 meses', 'type': 'legal', 'status': 'No Cumple'}, 
    {'name': 'Licencia internacional sobre la protección ambiental', 'description': 'Deben tener una licencia internacional sobre la protección ambiental de tipo 55', 'type': 'legal', 'status': 'Revisar'}, 
    {'name': 'Experiencia en montañas grandes', 'description': 'Demostrar experiencia previa en proyectos relacionados con montañas grandes.', 'type': 'technic', 'status': 'Revisar'}]

[
    {'name': 'Penalización por retraso', 'description': 'Si hay un atraso en el tiempo acordado, se cobrará el 0.1% del monto a pagar.', 'type': 'legal', 'status': 'Cumple'}, 
    {'name': 'Duración del proyecto', 'description': 'Necesito que acabes el proyecto en 12 meses', 'type': 'legal', 'status': 'No Cumple'}, 
    {'name': 'Licencia internacional sobre la protección ambiental', 'description': 'Deben tener una licencia internacional sobre la protección ambiental de tipo 55', 'type': 'legal', 'status': 'Revisar'}]'''

#Funciones desde el path

requeriments_path='uploads/proposals/EJEMPLO DE CONTRATO - RETO 1.pdf'
propuesta_path='uploads/proposals/EJEMPLO DE CONTRATO - RETO 1 copy.pdf'

requeriments=generate_requirements(requeriments_path,'1')
propuesta=generate_requirements(propuesta_path,'2')

checklist = requeriments_cheklist(requeriments, propuesta)
print(checklist)