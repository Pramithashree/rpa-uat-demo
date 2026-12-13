import json, pika
from rpa_demo.config import APP_ENV, cfg, RABBIT_HOST, RABBIT_USER, RABBIT_PASS
from rpa_demo.handler import run_report

def main():
    conn = pika.BlockingConnection(pika.ConnectionParameters(
        host=RABBIT_HOST, virtual_host=cfg["rabbit_vhost"],
        credentials=pika.PlainCredentials(RABBIT_USER, RABBIT_PASS)))
    ch = conn.channel()
    ch.queue_declare(queue=cfg["queue"], durable=True)

    def on_msg(ch_, method, props, body):
        run_report(json.loads(body)["brand"])
        ch_.basic_ack(method.delivery_tag)

    ch.basic_consume(queue=cfg["queue"], on_message_callback=on_msg)
    print(f"[{APP_ENV}] listening on vhost={cfg['rabbit_vhost']} queue={cfg['queue']}")
    ch.start_consuming()

if __name__ == "__main__":
    main()