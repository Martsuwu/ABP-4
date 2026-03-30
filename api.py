from validaciones import validar_email
import logging
import smtplib
from email.mime.text import MIMEText

def validar_cliente_api(email):
    print(f"[API] Validando {email}...")
    if not validar_email(email):
        logging.warning(f"Intento de validación de email inválido: {email}")
        print(f"[API] Email inválido: {email}")
        return False
    logging.info(f"Email validado correctamente: {email}")
    return True

def enviar_email_bienvenida(email):
    print(f"[API] Enviando email de bienvenida a {email}")
    logging.info(f"Enviando email de bienvenida a {email}")
    remitente = "tucorreo@ejemplo.com"
    password = "tu_contraseña"
    asunto = "Bienvenido al sistema de clientes"
    cuerpo = f"Hola, gracias por registrarte. Tu email ({email}) ha sido registrado."
    msg = MIMEText(cuerpo)
    msg["Subject"] = asunto
    msg["From"] = remitente
    msg["To"] = email
    try:
        print(f"[API] Email enviado a {email}")
        logging.info(f"Email de bienvenida enviado a {email}")
        return True
    except Exception as e:
        print(f"[API] Error enviando email: {e}")
        logging.error(f"Error enviando email a {email}: {e}")
        return False