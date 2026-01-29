# 🎟️ Sistema de Gestión de Eventos y Reservas
Un sistema CRUD completo desarrollado en Python para la gestión de eventos y reservas, diseñado como proyecto educativo para cursos de programación orientada a objetos.


✨ "No se trata de escribir código, sino de resolver problemas"
Desarrollado con ❤️ para la educación en programación.

# 📋 Descripción
Esta aplicación de consola permite gestionar eventos y sus respectivas reservas, implementando conceptos fundamentales de programación orientada a objetos, patrones de diseño y buenas prácticas de desarrollo.

# 🏗️ Arquitectura del Proyecto

```
root/
├── models/           # Entidades del dominio
│   ├── evento.py     # Clase Evento
│   └── reserva.py    # Clase Reserva
├── db/               # Capa de datos
│   └── fakeDb.py     # Base de datos en memoria
├── service/          # Lógica de negocio
│   ├── service.py    # Clase base Service
│   ├── eventoService.py  # Servicio de eventos
│   └── reservaService.py # Servicio de reservas
├── ui/               # Interfaz de usuario
│   ├── menu_evento.py    # Menú de eventos
│   └── menu_reserva.py   # Menú de reservas
├── utils/            # Utilidades
│   ├── utils.py      # Funciones validadoras
│   └── messeges.py   # Clase para mensajes con color
├── main.py           # Punto de entrada
└── README.md         # Este archivo
```

# 🛠️ Instalación y Uso
### Requisitos
- Python 3.10 o superior
- Visial Studio Code o IDE apropiado

### Ejecución

## Árbol de Conceptos Didácticos

```bash 
# Clonar el repositorio
git clone [url-del-repositorio]
cd eventos-app ( o root del proyecto)

# Ejecutar la aplicación
python main.py
```

### Uso Básico
1. Iniciar la aplicación: python main.py

2. Seleccionar Menú de Eventos para gestionar eventos

3. Seleccionar Menú de Reservas para gestionar reservas

4. Seguir las instrucciones en pantalla



# 📖 Guía de Aprendizaje
### Para Estudiantes
Este proyecto está diseñado para aprender:

### Nivel Básico
✅ Clases y objetos en Python

✅ Métodos y atributos

✅ Listas y estructuras de datos

### Nivel Intermedio
✅ Herencia y polimorfismo

✅ Decoradores @classmethod

✅ Manejo de excepciones

✅ Validación de datos

### Nivel Avanzado
✅ Patrones de diseño

✅ Arquitectura en capas

✅ Relaciones entre entidades

✅ Gestión de estado

## Ejercicios Propuestos
Extender funcionalidad: Agregar sistema de usuarios

Mejorar persistencia: Guardar datos en archivo JSON

Agregar reportes: Generar estadísticas de reservas

Implementar tests: Crear pruebas unitarias

Mejorar UI: Por ejemplo, gregar más opciones de filtrado

## 🎯 Objetivos Pedagógicos
### Conceptuales
- Comprender la programación orientada a objetos
- Aplicar patrones de diseño en contextos reales
- Entender la separación de responsabilidades
- Manejar relaciones entre entidades

### Prácticos
- Desarrollar aplicaciones modulares
- Implementar validaciones robustas
- Crear interfaces de usuario en consola
- Gestionar el ciclo de vida de datos

### Profesionales
- Seguir buenas prácticas de codificación
- Documentar proyectos adecuadamente
- Planificar arquitectura de software
- Tomar decisiones técnicas fundamentadas

## 🤖 Uso Responsable de IA
Este proyecto enfatiza el aprendizaje fundamentado:

#### ✅ Usos Apropiados de IA
Refactorización de código ya comprendido

- Generación de documentación

- Sugerencias de mejoras arquitectónicas

- Ayuda con sintaxis específica

#### ❌ Usos No Recomendados
- Generar código para conceptos no entendidos

- Reemplazar la práctica de resolución de problemas

- Sustituir el proceso de debugging

- Evitar la comprensión de algoritmos

Filosofía: "Primero comprende, luego automatiza"



## 👥 Contribuciones
Este proyecto es educativo, pero las contribuciones son bienvenidas:



📝 Licencia
Este proyecto está bajo la Licencia MIT - ver el archivo LICENSE para detalles.

## 🙏 Agradecimientos
- Estudiantes que probaron y mejoraron el proyecto

- Comunidad Python por las mejores prácticas

- Educadores que inspiran a aprender programación


# Arbol de Conceptos

```
PYTHON OOP - GESTIÓN DE EVENTOS Y RESERVAS
│
├── 🏗️ **ESTRUCTURA DEL PROYECTO (File Organization)**
│   ├── Organización modular (separación por responsabilidades)
│   ├── Importación relativa vs absoluta
│   ├── Gestión de paths con sys.path y Path
│   └── Estructura típica MVC/MVCS
│
├── 🎯 **PROGRAMACIÓN ORIENTADA A OBJETOS (Core Concepts)**
│   │
│   ├── 📦 **CLASES Y OBJETOS**
│   │   ├── Clase como molde (Evento, Reserva)
│   │   ├── Instancia como objeto concreto (evento_rock)
│   │   ├── Constructor __init__()
│   │   ├── Representación __str__()
│   │   └── Atributos de instancia vs clase
│   │
│   ├── 🔧 **MÉTODOS ESPECIALES**
│   │   ├── Métodos de instancia (self)
│   │   ├── @classmethod (cls) → Acceso a nivel clase
│   │   ├── @staticmethod → Funciones utilitarias
│   │   └── Métodos mágicos (__init__, __str__)
│   │
│   ├── 🧬 **HERENCIA**
│   │   ├── Service como clase base
│   │   ├── EventoService y ReservaService heredan
│   │   ├── Reutilización de código (CRUD operations)
│   │   └── Sobreescritura de métodos
│   │
│   └── 🏢 **ENCAPSULAMIENTO Y ABSTRACCIÓN**
│       ├── Ocultar complejidad (Service abstracto)
│       ├── Interfaz pública (métodos públicos)
│       └── Separación de responsabilidades
│
├── 🗃️ **PATRONES DE DISEÑO**
│   │
│   ├── 🔌 **SERVICE PATTERN**
│   │   ├── Capa intermedia entre datos y UI
│   │   ├── Lógica de negocio centralizada
│   │   └── EventoService, ReservaService
│   │
│   ├── 🏭 **FACTORY PATTERN (implícito)**
│   │   ├── Creación centralizada de objetos
│   │   ├── Service.crear() como fábrica
│   │   └── Asignación automática de IDs
│   │
│   ├── 📋 **REPOSITORY PATTERN**
│   │   ├── fakeDb.py como repositorio
│   │   ├── Abstracción del almacenamiento
│   │   └── Fácil migración a BD real
│   │
│   └── 🎨 **MVC/MVCS**
│       ├── Modelos (Evento, Reserva)
│       ├── Vistas (MenuEvento, MenuReserva)
│       ├── Controladores/Servicios (EventoService)
│       └── Separación clara de capas
│
├── 💾 **GESTIÓN DE DATOS**
│   │
│   ├── 🗄️ **PERSISTENCIA EN MEMORIA**
│   │   ├── Listas como almacenamiento temporal
│   │   ├── Variables globales como "base de datos"
│   │   └── Simulación de CRUD operations
│   │
│   ├── 🔢 **GESTIÓN DE IDs**
│   │   ├── Auto-incremento manual
│   │   ├── get_last_id() para secuencia
│   │   └── Relaciones entre entidades (evento_id en Reserva)
│   │
│   └── 🔗 **RELACIONES ENTRE ENTIDADES**
│       ├── Reserva → Evento (foreign key conceptual)
│       ├── Validación de integridad referencial
│       └── Cupos disponibles = cupo_maximo - sum(reservas)
│
├── 🎮 **INTERFAZ DE USUARIO (CLI)**
│   │
│   ├── 📱 **MENÚS INTERACTIVOS**
│   │   ├── Navegación jerárquica
│   │   ├── Validación de entradas
│   │   ├── Clear screen (\033c)
│   │   └── Experiencia de usuario en consola
│   │
│   ├── 🎨 **FORMATO Y COLORES**
│   │   ├── ANSI escape codes (\033[31m)
│   │   ├── Clase Message como utilidad
│   │   ├── Categorización visual (error, warning, ok)
│   │   └── Mejora de legibilidad
│   │
│   └── 🔄 **FLUJO DE CONTROL**
│       ├── Recursividad en menús (main() llamándose)
│       ├── Manejo de excepciones básico
│       ├── Confirmaciones antes de acciones
│       └── Volver al menú principal
│
├── ✅ **VALIDACIÓN Y SEGURIDAD**
│   │
│   ├── 🛡️ **VALIDACIÓN DE DATOS**
│   │   ├── Módulo utils.py con funciones validadoras
│   │   ├── Validaciones reutilizables
│   │   ├── Separación de lógica de validación
│   │   └── Mensajes de error específicos
│   │
│   ├── 📅 **VALIDACIÓN DE FECHAS**
│   │   ├── Formato DD/MM/YYYY
│   │   ├── Uso de datetime para validación
│   │   ├── Fechas futuras (no pasadas)
│   │   └── Manejo de excepciones con try-catch
│   │
│   ├── ✉️ **VALIDACIÓN DE EMAIL**
│   │   ├── Expresiones regulares básicas
│   │   ├── Pattern matching con re module
│   │   └── Validación de formato estándar
│   │
│   └── 🔢 **VALIDACIÓN DE NÚMEROS**
│       ├── Conversión segura (int, float)
│       ├── Rango de valores (cupo > 0)
│       └── Manejo de ValueError
│
├── ⚙️ **OPERACIONES CRUD**
│   │
│   ├── ➕ **CREATE (Crear)**
│   │   ├── Input de usuario → objeto
│   │   ├── Asignación automática de ID
│   │   ├── Validación antes de guardar
│   │   └── Confirmación de creación
│   │
│   ├── 📖 **READ (Leer/Listar)**
│   │   ├── Listar todos (listar_eventos())
│   │   ├── Búsqueda por ID (buscar_por_id())
│   │   ├── Búsqueda por criterio (reservas por evento)
│   │   └── Formateo para visualización
│   │
│   ├── ✏️ **UPDATE (Actualizar)**
│   │   ├── Selección por ID
│   │   ├── Actualización parcial (solo algunos campos)
│   │   ├── Validación de campos a modificar
│   │   └── Confirmación de cambios
│   │
│   └── ❌ **DELETE (Eliminar)**
│       ├── Búsqueda antes de eliminar
│       ├── Confirmación explícita
│       ├── Manejo de relaciones (qué pasa con reservas)
│       └── Mensaje de éxito/error
│
├── 🔄 **CONTROL DE FLUJO AVANZADO**
│   │
│   ├── 🎰 **MATCH-CASE (Python 3.10+)**
│   │   ├── Alternativa moderna a if-elif-else
│   │   ├── Pattern matching para opciones de menú
│   │   ├── Más legible para múltiples casos
│   │   └── _ como caso por defecto
│   │
│   ├── ♻️ **RECURSIVIDAD**
│   │   ├── Menús que se llaman a sí mismos
│   │   ├── Retorno al menú anterior
│   │   ├── Control de profundidad implícito
│   │   └── Alternative: loops while tradicionales
│   │
│   └── 🚨 **MANEJO DE EXCEPCIONES**
│       ├── Try-except para input inválido
│       ├── Excepciones específicas vs genéricas
│       ├── Mensajes de error amigables
│       └── Continuación del flujo después de errores
│
├── 📊 **CONCEPTOS DE NEGOCIO IMPLEMENTADOS**
│   │
│   ├── 🎟️ **GESTIÓN DE CUPOS**
│   │   ├── Cupo máximo por evento
│   │   ├── Control de disponibilidad
│   │   ├── Reservas no exceden cupo
│   │   └── Cálculo de lugares disponibles
│   │
│   ├── 📋 **RESERVAS ASOCIADAS**
│   │   ├── Relación N:1 (muchas reservas → 1 evento)
│   │   ├── Foreign key conceptual (evento_id)
│   │   ├── Integridad referencial manual
│   │   └── Validación de existencia de evento
│   │
│   └── 👥 **GESTIÓN DE CLIENTES**
│       ├── Datos básicos (nombre, email)
│       ├── Múltiples reservas por cliente posible
│       ├── No duplicación innecesaria de datos
│       └── Información de contacto
│
└── 🎯 **BUENAS PRÁCTICAS DEMOSTRADAS**
    │
    ├── 📁 **ORGANIZACIÓN DE CÓDIGO**
    │   ├── Módulos por responsabilidad
    │   ├── Nombres descriptivos
    │   ├── Comentarios TODO para desarrollo
    │   └── Separación clara de capas
    │
    ├── 🔄 **REUTILIZACIÓN DE CÓDIGO**
    │   ├── Service como clase base reusable
    │   ├── Validadores en módulo aparte
    │   ├── Clase Message para todo el proyecto
    │   └── Funciones helper
    │
    ├── 🧪 **SIMPLICIDAD Y DIDÁCTICA**
    │   ├── Fake database para demostración
    │   ├── Sin dependencias externas
    │   ├── Código auto-contenido
    │   └── Fácil de entender y modificar
    │
    └── 🚀 **ESCALABILIDAD CONCEPTUAL**
        ├── Fácil migración a base de datos real
        ├── Posible agregar nuevas entidades
        ├── Estructura preparada para crecimiento
        └── Separación que permite testing
```
