from hardware.generic_hardware import DisplayDriver
import base64

import pymupdf
from PIL import Image
from pathlib import Path
from weasyprint import HTML, CSS
from weasyprint.text.fonts import FontConfiguration

from jinja2 import Template

class Renderer():
    _display_driver: DisplayDriver | None
    _screen_dimensions: tuple[int,int]
    _base_style: str = ""
    root_dir: Path

    def __init__(self, display_driver: DisplayDriver):
        self._display_driver = display_driver
        self._screen_dimensions = self._display_driver.get_display_info()["dimensions"]
        self.root_dir = Path(__file__).resolve().parent.parent
        self.load_base_style()

    def render_image(self, image: Image):
        self._display_driver.set_image(image)

    def render_view(self, view):
        formatted_template = self.format_html_template(view.template, view.context)
        image = self.render_html_template(formatted_template)
        self.render_image(image)

    def load_base_style(self):
        self.font_config = FontConfiguration()
        with open("assets/style/base.css", "r", encoding="utf-8") as file:
            content = file.read()
            file.close()
        formatted = self.format_html_template(
            content,
            {
                "root": self.root_dir,
                "width": self._screen_dimensions[0],
                "height": self._screen_dimensions[1]
            }
        )
        self._base_style = CSS(
            string=formatted,
            font_config=self.font_config
        )
        print(formatted)
        return content

    def format_html_template(self, template: str, content):
        template = Template(template)
        return template.render(**content)

    def render_html_template(self, template) -> Image.Image:
        width, height = self._screen_dimensions
        pdf_bytes = HTML(
            string=template,
            base_url=str(self.root_dir)
        ).write_pdf(
            stylesheets=[self._base_style],
            font_config=self.font_config
        )

        with pymupdf.open(stream=pdf_bytes, filetype="pdf") as pdf:
            if len(pdf) == 0:
                raise ValueError("WeasyPrint produced an empty PDF")

            page = pdf[0]

            pixmap = page.get_pixmap(
                matrix=pymupdf.Matrix(96 / 72, 96 / 72),
                colorspace=pymupdf.csRGB,
                alpha=False,
            )

            image = Image.frombytes(
                "RGB",
                (pixmap.width, pixmap.height),
                pixmap.samples,
            )

            if image.size != (width, height):
                image = image.resize(
                    (width, height),
                    Image.Resampling.LANCZOS,
                )
            image.save("current_view.png")
            return image