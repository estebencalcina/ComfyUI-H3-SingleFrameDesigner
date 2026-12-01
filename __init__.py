"""ComfyUI registration for H3 Single Frame Designer."""

from .single_frame_designer import H3SingleFrameDesigner

NODE_CLASS_MAPPINGS = {
    "H3SingleFrameDesigner": H3SingleFrameDesigner,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "H3SingleFrameDesigner": "H3 Single Frame Designer",
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]
