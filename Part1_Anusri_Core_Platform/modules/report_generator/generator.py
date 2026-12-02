
from .templates import TEMPLATES
def generate_report(source_text, transformed_text, report_type="General"):
    title,sections=TEMPLATES.get(report_type,TEMPLATES["General"])
    intro="This report organizes the supplied source material and its generated transformation."
    conclusion="Use this report as a study aid and verify important details against the original source."
    body=[f"# {title}","","## Introduction","",intro,""]
    for section in sections[1:-1]: body += [f"## {section}","",transformed_text.strip(),""]
    body += ["## Conclusion","",conclusion,"",f"*Report type: {report_type}*"]
    return "\n".join(body)
