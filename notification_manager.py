import os
import smtplib

class NotificationManager:
    def __init__(self, price, departure_airport_code, arrival_airport_code, outbound_date, inbound_date):
        self._email = os.environ.get("ENV_USERNAME_GMAIL")
        self._password = os.environ.get("ENV_PASSWORD_GMAIL")
        self.price = price
        self.departure_airport_code = departure_airport_code
        self.arrival_airport_code = arrival_airport_code
        self.outbound_date = outbound_date
        self.inbound_date = inbound_date

    def send_mail(self, send_to):
        with smtplib.SMTP("smtp.gmail.com") as connection:
            connection.starttls()
            connection.login(user=self._email, password=self._password)
            connection.sendmail(
                from_addr=self._email,
                to_addrs=send_to,
                msg=f"Subject:LOW FLIGHT DEAL\n\nLow price alert! Only ${self.price} "
                    f"to fly\nfrom {self.departure_airport_code} to {self.arrival_airport_code},\n"
                    f"on {self.outbound_date} until {self.inbound_date}"
            )