from dataclasses import replace as _replace

from .pipeline import Draft, StagePlan, Step
from .prompts import PLAYBOOK as _PLAYBOOK

_DETAIL_NUDGE = (
    " Before anything else, compare the reference photo with the current model for small visible details"
    " that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the"
    " overall shape, proportions, pose and colours as they are."
)

_H026 = (
    " Give every material that shows a surface pattern, print, grain, weave or label in the photo a colour map that"
    " reproduces it: a small DataTexture drawn in code on the right face, with UVs on that geometry. Keep a flat color"
    " only where the photo shows a plain surface."
)
_H027 = (
    " Set each material's metalness and roughness from the photo: keep metal where a part looks metallic and gloss where"
    " it shines, and make a part matte only where the photo shows a matte surface."
)
_H036 = (
    " The judge also looks at the object straight on from slightly below, so build the underside as the photo implies:"
    " feet, rims, bases and closed bottoms with real thickness, never left open or missing."
)
_SM_ST = (
    " Also make every raised decoration the photo shows (sculpted figures, reliefs, embossing, carved patterns, feathers"
    " and other attached pieces) as real 3D geometry, not a texture, with its size and height as in the photo, and give every"
    " board, plate, band, ring, strap and cushion the thickness the photo shows relative to its width."
)
_SM_CK = (
    " Also check that raised decorations stand out as real geometry and that boards, plates, bands and cushions have the"
    " photo's thickness."
)
_SM_GL = (
    " Also make glass, clear plastic, mesh and other see-through parts look as they do in the photo: visible edges and rims,"
    " the right tint and reflections, and enough opacity that they do not fade into the background."
)
_SM_TX = (
    " Also reproduce every piece of text, number, scale mark and engraving the photo shows, legibly, at the photo's size"
    " and place."
)
_LA_NUDGE = (
    " This is a careful edit, not a rebuild: never remove, merge or simplify any part the module has now; every part that"
    " exists before this edit must still exist after it. Fix the details part by part where the module differs from the photo"
    " (small part shapes, edges and rims, holes, joints, trims, text and surface detail), each with a small SEARCH/REPLACE edit."
)
_LA2_FULL = (
    " This is a correction of the current module, not a new design: return the complete module, built from the current code."
    " Keep every part the module has now; never remove, merge or simplify a part to make a fix easier, and never start over."
    " Modify the existing code part by part where it differs from the photo (part shapes, sizes and positions, edges and rims,"
    " holes, joints, trims, text and surface detail)."
)
_RL = (
    " Also make every raised decoration the photo shows (sculpted figures, reliefs, embossing, carved patterns, feathers"
    " and other attached pieces) as real 3D geometry, not a texture, with its size and height as in the photo."
)

_TAIL_STEP = Step(
    rewrites=(("gpt-6.2-sol", "xhigh"),),
    fallback=("gpt-6.2-sol", "high"),
    patch=True,
    info=("gate",),
    gate_views=2,
    nudge=_DETAIL_NUDGE,
)

ACTIVE_PLAN = StagePlan(
    drafts=(
        Draft(start="plain", model="gpt-6.2-sol", effort="high"),
    ),
    steps=(

        Step(rewrites=(("gpt-6.2-sol", "xhigh"),), focus=("shapekc",), fallback=("gpt-6.2-sol", "high"), info=("gate",), nudge=_H036),

        Step(rewrites=(("gpt-6.2-sol", "xhigh"),), focus=("materials", "shape"), fallback=("gpt-6.2-sol", "high"), info=("gate",), nudge=_H026 + _H027),

        Step(rewrites=(("gpt-6.2-sol", "xhigh"),), fallback=("gpt-6.2-sol", "high"), info=("gate",), nudge=_PLAYBOOK + _SM_ST + _SM_CK),

        Step(rewrites=(("gpt-6.2-sol", "xhigh"),), fallback=("gpt-6.2-sol", "high"), info=("gate",), nudge=_SM_GL),

        Step(rewrites=(("gpt-6.2-sol", "xhigh"),), fallback=("gpt-6.2-sol", "high"), info=("gate",), nudge=_PLAYBOOK + _SM_TX),

        Step(rewrites=(("gpt-6.2-sol", "max"),), fallback=("gpt-6.2-sol", "xhigh"), info=("gate",), nudge=_DETAIL_NUDGE),

        Step(rewrites=(("gpt-6.2-astra", "high"),), fallback=None, patch=False, info=("gate",), nudge=_LA2_FULL + _DETAIL_NUDGE, patch_nudge=_LA_NUDGE + _DETAIL_NUDGE),

        Step(rewrites=(("gpt-6.2-sol", "xhigh"),), fallback=("gpt-6.2-sol", "high"), info=("gate",), gate_views=2, nudge=_DETAIL_NUDGE),
        Step(rewrites=(("gpt-6.2-sol", "xhigh"),), fallback=("gpt-6.2-sol", "high"), info=("gate",), gate_views=2, nudge=_DETAIL_NUDGE),
        Step(rewrites=(("gpt-6.2-sol", "xhigh"),), fallback=("gpt-6.2-sol", "high"), info=("gate",), gate_views=2, nudge=_DETAIL_NUDGE),

        Step(rewrites=(("gpt-6.2-sol", "xhigh"),), fallback=("gpt-6.2-sol", "high"), patch=True, info=("gate",), gate_views=2, nudge=_DETAIL_NUDGE),
        Step(rewrites=(("gpt-6.2-sol", "xhigh"),), fallback=("gpt-6.2-sol", "high"), patch=True, info=("gate",), gate_views=2, nudge=_DETAIL_NUDGE),
        Step(rewrites=(("gpt-6.2-sol", "xhigh"),), fallback=("gpt-6.2-sol", "high"), patch=True, info=("gate",), gate_views=2, nudge=_DETAIL_NUDGE),
        Step(rewrites=(("gpt-6.2-sol", "xhigh"),), fallback=("gpt-6.2-sol", "high"), patch=True, info=("gate",), gate_views=2, nudge=_DETAIL_NUDGE),
    ),
    draft_keep=1,
    draft_review=True,
    fill=0.999,
    render_cap=76,
    keep_dark=True,
    tail=(_TAIL_STEP, _TAIL_STEP),
)
