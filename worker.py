import pika

def callback(ch, method, properties, body):
    print("Evento:", body.decode())

connection = pika.BlockingConnection(pika.ConnectionParameters('rabbitmq'))
channel = connection.channel()
channel.queue_declare(queue='reservas')

channel.basic_consume(queue='reservas', on_message_callback=callback, auto_ack=True)

print("Worker activo...")
channel.start_consuming()