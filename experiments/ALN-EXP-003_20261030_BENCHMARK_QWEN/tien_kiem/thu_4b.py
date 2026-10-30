import faulthandler, sys
faulthandler.enable()
import torch, bitsandbytes as bnb
print("torch", torch.__version__, "bnb", bnb.__version__, flush=True)
x = bnb.nn.Linear4bit(8, 8, compute_dtype=torch.float16, quant_type="nf4")
x.load_state_dict({"weight": torch.randn(8, 8).half(), "bias": torch.randn(8).half()}) if False else None
y = bnb.nn.Params4bit(torch.randn(16, 16), requires_grad=False, quant_type="nf4")
print("params ok", flush=True)
y = y.to("cuda")
print("to cuda ok", y.shape, flush=True)
from transformers import AutoModelForImageTextToText, BitsAndBytesConfig
q = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4", bnb_4bit_compute_dtype=torch.float16)
m = AutoModelForImageTextToText.from_pretrained(r"D:\AutoLine\models\qwen3vl_4b", local_files_only=True, device_map={"": 0}, dtype=torch.float16, quantization_config=q).eval()
print("nap ok", torch.cuda.memory_allocated() >> 20, flush=True)
