import sys

def generar_docker_compose(archivo_salida, cantidad_clientes):
    contenido = """name: tp0
services:
  server:
    container_name: server
    image: server:latest
    entrypoint: python3 /main.py
    environment:
      - PYTHONUNBUFFERED=1
      - LOGGING_LEVEL=DEBUG
    networks:
      - testing_net
    volumes:
      - ./server/config.ini:/config.ini 
"""
    
    for i in range(1, cantidad_clientes + 1):
        cliente = f"""  client{i}:
    container_name: client{i}
    image: client:latest
    entrypoint: /client
    environment:
      - CLI_ID={i}
      - CLI_LOG_LEVEL=DEBUG
    networks:
      - testing_net
    depends_on:
      - server
    volumes:
      - ./client/config.yaml:/config.yaml 
"""
        contenido += cliente


    contenido += """networks:
  testing_net:
    ipam:
      driver: default
      config:
        - subnet: 172.25.125.0/24
"""
    
    with open(archivo_salida, 'w') as f:
        f.write(contenido)
    
    print(f"Generado {archivo_salida} con {cantidad_clientes} clientes")

def main():
    archivo_salida = sys.argv[1]

    try:
        cantidad_clientes = int(sys.argv[2])
        if cantidad_clientes < 1:
            raise ValueError("La cantidad debe ser al menos 1")
    except ValueError as e:
        print(f"Error: El segundo parámetro debe ser un número entero positivo: {e}")
        sys.exit(1)

    generar_docker_compose(archivo_salida, cantidad_clientes)

if __name__ == "__main__":
    main()