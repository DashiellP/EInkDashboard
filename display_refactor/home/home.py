from core.view import View
from core.applet import Applet
from datetime import datetime
import html

class Home(Applet):
    id = "home"
    name = "Home"

    applets = []

    text_fill_colors = {
        0: "#120088",
        6: "#72002f",
        10: "#ff9100",
        18: "#72002f",
        20: "#5C008B",
    }

    def set_applets(self, applets):
        self.applets = applets

    def on_button(self, button_event): 
        self.current_view = self.build_view()
        self.context.request_redraw()

    def on_start(self):
        self.context.request_redraw()

    def build_view(self):
        template = self.load_template_file("home/templates/full.html")
        now = datetime.now()
        hour = (now.hour - 1) % 12 + 1
        formatted_time = str(hour) + now.strftime(":%M %p")
        formatted_date = now.strftime("%A, %m/%-d/%Y")
        text_colors = self.get_current_text_colors()
        applet_previews = self.build_applet_previews()
        print(applet_previews)
        return View(
            template,
            {
                "date_string": formatted_date,
                "time_string": formatted_time,
                "applet_previews": applet_previews,
                "text_color": text_colors["text_top_color"]
            }
        )
    
    def build_applet_previews(self):
        previews = []
        for applet in self.applets:
            preview = applet.build_preview().formatted
            previews.append(preview)
        return previews

    def get_text_colors(self, current_time):
        times = sorted(self.text_fill_colors)

        prev_time = times[-1]
        next_time = 24

        for hour in times:
            if hour <= current_time:
                prev_time = hour
            elif hour > current_time:
                next_time = hour
                break

        return {
            "text_top_color": self.text_fill_colors[prev_time],
            "text_bottom_color": self.text_fill_colors[
                0 if next_time == 24 else next_time
            ],
            "prev_time": prev_time,
            "next_time": next_time,
        }


    def interpolate_color(self, color1, color2, t):
        t = max(0.0, min(1.0, t))

        c1 = bytes.fromhex(color1.lstrip("#"))
        c2 = bytes.fromhex(color2.lstrip("#"))

        rgb = [
            round(a + (b - a) * t)
            for a, b in zip(c1, c2)
        ]

        return "#{:02X}{:02X}{:02X}".format(*rgb)


    def get_current_text_colors(self, delta_t=0.07, now=None):
        if now is None:
            now = datetime.now()

        current_hour = now.hour + now.minute / 60

        color_data = self.get_text_colors(current_hour)

        t1 = (
            (current_hour - color_data["prev_time"])
            / (color_data["next_time"] - color_data["prev_time"])
        )
        t2 = t1 + delta_t

        return {
            "text_bottom_color": self.interpolate_color(
                color_data["text_top_color"],
                color_data["text_bottom_color"],
                t1,
            ),
            "text_top_color": self.interpolate_color(
                color_data["text_top_color"],
                color_data["text_bottom_color"],
                t2,
            )
        }

    # get applets from config
    # get preview of each
    # inject preview HTML into Home HTML
    # render
    # turn button presses into applet ID's