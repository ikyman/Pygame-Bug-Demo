from Mobs.SpriteSheet import SpriteSheet

DEFAULT_GRAVITY = 2


class ArenaScene():
    def __init__(self, background_colour, arena_width, arena_height):#, default_sprite_sheet = None):
        self.gravity = DEFAULT_GRAVITY
        #self.default_sprite_sheet = default_sprite_sheet
        self.background_colour = background_colour
        self.arena_width = arena_width
        self.arena_height = arena_height

        self.entity_set = {}

    def add_entity(self, entity):
        entity_set.add(entity)

    def get_players(self):
        """Hmmm. Wouldn't it be more "Rad" to get a "Player View Generator?" 
        Something that generates a displayable surface upon getting gifted a width & height coordinates?
        That way, I can have splitscreen!"""
        return_player_list = []
        return return_player_list

    def gameTick(self):
        for entity in entity_set:
            return
        pass 