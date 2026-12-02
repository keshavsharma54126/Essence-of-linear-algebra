import json, io, contextlib, traceback
def _la_run(USER_CODE, TESTS_JSON):
    out = io.StringIO()
    res = {"stdout": "", "error": None, "tests": []}
    ns = {"__name__": "__main__"}
    def _fmt(e):
        frames = [f for f in traceback.extract_tb(e.__traceback__) if f.filename == "your_code.py"]
        where = (" (line %d)" % frames[-1].lineno) if frames else ""
        return "%s: %s%s" % (type(e).__name__, e, where)
    try:
        with contextlib.redirect_stdout(out):
            exec(compile(USER_CODE, "your_code.py", "exec"), ns)
    except Exception as e:
        res["error"] = _fmt(e)
    if res["error"] is None:
        for t in json.loads(TESTS_JSON):
            try:
                with contextlib.redirect_stdout(out):
                    exec(compile(t["code"], "test.py", "exec"), ns)
                res["tests"].append({"name": t["name"], "ok": True})
            except AssertionError as e:
                res["tests"].append({"name": t["name"], "ok": False, "msg": str(e) or "assertion failed"})
            except Exception as e:
                res["tests"].append({"name": t["name"], "ok": False, "msg": _fmt(e)})
    res["stdout"] = out.getvalue()[-4000:]
    return json.dumps(res)
