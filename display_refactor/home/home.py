from core.applet import Applet, View
from datetime import datetime

class Home(Applet):
    id = "home"
    name = "Home"

    applets = []

    def set_applets(self, applets):
        self.applets = applets

    def on_button(self, button_event): 
        self.current_view = self.build_view()
        self.context.request_redraw()

    def build_view(self):
        template = self.load_template_file("home/templates/full.html")
        now = datetime.now()
        hour = (now.hour - 1) % 12 + 1
        formatted_time = str(hour) + now.strftime(":%M %p")
        formatted_date = now.strftime("%A, %m/%-d/%Y")
        return View(
            template,
            {
                "date_string": formatted_date,
                "time_string": formatted_time
            }
        )
        

    # get applets from config
    # get preview of each
    # inject preview HTML into Home HTML
    # render
    # turn button presses into applet ID's