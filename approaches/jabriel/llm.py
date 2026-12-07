"""One LLM call through the local Ollama server, plus extraction of the answer.

chat(messages, model, schema=None, ...) -> dict with
    content, done_reason ("stop" | "length"), prompt_tokens, eval_tokens, seconds, tok_per_s
extract_xml(text) -> draw.io XML string (possibly truncated; the validator reports cutoff)
extract_json(text) -> dict, or raises ValueError

`schema` (a JSON Schema) turns on Ollama structured outputs = constrained decoding (pipelines P4/P5).
Thinking is off by default (Qwen3 "think": false) so the whole budget goes to the answer.
"""
import json
import re
import time

import requests

OLLAMA = "http://localhost:11434"


def chat(messages, model="qwen3:8b", schema=None, temperature=0.0, seed=0, num_ctx=12288,
         num_predict=6000, think=False, timeout=3600):
    body = {
        "model": model,
        "messages": messages,
        "stream": False,
        "think": think,
        "options": {"temperature": temperature, "seed": seed, "num_ctx": num_ctx,
                    "num_predict": num_predict},
    }
    if schema is not None:
        body["format"] = schema
    t0 = time.time()
    r = requests.post(f"{OLLAMA}/api/chat", json=body, timeout=timeout)
    r.raise_for_status()
    j = r.json()
    secs = time.time() - t0
    ev = j.get("eval_count", 0)
    ev_s = j.get("eval_duration", 0) / 1e9
    return {
        "content": j["message"]["content"],
        "thinking": j["message"].get("thinking", ""),
        "done_reason": j.get("done_reason", "stop"),
        "prompt_tokens": j.get("prompt_eval_count", 0),
        "eval_tokens": ev,
        "seconds": round(secs, 1),
        "tok_per_s": round(ev / ev_s, 2) if ev_s else None,
    }


_THINK = re.compile(r"<think>.*?</think>", re.S)
_FENCE = re.compile(r"```(?:xml|json)?\s*(.*?)```", re.S)


def _clean(text):
    text = _THINK.sub("", text or "").strip()
    m = _FENCE.search(text)
    if m and ("<mxfile" in m.group(1) or "{" in m.group(1)):
        text = m.group(1).strip()
    return text.replace("```", "").strip()


def extract_xml(text):
    text = _clean(text)
    i = text.find("<mxfile")
    if i >= 0:
        j = text.find("</mxfile>", i)
        return text[i: j + len("</mxfile>")] if j >= 0 else text[i:]
    i = text.find("<mxGraphModel")
    if i >= 0:   # model forgot the outer wrapper: add it
        j = text.find("</mxGraphModel>", i)
        inner = text[i: j + len("</mxGraphModel>")] if j >= 0 else text[i:]
        return f'<mxfile>\n<diagram id="d1">\n{inner}\n</diagram>\n</mxfile>' if j >= 0 else "<mxfile><diagram>" + inner
    return text


def extract_json(text):
    text = _clean(text)
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        i, j = text.find("{"), text.rfind("}")
        if i >= 0 and j > i:
            return json.loads(text[i: j + 1])
        raise ValueError("no JSON object in answer")
