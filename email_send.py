import sys
import smtplib
from email.message import EmailMessage

import pika


def main():
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(host='localhost')
    channel = connection.channel()
    channel.queue_declare(queue='emails')
    channel.basic_qos(prefetch_count=1)
    channel.basic_consume(queue='emails', on_message_callback=on_request)
    channel.start_consuming()


def on_request(ch, method, props, body):
    msg = body
    email = props.email_user
    code = props.email_code
    send_email(msg, email, code)
    ch.basic_ack(delivery_tag=method.delivery_tag)


def send_email(msg: str, email: str, code: str):
    pass
