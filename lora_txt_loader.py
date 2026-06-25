import os
import folder_paths
import comfy.utils
import comfy.sd
from server import PromptServer
from aiohttp import web


# ── API：供前端 JS 查询某个 LoRA 对应的 .txt 内容 ──────────────────────────
@PromptServer.instance.routes.get("/lora_txt_loader/get_txt")
async def get_lora_txt(request):
    lora_name = request.rel_url.query.get("lora_name", "")
    if not lora_name:
        return web.json_response({"txt": ""})

    lora_path = folder_paths.get_full_path("loras", lora_name)
    if not lora_path:
        return web.json_response({"txt": ""})

    txt_path = os.path.splitext(lora_path)[0] + ".txt"
    content = ""
    if os.path.isfile(txt_path):
        with open(txt_path, "r", encoding="utf-8") as f:
            content = f.read().strip()

    return web.json_response({"txt": content})


# ── 节点：LoRA Txt Loader（下拉选择 + 可编辑提示词文本框）─────────────────
class LoRATxtLoader:

    @classmethod
    def INPUT_TYPES(cls):
        lora_list = folder_paths.get_filename_list("loras")
        return {
            "required": {
                "model":           ("MODEL",),
                "clip":            ("CLIP",),
                "lora_name":       (lora_list,),
                "strength_model":  ("FLOAT", {"default": 1.0, "min": -10.0, "max": 10.0, "step": 0.01}),
                "strength_clip":   ("FLOAT", {"default": 1.0, "min": -10.0, "max": 10.0, "step": 0.01}),
                # 可编辑文本框；前端 JS 会在 lora_name 切换时自动填入 .txt 内容
                "positive_prompt": ("STRING", {"default": "", "multiline": True}),
            }
        }

    RETURN_TYPES  = ("MODEL", "CLIP", "STRING", "STRING")
    RETURN_NAMES  = ("model", "clip", "positive_prompt", "lora_path")
    FUNCTION      = "load_lora"
    CATEGORY      = "loaders"

    def load_lora(self, model, clip, lora_name, strength_model, strength_clip, positive_prompt):
        # 加载 LoRA
        lora_path = folder_paths.get_full_path("loras", lora_name)
        lora = comfy.utils.load_torch_file(lora_path, safe_load=True)
        model_out, clip_out = comfy.sd.load_lora_for_models(
            model, clip, lora, strength_model, strength_clip
        )
        # 直接输出用户在文本框中填写/编辑的内容
        return (model_out, clip_out, positive_prompt, lora_path)


NODE_CLASS_MAPPINGS = {
    "LoRATxtLoader": LoRATxtLoader,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "LoRATxtLoader": "LoRA Txt Loader",
}
