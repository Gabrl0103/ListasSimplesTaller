# Taller 22Clothes - Listas Simples Enlazadas

**Materia:** Estructuras de Datos  
**Docente:** Jhonatan Andres Mideros Narvaez  
**Semestre:** Cuarto - Marzo 17, 2026  

---

## Caso de Estudio: 22Clothes

Aplicacion de gestion de ropa exclusiva para 22Clothes.
Cada prenda/tarea es un **nodo** de una lista simple enlazada donde cada nodo
apunta al siguiente, formando el inventario lineal de ropa exclusiva.

---

## Estructura del Proyecto

```
taller_listas_simples/
│
├── main.py                        # Punto de entrada
│
├── models/
│   ├── __init__.py
│   ├── task_node.py               # Nodo de la lista enlazada (prendas)
│   └── task_list.py               # Lista simple enlazada (inventario)
│
├── controllers/
│   ├── __init__.py
│   └── task_controller.py         # Logica de negocio
│
├── views/
│   ├── __init__.py
│   └── main_view.py               # Interfaz grafica (tkinter)
│
└── README.md
```

---

## Requisitos

- Python 3.10 o superior
- `tkinter` (incluido por defecto en Python)

---

## Como ejecutar

```bash
python main.py
```

---

## Funcionalidades

- Agregar tareas/prendas con nombre y nivel de prioridad (Critica / Alta / Media / Baja)
- Marcar prendas como completadas/gestionadas
- Eliminar prendas de la lista
- Contador de estadisticas en tiempo real (Total / Pendientes / Completadas)
- Tareas precargadas de ejemplo al iniciar (ropa)

---

## Estructura de datos implementada

```
[Nodo 1] --> [Nodo 2] --> [Nodo 3] --> ... --> [Nodo N] --> None
 cabecera                                         ultimo
```

Cada `TaskNode` tiene:
- `title`    -> descripcion de la prenda/tarea
- `priority` -> nivel de importancia
- `status`   -> Pendiente / Completada
- `next`     -> referencia al siguiente nodo

