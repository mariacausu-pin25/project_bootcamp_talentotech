import json

catalogo = [
    # ------------------- ARENAS ------------------- #
    {"Id": "ARENA001",
     "Categoria": "Arena",
     "Precio": "$32.900",
     "Stock": "15",
     "Descripción": "Arena aglomerante clásica – 10kg",
     "Marca": "Marca 1",
     "Imagen": "arena001.jpg"},

    {"Id": "ARENA002",
     "Categoria": "Arena",
     "Precio": "$18.500",
     "Stock": "10",
     "Descripción": "Arena de sílice premium – 3.5kg",
     "Marca": "Marca 2",
     "Imagen": "arena002.jpg"},

    {"Id": "ARENA003",
     "Categoria": "Arena",
     "Precio": "$22.300",
     "Stock": "20",
     "Descripción": "Arena ecológica de maíz – 6kg",
     "Marca": "Marca 3",
     "Imagen": "arena003.jpg"},

    {"Id": "ARENA004",
     "Categoria": "Arena",
     "Precio": "$41.700",
     "Stock": "7",
     "Descripción": "Arena perfumada anti-olores – 9kg",
     "Marca": "Marca 4",
     "Imagen": "arena004.jpg"},

    # ------------------- COMIDA ------------------- #
    {"Id": "COM001",
     "Categoria": "Comida",
     "Precio": "$15.900",
     "Stock": "15",
     "Descripción": "Alimento seco adulto – pollo 8kg",
     "Marca": "Marca 1",
     "Imagen": "comida001.jpg"},

    {"Id": "COM002",
     "Categoria": "Comida",
     "Precio": "$7.900",
     "Stock": "12",
     "Descripción": "Alimento seco gatitos – 4kg",
     "Marca": "Marca 2",
     "Imagen": "comida002.jpg"},

    {"Id": "COM003",
     "Categoria": "Comida",
     "Precio": "$42.900",
     "Stock": "8",
     "Descripción": "Alimento renal (veterinario) – 2kg",
     "Marca": "Marca 3",
     "Imagen": "comida003.jpg"},

    {"Id": "COM004",
     "Categoria": "Comida",
     "Precio": "$32.900",
     "Stock": "15",
     "Descripción": "Comida húmeda gourmet – pack 12 latas",
     "Marca": "Marca 4",
     "Imagen": "comida004.jpg"},

    # ------------------- JUGUETES ------------------- #
    {"Id": "JUG001",
     "Categoria": "Juguetes",
     "Precio": "$9.500",
     "Stock": "25",
     "Descripción": "Varita con pluma interactiva",
     "Marca": "Marca 1",
     "Imagen": "juguete001.jpg"},

    {"Id": "JUG002",
     "Categoria": "Juguetes",
     "Precio": "$28.900",
     "Stock": "10",
     "Descripción": "Ratón eléctrico recargable para gatos",
     "Marca": "Marca 2",
     "Imagen": "juguete002.jpg"},

    {"Id": "JUG003",
     "Categoria": "Juguetes",
     "Precio": "$52.300",
     "Stock": "6",
     "Descripción": "Rascador mediano de sisal – 45cm",
     "Marca": "Marca 3",
     "Imagen": "juguete003.jpg"},

    {"Id": "JUG004",
     "Categoria": "Juguetes",
     "Precio": "$6.800",
     "Stock": "30",
     "Descripción": "Pelotas con sonido – pack de 3",
     "Marca": "Marca 4",
     "Imagen": "juguete004.jpg"},

    # ------------------- MEDICAMENTOS ------------------- #
    {"Id": "MED001",
     "Categoria": "Medicamentos",
     "Precio": "$23.900",
     "Stock": "18",
     "Descripción": "Pipeta antipulgas para gatos adultos",
     "Marca": "Marca 1",
     "Imagen": "medica001.jpg"},

    {"Id": "MED002",
     "Categoria": "Medicamentos",
     "Precio": "$19.500",
       "Stock": "14",
     "Descripción": "Antiparasitario interno en tabletas",
     "Marca": "Marca 2",
     "Imagen": "medica002.jpg"},

    {"Id": "MED003",
     "Categoria": "Medicamentos",
     "Precio": "$34.700",
     "Stock": "9",
     "Descripción": "Vitaminas para fortalecimiento inmunológico",
     "Marca": "Marca 3",
     "Imagen": "medica003.jpg"},

    {"Id": "MED004",
     "Categoria": "Medicamentos",
     "Precio": "$17.900",
     "Stock": "20",
     "Descripción": "Shampoo hipoalergénico para gatos",
     "Marca": "Marca 4",
     "Imagen": "medica004.jpg"}
]

# Guardar como archivo JSON
with open("catalogo.json", "w", encoding="utf-8") as f:
    json.dump(catalogo, f, indent=4, ensure_ascii=False)

print("Archivo catalogo.json generado correctamente!")

