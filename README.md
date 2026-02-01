# Emulador IoT - Extensión de Iluminancia para REMA

Este proyecto es una extensión para el sistema REMA que permite emular y medir la cantidad de luz (iluminancia/luminosidad) mediante sensores IoT. El sistema publica y recibe datos de sensores emulados de temperatura, humedad y luminosidad a través de MQTT.

## Descripción

El emulador consta de dos componentes principales:
- **Publicador (pub.py)**: Emula sensores IoT que envían datos de temperatura, humedad y luminosidad
- **Suscriptor (sub.py)**: Recibe los datos de los sensores

## Requisitos Previos

- Python 3.6 o superior
- Sistema operativo Linux (recomendado)
- Acceso a internet para conectarse al broker MQTT
- Credenciales válidas del sistema REMA (usuario y contraseña)

## Instalación en Linux

### Paso 1: Clonar el repositorio

```bash
git clone https://github.com/MariaAmor8/emulador-iot.git
cd emulador-iot
```

### Paso 2: Instalar Python y pip (si no están instalados)

```bash
# En distribuciones basadas en Debian/Ubuntu
sudo apt update
sudo apt install python3 python3-pip

# En distribuciones basadas en Red Hat/Fedora
sudo dnf install python3 python3-pip
```

### Paso 3: Instalar las dependencias

```bash
pip3 install -r requeriments.txt
```

O instalando directamente:

```bash
pip3 install paho-mqtt==1.6.1
```

### Paso 4: Verificar el certificado

Asegurarse de que el archivo `ca.crt` esté presente en el directorio del proyecto. Este certificado es necesario para la conexión TLS con el broker MQTT.

## Ejecución del Suscriptor (sub.py)

El suscriptor se encarga de recibir y mostrar los datos de los sensores en tiempo real.

### Paso 1: Preparar las credenciales

Se necesitan los siguientes datos:
- **Usuario**: Nombre de usuario del sistema REMA
- **Contraseña**: Contraseña del sistema REMA
- **Ciudad**: Ciudad en la que recide la persona

### Paso 2: Ejecutar el suscriptor

```bash
python3 sub.py --user USUARIO --passwd CONTRASEÑA --city CIUDAD
```

**Ejemplo:**

```bash
python3 sub.py --user juan.perez --passwd mipassword123 --city bogota
```

### Paso 3: Seleccionar modo de visualización

Al iniciar, el programa te preguntará:
```
Mostrar el registro completo de logs? [y/N]:
```

- Presionar `N` o `Enter` para ver solo los datos de los sensores
- Presionar `Y` para ver todos los logs de depuración

### Paso 4: Visualizar los datos

Una vez conectado, se deberían ver los datos:

```
Suscrito. Esperando datos...
temperatura: 23.5
humedad: 75.2
luminosidad: 1234.5 lux
```

### Detener el suscriptor

Para detener la ejecución, presiona `Ctrl + C`

## Ejecución del Publicador (pub.py)

Si se desea emular sensores y publicar datos:

```bash
python3 pub.py --user TU_USUARIO --passwd TU_CONTRASEÑA --city TU_CIUDAD
```

El publicador enviará datos aleatorios cada 2 segundos:
- **Temperatura**: entre 10°C y 30°C
- **Humedad**: entre 50% y 99%
- **Luminosidad**: entre 0 y 5000 lux

## Parámetros Opcionales

Ambos scripts aceptan el parámetro `--host` para especificar un broker MQTT diferente:

```bash
python3 sub.py --host otro-broker.ejemplo.com --user TUSUARIO --passwd CONTRASEÑA --city CIUDAD
```

Por defecto, se utiliza: `iotlab.virtual.uniandes.edu.co`

## Arquitectura MQTT

El sistema utiliza los siguientes topics:

- `temperatura/{ciudad}/{usuario}` - Datos de temperatura
- `humedad/{ciudad}/{usuario}` - Datos de humedad
- `luminosidad/{ciudad}/{usuario}` - Datos de iluminancia (luz)

## Estructura del Proyecto

```
emulador-iot/
├── pub.py              # Publicador de datos de sensores
├── sub.py              # Suscriptor de datos de sensores
├── ca.crt              # Certificado para conexión TLS
├── requeriments.txt    # Dependencias del proyecto
└── README.md           # Este archivo
```
