import csv
import json
import time
import paho.mqtt.client as mqtt

# --- 설정 ---
CSV_FILE = 'test_data'  # 파일 경로
MQTT_BROKER = "192.168.1.100"
MQTT_TOPIC = "iot/data"
# 초당 전송량 조절 (1,200건 테스트 시 0.0008)
DELAY = 0.01

client = mqtt.Client()
client.connect(MQTT_BROKER, 1883, 60)
client.loop_start()

try:
    with open(FILE_PATH, mode='r', encoding='utf-8') as f:
        # delimiter='#' 를 추가하여 샵으로 구분하도록 설정
        reader = csv.DictReader(f, delimiter='#')

        for row in reader:
            # '#'으로 잘린 데이터들이 row 상에 딕셔너리로 들어옵니다.
            message = json.dumps(row)

            # MQTT 전송
            client.publish(MQTT_TOPIC, message)
            print(f"전송 완료: {message}")

            time.sleep(DELAY)

except Exception as e:
    print(f"오류 발생: {e}")
finally:
    client.loop_stop()
    client.disconnect()