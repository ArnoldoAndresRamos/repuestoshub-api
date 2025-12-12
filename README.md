  GNU nano 7.2                                                                                                         README.md                                                                             

# RepuestosHub Backend (API)

Este repositorio contiene el código fuente del backend de
**RepuestosHub**, construido con **Django**.\
Está configurado para un despliegue rápido y portable utilizando
**Docker Compose**, lo que asegura que la aplicación se ejecute
consistentemente en cualquier entorno.

------------------------------------------------------------------------

## 🐳 Despliegue Rápido con Docker Compose

La aplicación se inicia con **Gunicorn**, y **NGINX** actúa como proxy
inverso.\
Todo se levanta con un solo comando.

### **Requisitos**

-   Tener **Docker** y **Docker Compose** instalados en la máquina de
    destino.

------------------------------------------------------------------------

## 1. Clonar el Repositorio

Primero, descarga el código y navega al directorio del proyecto:

``` bash
git clone https://github.com/ArnoldoAndresRamos/repuestoshub-api.git
cd repuestoshub-api
```

------------------------------------------------------------------------

## 2. Iniciar la Aplicación

Este comando lee el `docker-compose.yml`, construye las imágenes\
(instalando dependencias desde `requirements.txt`) e inicia los
servicios **web (Gunicorn/Django)** y **NGINX** en segundo plano.

``` bash
docker compose up -d
```

💡 **Nota:** La aplicación estará disponible en el **puerto 80** del
servidor host.

------------------------------------------------------------------------

## 3. Verificar el estado

Para confirmar que ambos contenedores (la API y NGINX) están corriendo
correctamente:

``` bash
docker compose ps
```

------------------------------------------------------------------------

## 📁 Estructura del Proyecto

-   **Dockerfile**: Define cómo construir la imagen de Python/Django.
-   **docker-compose.yml**: Orquesta los dos servicios principales (web
    y nginx).
-   **nginx/nginx.conf**: Archivo de configuración de NGINX adaptado
    para hacer proxy al contenedor `web:8000`.
-   **requirements.txt**: Lista de dependencias de Python.

