import logging
import smtplib
from email.mime.text import MIMEText
from email.header import Header


logging.basicConfig(
    filename='crawler.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def log_info(msg):
    logging.info(msg)

def log_error(msg):
    logging.error(msg)

# 邮件发送
def send_email(subject, content):
    sender = "210181962@qq.com"
    receivers = ["1429711759@qq.com"]
    password = "xthnwfxofiucbiga"

    msg = MIMEText(content, 'plain', 'utf-8')
    msg['From'] = Header(sender)
    msg['To'] = Header(",".join(receivers))
    msg['Subject'] = Header(subject, 'utf-8')

    try:
        smtp = smtplib.SMTP_SSL("smtp.qq.com", 465)
        smtp.login(sender, password)
        smtp.sendmail(sender, receivers, msg.as_string())
        smtp.quit()
        return True
    except:
        return False
