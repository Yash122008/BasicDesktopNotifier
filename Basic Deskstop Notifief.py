import getpass
import datetime
from plyer import notification

class main:
    def notification():
        username=getpass.getuser()
        current_time=datetime.datetime.now().strftime("%Y-%m-%d- %H:%M:%S")
        notification.notify(
            title=f"Hello,{username}",
            message=f"Have a Good Day,The  time is {current_time}",
            app_name='Deskstop Notifier',
            timeout=10

        )


if __name__=="__main__":
    main.notification()
        