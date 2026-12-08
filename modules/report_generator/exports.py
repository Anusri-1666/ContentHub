
from io import BytesIO
import re
def _plain(md):
    md=re.sub(r"!\[.*?\]\(.*?\)","",md)
    md=re.sub(r"\[(.*?)\]\(.*?\)",r"\1",md)
    return re.sub(r"[*_`>#]","",md)
def make_downloads(content,title="Generated Content"):
    safe=re.sub(r"[^A-Za-z0-9_-]+","_",title).strip("_") or "generated_content"
    plain=_plain(content)
    out={"TXT":{"data":plain.encode("utf-8"),"filename":safe+".txt","mime":"text/plain"}}
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer
        from reportlab.lib.styles import getSampleStyleSheet
        from reportlab.lib.units import inch
        buf=BytesIO(); doc=SimpleDocTemplate(buf,pagesize=A4,leftMargin=.65*inch,rightMargin=.65*inch)
        story=[]; styles=getSampleStyleSheet()
        for line in plain.splitlines():
            if not line.strip(): story.append(Spacer(1,6))
            else:
                safe_line=line.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
                story += [Paragraph(safe_line,styles["BodyText"]),Spacer(1,4)]
        doc.build(story)
        out["PDF"]={"data":buf.getvalue(),"filename":safe+".pdf","mime":"application/pdf"}
    except ImportError: pass
    try:
        from docx import Document
        doc=Document(); doc.add_heading(title,0)
        for line in plain.splitlines():
            if line.strip(): doc.add_paragraph(line)
        buf=BytesIO(); doc.save(buf)
        out["DOCX"]={"data":buf.getvalue(),"filename":safe+".docx","mime":"application/vnd.openxmlformats-officedocument.wordprocessingml.document"}
    except ImportError: pass
    return out
