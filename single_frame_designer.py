"""H3 Single Frame Designer for ComfyUI.

A small prompt/dimension compiler intended for short MiniMax H3 identity-reference
runs. It does not load models, apply RefMod, sample, decode, or select frames.
"""

DEFAULT_PROMPT = """r34l1sm,, A full-body, photorealistic studio reference image depicting the adult character encoded in the loaded RefMod identity. Keep the reference identity consistent in the face, hairstyle and whole-body proportions.  The full body is shown from head to toe in a natural, forward-facing standing pose; the face is clearly recognizable and rendered with sharp detail. The skin features a realistic texture, the torso and abdomen are anatomically consistent, and both the face and body maintain high fidelity to the original. The background is a neutral studio setting with soft, uniform photographic lighting. The character is shown completely nude—no tattoos, text, accessories, or other people are present. There is no exaggerated anatomy, no generic facial features, and no alterations to the character's identity. This is a static identity reference image; it is not a frame extracted from the original video."""


class H3SingleFrameDesigner:
    """Editable prompt passthrough for a short H3 generation."""

    CATEGORY = "H3/Character Sheet"
    DESCRIPTION = (
        "Creates an editable prompt plus width, height and a short frame length for "
        "MiniMax H3. The prompt is returned unchanged; no hidden clothing, pose, or "
        "appearance instructions are appended."
    )
    FUNCTION = "compile"

    RETURN_TYPES = ("STRING", "INT", "INT", "INT")
    RETURN_NAMES = ("prompt", "width", "height", "length")

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "prompt": (
                    "STRING",
                    {
                        "default": DEFAULT_PROMPT,
                        "multiline": True,
                        "dynamicPrompts": False,
                    },
                ),
                "width": (
                    "INT",
                    {"default": 768, "min": 256, "max": 4096, "step": 32},
                ),
                "height": (
                    "INT",
                    {"default": 1344, "min": 256, "max": 4096, "step": 32},
                ),
                "length": (
                    "INT",
                    {"default": 5, "min": 1, "max": 30, "step": 1},
                ),
            }
        }

    @classmethod
    def VALIDATE_INPUTS(cls, prompt, width, height, length):
        if not isinstance(prompt, str) or not prompt.strip():
            return "prompt cannot be empty"
        if width <= 0 or height <= 0:
            return "width and height must be positive"
        if length < 1:
            return "length must be at least 1"
        return True

    def compile(self, prompt, width, height, length):
        # Intentionally return the user's prompt verbatim.
        return (prompt, width, height, length)
