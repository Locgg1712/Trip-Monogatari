"""Register individually directed body clips without changing the legacy V4 rig."""

from v4_clips import Clip
from v4_rig import BossRig, compile_tracks
from v5_ai import ALL_V5_MOVES
import v5_screech
import v5_pounce
import v5_darkness
import v5_forsaken
import v5_mosco
import v5_mimic
import v5_guard
import v5_coven
import v5_challenger

AUTHORS = {module.MOVE.id: module.author for module in (v5_screech, v5_pounce, v5_darkness)}

AUTHORS.update(v5_forsaken.AUTHORS)
AUTHORS.update(v5_mosco.AUTHORS)
AUTHORS.update(v5_mimic.AUTHORS)
AUTHORS.update(v5_guard.AUTHORS)
AUTHORS.update(v5_coven.AUTHORS)
AUTHORS.update(v5_challenger.AUTHORS)


def cast_rig(boss):
    rig = BossRig(boss)
    for move in ALL_V5_MOVES[boss]:
        if move.id not in AUTHORS:
            continue
        c = Clip(rig.model, move.id, move.total_t)
        AUTHORS[move.id](c)
        clip = c.export()
        rig.clips[move.id] = (clip["length"], compile_tracks(clip))
        rig.model["animations"] = [a for a in rig.model["animations"] if a["name"] != move.id] + [clip]
    return rig
