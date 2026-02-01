import ssl
import json
import paho.mqtt.client as mqtt
import argparse

parser = argparse.ArgumentParser(description='IOT Sensor Emulator - Subscriber')
parser.add_argument("--host", type=str, default="iotlab.virtual.uniandes.edu.co", help="MQTT Host")
parser.add_argument("--user", type=str, required=True, help="MQTT User")
parser.add_argument("--passwd", type=str, required=True, help="MQTT Password")
parser.add_argument("--city", type=str, required=True, help="MQTT City")

args = parser.parse_args()

def ask_show_logs() -> bool:
    ans = input("Mostrar el registro completo de logs? [y/N]: ").strip().lower()
    return ans in ("y", "yes", "s", "si")

show_logs = ask_show_logs()

# Client ID único
client = mqtt.Client(client_id=f"sub-{args.user}", clean_session=True)


topic_temp = f"temperatura/{args.city}/{args.user}"
topic_hum  = f"humedad/{args.city}/{args.user}"
topic_lux  = f"luminosidad/{args.city}/{args.user}"

# Callbacks 
def on_connect(client, userdata, flags, rc):
    if show_logs:
        print(f"[CONNECT] rc={rc} flags={flags}")

    if rc != 0:
        print(f"Error: no se pudo conectar al broker (rc={rc}).")
        return

    # Suscripción
    client.subscribe(topic_temp, qos=1)
    client.subscribe(topic_hum, qos=1)
    client.subscribe(topic_lux, qos=1)

    if show_logs:
        print(f"[SUBSCRIBE] {topic_temp}")
        print(f"[SUBSCRIBE] {topic_hum}")
        print(f"[SUBSCRIBE] {topic_lux}")
    else:
        print("Suscrito. Esperando datos...")

def on_subscribe(client, userdata, mid, granted_qos):
    if show_logs:
        print(f"[SUBSCRIBED] mid={mid} granted_qos={granted_qos}")

def on_message(client, userdata, msg):
    payload_str = msg.payload.decode("utf-8", errors="replace")

    # Logs
    if show_logs:
        retained = "RETAINED" if getattr(msg, "retain", False) else "LIVE"
        print(f"[MSG] ({retained}) topic={msg.topic} payload={payload_str}")
        return

    # Salida
    try:
        data = json.loads(payload_str)
        value = data.get("value")
        unit = data.get("unit", "")

        if msg.topic.startswith("temperatura/"):
            print(f"temperatura: {value}")
        elif msg.topic.startswith("humedad/"):
            print(f"humedad: {value}")
        elif msg.topic.startswith("luminosidad/"):
            unit = unit if unit else "lux"
            print(f"luminosidad: {value} {unit}")
        else:
           
            print(f"{msg.topic}: {value}")

    except Exception:
        print(f"{msg.topic}: {payload_str}")

def on_disconnect(client, userdata, rc):
    if show_logs:
        print(f"[DISCONNECT] rc={rc}")

def on_log(client, userdata, level, buf):
    if show_logs:
        print(f"[LOG] buf={buf}")

# TLS y Auth
client.tls_set(
    ca_certs="ca.crt",
    tls_version=ssl.PROTOCOL_TLSv1_2,
    cert_reqs=ssl.CERT_NONE
)
client.username_pw_set(args.user, args.passwd)

# Asignar callbacks
client.on_connect = on_connect
client.on_subscribe = on_subscribe
client.on_message = on_message
client.on_disconnect = on_disconnect
client.on_log = on_log

# Run 
client.connect(args.host, 8082, 60)
client.loop_forever()