if [ $# -ne 2 ]; then
    echo "Uso: $0 <archivo_salida> <cantidad_clientes>"
    echo "Ejemplo: $0 docker-compose-dev.yaml 5"
    exit 1
fi

echo "Nombre del archivo de salida: $1"
echo "Cantidad de clientes: $2"

python3 generar.py "$1" "$2"

if [ $? -eq 0 ]; then
    echo "Archivo generado exitosamente: $1"
else
    echo "Ocurrió un error"
    exit 1
fi