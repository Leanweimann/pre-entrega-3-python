# Datos del autor
perfil_autor = {
    "nombre": "Leandro",
    "bio": "Programador y creador de contenido",
    "especialidad": "Python",
    "redes_sociales": ["@leandro"]
}

# Estados posibles
estados_post = ("borrador", "publicado", "archivado")

# Etiquetas del blog
etiquetas_blog = {"Python", "Programacion", "Web", "Backend"}

# Posts del blog
posts = [
    {
        "id": 1,
        "titulo": "Primeros pasos con Python",
        "contenido": "Aprendiendo los conceptos basicos de Python.",
        "autor": perfil_autor,
        "tags": ["Python", "Principiantes"],
        "estado": "publicado"
    },
    {
        "id": 2,
        "titulo": "Que es un programa",
        "contenido": "Una introduccion a la programacion.",
        "autor": perfil_autor,
        "tags": ["Programacion", "Python"],
        "estado": "borrador"
    },
    {
        "id": 3,
        "titulo": "Introduccion al desarrollo web",
        "contenido": "Conceptos basicos del desarrollo web.",
        "autor": perfil_autor,
        "tags": ["Web", "Backend"],
        "estado": "publicado"
    }
]


# Bucle principal del programa
while True:

    print("\n--- MENU DEL BLOG ---")
    print("1. Ver todos los posts")
    print("2. Buscar por titulo")
    print("3. Filtrar por tag")
    print("4. Salir")

    opcion = input("Elegí una opción: ")

    # Opción 1: mostrar todos los posts
    if opcion == "1":

        print("\nPosts disponibles:")

        for post in posts:
            print(f"- {post['titulo']} | Autor: {post['autor']['nombre']}")

    # Opción 2: buscar por título
    elif opcion == "2":

        busqueda = input("Buscar por titulo: ").lower()

        for post in posts:
            if busqueda in post["titulo"].lower():
                print(f"- {post['titulo']} | Autor: {post['autor']['nombre']}")

    # Opción 3: filtrar por tag
    elif opcion == "3":

        tag_buscado = input("Buscar por tag: ").lower()

        for post in posts:
            for tag in post["tags"]:
                if tag_buscado == tag.lower():
                    print(f"- {post['titulo']}")
                    break

    # Opción 4: salir
    elif opcion == "4":

        print("Gracias por usar el sistema del blog. ¡Hasta luego!")
        break

    # Opción inválida
    else:

        print("Opción inválida, intenta de nuevo")
        