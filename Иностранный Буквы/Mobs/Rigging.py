from BodyPart import BodyPart

class Rigging:
    """
    Any number of body parts, added through add_body_part.

    Each part stores:
    - default_orientation: starting angle, in degrees.
    - attachment_point: pivot offset from the center of that body part.
      (0, 0) rotates around the part's own center.
    - location_from_center: offset from the hitbox center. The hitbox
      center is computed elsewhere, so a rig can lie flat or belly-flop.
    - z_axis: draw order. Higher values are nearer (drawn in front).
    - key_name: label for this placement, independent of the image file.
    """

    def __init__(self) -> None:
        self._parts: dict[str, BodyPart] = {}

    def add_body_part(
        self,
        body_part: BodyPart,
        key_name: str,
        default_orientation: float = 0.0,
        swivel_point: tuple = (0, 0),
        y_from_ground = 0,
        x_from_center = 0
    ):
        self._parts[key_name] = body_part

        return self

    def get_body_part(self, key_name: str):
        return self._parts[key_name]


#HumanRigging = Rigging()
#HumanRigging.add

SlimeRigging = Rigging()