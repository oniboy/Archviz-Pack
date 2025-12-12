from .one_prompter import OneArchvizPrompter
from .one_ratio import OneArchvizRatio
from .one_saver import OneSmartSaver
from .one_atmosphere import OneArchvizAtmosphere
from .one_detailer import OneArchvizDetailer
from .one_perspective import OneArchvizPerspectiveCorrector

NODE_CLASS_MAPPINGS = {
    "OneArchvizPrompter": OneArchvizPrompter,
    "OneArchvizRatio": OneArchvizRatio,
    "OneSmartSaver": OneSmartSaver,
    "OneArchvizAtmosphere": OneArchvizAtmosphere,
    "OneArchvizDetailer": OneArchvizDetailer,
    "OneArchvizPerspectiveCorrector": OneArchvizPerspectiveCorrector,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "OneArchvizPrompter": "One Prompter",
    "OneArchvizRatio": "One Ratio",
    "OneSmartSaver": "One Saver",
    "OneArchvizAtmosphere": "One Atmosphere",
    "OneArchvizDetailer": "One Detailer",
    "OneArchvizPerspectiveCorrector": "One Perspective",
}

__all__ = ['NODE_CLASS_MAPPINGS', 'NODE_DISPLAY_NAME_MAPPINGS']


