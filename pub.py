import ssl
import json
import paho.mqtt.client as mqtt
from random import uniform
import time
import argparse

parser = argparse.ArgumentParser(description='IOT Sensor Emulator')
parser.add_argument("--host", type=str,
                    default="iotlab.virtual.uniandes.edu.co", help="MQTT Host")
parser.add_argument("--user", type=str, required=True, help="MQTT User")
parser.add_argument("--passwd", type=str, required=True, help="MQTT Password")
parser.add_argument("--city", type=str, required=True, help="MQTT City")

args = parser.parse_args()

def ask_show_logs() -> bool:
    ans = input("Mostrar el registro completo de logs? [y/N]: ").strip().lower()
    return ans in ("y", "yes", "s", "si")

show_logs = ask_show_logs()

client = mqtt.Client()

# Callbacks de depuración
if show_logs:
    def on_connect(client, userdata, flags, rc):
        print(f"[CONNECT] rc={rc} flags={flags}")

    def on_disconnect(client, userdata, rc):
        print(f"[DISCONNECT] rc={rc}")

    def on_log(client, userdata, level, buf):
        print(f"[LOG] buf={buf}")

    client.on_connect = on_connect
    client.on_disconnect = on_disconnect
    client.on_log = on_log

# TLS y auth
client.tls_set(
    ca_certs='ca.crt',
    tls_version=ssl.PROTOCOL_TLSv1_2,
    cert_reqs=ssl.CERT_NONE
)
client.username_pw_set(args.user, args.passwd)

# Conexión
client.connect(args.host, 8082, 60)

# Loop de red
client.loop_start()
time.sleep(1)

while True:
    topic1 = "temperatura/{}/{}".format(args.city, args.user)
    topic2 = "humedad/{}/{}".format(args.city, args.user)
    topic3 = "iluminancia/{}/{}".format(args.city, args.user)

    value1 = float(round(uniform(10, 30), 1))
    value2 = float(round(uniform(50, 99), 1))
    value3 = float(round(uniform(0, 5000), 1))  # lux

    payload1 = json.dumps({"value": value1})
    payload2 = json.dumps({"value": value2})
    payload3 = json.dumps({"value": value3})

    # Publicacion
    client.publish(topic1, payload1, qos=1, retain=True)
    client.publish(topic2, payload2, qos=1, retain=True)
    client.publish(topic3, payload3, qos=1, retain=True)

    print(topic1 + ": " + payload1)
    print(topic2 + ": " + payload2)
    print(topic3 + ": " + payload3 + "\n")

    time.sleep(2)
