# Trabajo 16: Extendiendo el modelo

En este trabajo tenemos que modificar el módulo "Contactos" para poder añadir una pestaña que nos permita ver el nivel de confianza y su signo zodiacal chino.

## Archivos utilizados
Lo primero que hicimos fue un `scaffold`, como en la tarea anterior, para crear los archivos que necesitamos para hacer el módulo.

Al igual que la tarea 15, nos fijamos primordialmente en las siguientes carpetas:
* **models/zodiaco_models.py**: Para marcar el funcionamiento del módulo. En este caso hicimos 3 clases: `ResPartner` donde tenemos instanciados las variables (columnas en la tabla), `_compute_fidelidad`, la cual depende de la columna "código", instanciamos los diferentes niveles de fidelidad y, por último, `_compute_animal` que contiene la lista de animales y el cálculo que hace para definir el animal.
* **views/zodiaco_views.xml**: Con todo lo que introducimos en nuestro archivo que se encuentra en la carpeta `models`, ya podemos crear la parte gráfica que mostrará los datos con este código.
* **Security**: La base de datos que se conecta directamente con la aplicación "Contactos".

## En Odoo
Después de crear la base de datos e iniciar sesión en Odoo, tenemos que activar el "Modo de desarrollador" para recargar las aplicaciones que tenemos. Una vez hecho esto, solo tenemos que buscar nuestro módulo y ahí estará

<img width="1280" height="433" alt="Captura de pantalla 2026-02-14 193703" src="https://github.com/user-attachments/assets/250b6400-5821-48b0-8b02-9d630389627f" />

<img width="1280" height="614" alt="Captura de pantalla 2026-02-14 193748" src="https://github.com/user-attachments/assets/ad23f701-dd49-4f1c-bf65-d443a5d6820a" />

Cuando lo activemos, no va a aparecer como el módulo que hicimos en el trabajo anterior, sino que solo hará cambios en la aplicación de "Contactos". Lo podremos apreciar porque habrá una pestaña nueva dentro de la información del personal.

<img width="1280" height="920" alt="Captura de pantalla 2026-02-14 195520" src="https://github.com/user-attachments/assets/a620b15d-6953-4144-a678-d92737f654e4" />

<img width="1280" height="920" alt="Captura de pantalla 2026-02-14 195529" src="https://github.com/user-attachments/assets/0a2ce512-3412-4d70-b8b6-4d5976c6a2c9" />

<img width="1280" height="920" alt="Captura de pantalla 2026-02-14 195535" src="https://github.com/user-attachments/assets/44cf804f-2f9d-4dd4-b2e1-2db603ab9177" />

Si volvemos a la lista de contactos y pulsamos en el botón de cambiar vista, aparecerá así:

<img width="1280" height="363" alt="Captura de pantalla 2026-02-14 195711" src="https://github.com/user-attachments/assets/22079e12-b8ff-4af0-a2d8-31b6daf413c4" />