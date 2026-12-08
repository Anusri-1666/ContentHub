
from modules.ai_transformer.engine import transform_content
from modules.report_generator.generator import generate_report
def run_workflow(source_text,task,options=None):
    if not isinstance(source_text,str) or len(source_text.strip())<30:
        return {"status":"error","message":"Please provide at least 30 characters.","output":""}
    if task not in {"summary","quiz","qa","notes","simplify","key_points","report"}:
        return {"status":"error","message":"Unsupported transformation selected.","output":""}
    try:
        output=transform_content(source_text,task,options or {})
        if task=="report": output=generate_report(source_text,output,(options or {}).get("report_type","General"))
        return {"status":"success","message":"Workflow completed.","output":output}
    except Exception as exc: return {"status":"error","message":str(exc),"output":""}
