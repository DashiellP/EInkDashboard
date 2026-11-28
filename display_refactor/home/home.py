from core.applet import Applet, View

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
        return View(
            template,
            {
                # "applet_0": self.applets[0].build_preview()
            }
        )
        

    # get applets from config
    # get preview of each
    # inject preview HTML into Home HTML
    # render
    # turn button presses into applet ID's