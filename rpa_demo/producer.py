import sys, json, pika
from rpa_demo.config import cfg, RABBIT_HOST, RABBIT_USER, RABBIT_PASS

def main():
    brand = sys.argv[1] if len(sys.argv) > 1 else "test_brand"
    conn = pika.BlockingConnection(pika.ConnectionParameters(
        host=RABBIT_HOST, virtual_host=cfg["rabbit_vhost"],
        credentials=pika.PlainCredentials(RABBIT_USER, RABBIT_PASS)))
    ch = conn.channel()
    ch.queue_declare(queue=cfg["queue"], durable=True)
    ch.basic_publish(exchange="", routing_key=cfg["queue"], body=json.dumps({"brand": brand}))
    print(f"sent {brand} → vhost={cfg['rabbit_vhost']} queue={cfg['queue']}")
    conn.close()

if __name__ == "__main__":
    main()