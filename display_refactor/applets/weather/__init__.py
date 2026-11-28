from .applet import WeatherApplet

def create_applet(context):
    return WeatherApplet(context)