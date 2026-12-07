from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.db.models.signals import post_save
from django.dispatch.dispatcher import receiver


@receiver(post_save,sender=User)
def send_notification(sender,instance,created,**kwargs):
    if created:
        send_mail(subject='USER REGISTRATION CONFIRMATION',
                  message='THANK YOU FOR CREATING USER ACCOUNT',
                  from_email='vaishnavik0605@gmail.com',
                  recipient_list=[instance.email],
                  fail_silently=False)

        from twilio.rest import Client


        from dotenv import load_dotenv
        load_dotenv()
        import os
        account_sid=os.getenv('account_sid')
        auth_token=os.getenv('auth_token')


        client = Client(account_sid, auth_token)
        message = client.messages.create(
            to="+918129360565",
            from_="+17372212163",
            body="sms_appointment_reminders",
        )
        print(message.sid)

