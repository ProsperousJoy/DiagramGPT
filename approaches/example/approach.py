"""Example approach for submit.py: copy this folder to approaches/<you>/ and change generate().

This one asks a local OpenAI-compatible server (llama.cpp `llama-server`, Ollama, LM Studio) once per prompt, with the
same system prompt as the `plain` control baseline. Start your server first, e.g.

    llama-server -m <model>.gguf -c 16384 --port 8080

then

    python3 submit.py approaches/<you>/approach.py --person <you> --profile gpu
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "baselines"))
import common as C  # noqa: E402  (the baselines' prompts, server client and XML extraction)

MODEL = "qwen2.5-coder-7b-instruct-q4_k_m"   # the name your server knows, also shown on the leaderboard
APPROACH = "example: one call, plain prompt"  # one line saying what your approach does
RUNTIME = "llama.cpp"
ENDPOINT = "http://localhost:8080/v1"
TEMPERATURE, SEED = 0.0, 0

client = C.Client(ENDPOINT, MODEL, timeout=3600)


def generate(prompt, task, lang):
    """Return the diagram file for one prompt, and how many LLM calls it took (at most 5)."""
    language = task["language"]  # "bpmn", "archimate" or "uml"
    reply, finish, _ = client.chat(C.xml_system_prompt(language), prompt, TEMPERATURE, SEED, 8192)
    return C.extract_xml(reply, language), 1
