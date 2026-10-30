import faulthandler, glob, time
faulthandler.enable()
import torch
from safetensors.torch import load as sf_load
from transformers import AutoModelForImageTextToText, BitsAndBytesConfig
P = r"D:\AutoLine\models\qwen3vl_4b"
t = time.time()
sd = {}
for f in sorted(glob.glob(P + r"\*.safetensors")):
    sd.update(sf_load(open(f, "rb").read()))
print("doc RAM", len(sd), round(time.time() - t, 1), flush=True)
q = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4", bnb_4bit_compute_dtype=torch.float16)
m = AutoModelForImageTextToText.from_pretrained(P, local_files_only=True, device_map={"": 0}, dtype=torch.float16, quantization_config=q, state_dict=sd).eval()
print("nap ok", torch.cuda.memory_allocated() >> 20, round(time.time() - t, 1), sum(p.numel() for p in m.parameters()), flush=True)
