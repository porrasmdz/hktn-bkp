from app.services.requirements import generate_requirements_from_text
from app.services.pdf import extract_text_by_page

#Generar requerimientos:

requerimientos=[]
contenido_hojas=extract_text_by_page('uploads/proposals/EJEMPLO DE CONTRATO - RETO 1.pdf','1')

for hoja in contenido_hojas:
    hoja=contenido_hojas[0]['contenido']
    requerimientos.append(generate_requirements_from_text(hoja))
    
print(requerimientos)