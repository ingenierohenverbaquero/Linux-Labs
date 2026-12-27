## Ejercicio 2 - Auditoría de seguridad
Escenario: el jefe de TI sospecha accesos no autorizados y pide revisar y asegurar el servidor.

### 1. Crear usuario auditor con su carpeta personal:
```bash
sudo useradd -m auditor
```

### 2. Asignar contraseña al usuario auditor:
```bash
sudo passwd auditor
```

### 3. Crear carpeta reportes/:
```bash
sudo mkdir /home/auditor/reportes
```

### 4. Asignar permisos a la carpeta reportes/:
```bash
sudo chmod 740 /home/auditor/reportes
```

### 5. Crear archivo auditoria.txt con mensaje:
```bash
echo "Auditoria iniciada por vboxuser - fecha: 22/03/2026" | sudo tee /home/auditor/reportes/auditoria.txt
```

### 6. Asignar la carpeta y el archivo al auditor:
```bash
sudo chown -R auditor:auditor /home/auditor/reportes
```

**Por qué hace falta:** la carpeta se creó con sudo y quedó a nombre de root.
Si solo se cambia el dueño del archivo, el auditor no puede entrar a la carpeta para leerlo.

### 7. Corregir permisos del archivo (texto no necesita ejecución):
```bash
sudo chmod 640 /home/auditor/reportes/auditoria.txt
```

### 8. Verificar permisos y dueño:
```bash
sudo ls -la /home/auditor/reportes/
sudo -u auditor cat /home/auditor/reportes/auditoria.txt
```

### 9. Revisar intentos fallidos en auth.log:
```bash
sudo tail /var/log/auth.log
```
(buscar líneas con "authentication failure" - indican intentos fallidos de contraseña)

### 10. Reiniciar Apache y verificar que quedó activo:
```bash
sudo systemctl restart apache2
sudo systemctl status apache2
```
(debe mostrar "active (running)")

## Corrección
En la primera versión solo cambiaba el dueño de auditoria.txt, y el auditor no podía abrirlo.
