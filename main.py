import json
import time
from awscrt import mqtt
from awsiot import mqtt_connection_builder

ENDPOINT = "asg718s7yhu2n-ats.iot.eu-west-2.amazonaws.com"

ROOT_CA = "AmazonRootCA1.pem"
CERT = "device.pem.crt"
KEY = "device.private.pem.key"

PSN = "sdfs23212sdd321231ad"
TOPIC = f"gsmb/psn/{PSN}/telemetry"
#thingname = "psn-dfgdgf23212sdd321231wer"
#TOPIC = f"gsmb/{thingname}/telemetry"

payload = {
  "socPct": 16,
  "voltageV": 3.3,
  "currentA": 0.1,
  "cell1": {"voltageV": 3.47, "currentA": 0.1},
  "cell2": {"voltageV": 3.47, "currentA": 0.1},
  "cell3": {"voltageV": 3.47, "currentA": 0.1},
  "cell4": {"voltageV": 3.47, "currentA": 0.1},
  "cell5": {"voltageV": 3.47, "currentA": 0.1},
  "cell6": {"voltageV": 3.47, "currentA": 0.1},
  "cell7": {"voltageV": 3.47, "currentA": 0.1},
  "sensor1": 26.4,
  "sensor2": 27.1,
}

def main():
    mqttc = mqtt_connection_builder.mtls_from_path(
        endpoint=ENDPOINT,
        cert_filepath=CERT,
        pri_key_filepath=KEY,
        ca_filepath=ROOT_CA,
        client_id=f"py-psn-pub-{PSN}-{int(time.time())}",
        clean_session=True,
        keep_alive_secs=30,
    )

    mqttc.connect().result()
    print("Connected")

    mqttc.publish(TOPIC, json.dumps(payload), mqtt.QoS.AT_LEAST_ONCE)
    print(f"Published to {TOPIC}")
    print(json.dumps(payload, indent=2))

    mqttc.disconnect().result()
    print("Done")

if __name__ == "__main__":
    main()