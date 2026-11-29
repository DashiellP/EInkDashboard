from typing import Any
from jinja2 import Template

class View:
    template: str
    context: dict[str, Any]
    formatted: str

    def __init__(self, template, context):
        self.template = template
        self.context = context
        self.formatted = self.format_template(template, context)

    def format_template(self, template: str, context):
        template = Template(template)
        return template.render(**context)