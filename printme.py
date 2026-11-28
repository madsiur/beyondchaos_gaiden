from enum import Enum

class ItemType(Enum):
    AETHER = 0
    WEAPON = 1
    ARMOR = 2
    SHIELD = 3
    HELMET = 4
    RELIC = 5
    ITEM = 6

STATUS_ROTDS_1 = [
    'Blind',
    'Zombie',
    'Poison',
    'Magitek',
    'Clear',
    'Pig',
    'Petrify',
    'Ko\'d'
]

STATUS_ROTDS_2 = [
    'Condemned',
    'Near Fatal',
    'Image',
    'Silence',
    'Berserk',
    'Muddled',
    'Seizure',
    'Sleep',
]

STATUS_ROTDS_3 = [
    'Dance',
    'Regen',
    'Slow',
    'Haste',
    'Stop',
    'Shell',
    'Protect',
    'Reflect'
]

STATUS_ROTDS_4 = [   
    'True knight',
    'Runic',
    'Reraise',
    'Morph',
    'Chant',
    'Hidden',
    'Ace',
    'float'
]

STATUS_ROTDS_MONSTER_3 = [
    'Float',
    'Regen',
    'Slow',
    'Haste',
    'Stop',
    'Shell',
    'Protect',
    'Reflect',
]

STATUS_ROTDS_MONSTER_4 = [
    'True Knight',
    'Runic',
    'Reraise',
    '???',
    '???',
    '???',
    '???',
    'Removeable Float'
]

# $D85000
ITEM_TYPE_FLAG = [
    "",
    "",
    "",
    "",
    "Can be throw",
    "Usable in battle",
    "Usable in menu",
    "Unknown"
]

# $D85001
ITEM_CHARACTER_BYTE_1 = [
    "charactername-0",
    "charactername-1",
    "charactername-2",
    "charactername-3",
    "charactername-4",
    "charactername-5",
    "charactername-6",
    "charactername-7"
]

# $D85002
ITEM_CHARACTER_BYTE_2 = [
    "charactername-8",
    "charactername-9",
    "charactername-10",
    "charactername-11",
    "charactername-12",
    "charactername-13",
    "Not used (heavy armor)",
    "Not used (imp gear)"
]

# $D85005
ITEM_FIELD_EFFECT = [
    "50% less encounters",
    "No encounter",
    "Unknown",
    "Unknown",
    "Unknown",
    "Not used",
    "Unknown",
    "Not used"
]

# $D85006
ITEM_STATUS_IMMUNITY_1 = STATUS_ROTDS_1

# $D85007
ITEM_STATUS_IMMUNITY_2 = STATUS_ROTDS_2

# $D85008
ITEM_STATUS_HELPFUL= STATUS_ROTDS_3
ITEM_STATUS_HELPFUL[0] = "Float"

RELIC_EFFECTS = [
    "Raise Fight damage",
    "Raise Magic damage",
    "HP + 25%",
    "HP + 50%",
    "HP + 12.5%",
    "MP + 25%",
    "MP + 50%",
    "MP + 12.5%",

    "Gale Hairpin",
    "Back Guard",
    "Jump → Cannon",
    "Magic → X-Magic",
    "Not used",
    "Not used",
    "Summon → Call",
    "Jump 2 to 4 times",

    "Increase Steal rate",
    "Raise Magic damage",
    "",
    "Increase Torment rate",
    "100% hit rate",
    "Spells cost 50% less",
    "Spells cost 75% less",
    "Might + 50%",

    "Fight → X-Fight",
    "Randomly counterattack",
    "Randomly evade",
    "Gauntlet effect",
    "Genji Glove effect",
    "Not used",
    "Protect weak allies",
    "Fill ATB gauge at battle start",

    "Shell when HP is low",
    "Protect when HP is low",
    "Reflect when HP is low",
    "Double experience",
    "Double Gil",
    "Proc spells 1/4th of the time",
    "Unknown",
    "Make character undead"
]

# $D85009
RELIC_EFFECTS_1 = RELIC_EFFECTS[0:8]

# $D8500A
RELIC_EFFECTS_2 = RELIC_EFFECTS[8:16]

# $D8500B
RELIC_EFFECTS_3 = RELIC_EFFECTS[16:24]

# $D8500C
RELIC_EFFECTS_4 = RELIC_EFFECTS[24:32]

# $D8500D
RELIC_EFFECTS_5 = RELIC_EFFECTS[32:40]

# $D8500E
ITEM_TARGETING_FLAGS = [
    "Can move cursor",
    "One side only",
    "Auto-select ally",
    "Auto-select one side",
    "Auto-Confirm",
    "Manual party select",
    "Enemy default",
    "Random target"
]

# $D85010-$D85011
ITEM_STAT_BONUS = {
    0x00: "",
    0x01: "+1",
    0x02: "+2",
    0x03: "+3",
    0x04: "+4",
    0x05: "+5",
    0x06: "+6",
    0x07: "+7",
    0x08: "",
    0x09: "-1",
    0x0A: "-2",
    0x0B: "-3",
    0x0C: "-4",
    0x0D: "-5",
    0x0E: "-6",
    0x0F: "-7",
    0x10: "+1",
    0x20: "+2",
    0x30: "+3",
    0x40: "+4",
    0x50: "+5",
    0x60: "+6",
    0x70: "+7",
    0x80: "",
    0x90: "-1",
    0xA0: "-2",
    0xB0: "-3",
    0xC0: "-4",
    0xD0: "-5",
    0xE0: "-6",
    0xF0: "-7"
}

ITEM_STAT_NAMES = [
    "Might",
    "Speed",
    "Stamina",
    "Magic"
]

# $D85012
SPELL_FLAGS = [
    "",
    "",
    "",
    "",
    "",
    "",
    "Random spell cast",
    "Break after use"
]

# $D85013
WEAPON_FLAGS = [
    "Unknown",
    "Limit",
    "Unknown",
    "Unknown",
    "Unknown",
    "Same damage from back row",
    "Two-handed",
    "Enable Runic"
]

ITEM_FLAGS = [
    "Unknown",
    "Damage Undead",
    "Unknown",
    "Restore HP",
    "Restore MP",
    "Remove status",
    "Cause damage",
    "Fractional power (1/16s)"
]

# $D85015-$D85018
ITEM_ACTOR_STATUS_4 = STATUS_ROTDS_4
ITEM_ACTOR_STATUS_4[0] = "Rage"
ITEM_ACTOR_STATUS_4[1] = "Freeze"
ITEM_ACTOR_STATUS_3 = STATUS_ROTDS_3
ITEM_ACTOR_STATUS_2 = STATUS_ROTDS_2
ITEM_ACTOR_STATUS_1 = STATUS_ROTDS_1

# $D8501A
ITEM_STATUS_HARMFUL = STATUS_ROTDS_2

# $D8501A
ITEM_EVASION = {
    0x00: "",
    0x01: "+10%",
    0x02: "+20%",
    0x03: "+30%",
    0x04: "+40%",
    0x05: "+50%",
    0x06: "-10%",
    0x07: "-20%",
    0x08: "-30%",
    0x09: "-40%",
    0x0A: "-50%",
    0x10: "+10%",
    0x20: "+20%",
    0x30: "+30%",
    0x40: "+40%",
    0x50: "+50%",
    0x60: "-10%",
    0x70: "-20%",
    0x80: "-30%",
    0x90: "-40%",
    0xA0: "-50%"
}

# $D8501B
ITEM_BLOCK_SPECIAL_EFFECT = [
    "Dagger parry",
    "Sword parry",
    "Shield block",
    "Cape dodge",
]

ITEM_BLOCK_TYPE = [
    "Physical attack",
    "Magic attack",
]

WEAPON_SPECIAL_EFFECT = {
    0x00: "None",
    0x01: "Randomly steal",
    0x02: "Atma Weapon GFX",
    0x03: "Randomly kill",
    0x04: "2x damage for humans and plants",
    0x05: "Drain HP",
    0x06: "Draiin MP",
    0x07: "MP critical",
    0x08: "Randomly throw weapon",
    0x09: "Serpent Rod",
    0x0A: "Stronger on low HP",
    0x0B: "Randomly cast Wind Slash",
    0x0C: "2x damae for dragons",
    0x0D: "Randomly slice",
    0x0E: "Unused",
    0x0F: "MP critical (unused)"
}

ITEM_SPECIAL_EFFECT = {i: "Unknown" for i in range(256)}
ITEM_SPECIAL_EFFECT[0x00] = "None"
ITEM_SPECIAL_EFFECT[0x01] = "Magicite"
ITEM_SPECIAL_EFFECT[0x02] = "Atomic Ball"
ITEM_SPECIAL_EFFECT[0x03] = "Make target disappear"
ITEM_SPECIAL_EFFECT[0x04] = "itemname-238, itemname-239"
ITEM_SPECIAL_EFFECT[0x05] = "Warp"
ITEM_SPECIAL_EFFECT[0x06] = "Recruit Arc (unused)"
ITEM_SPECIAL_EFFECT[0x08] = "battlecommandname-28"
ITEM_SPECIAL_EFFECT[0x09] = "battlecommandname-24"
ITEM_SPECIAL_EFFECT[0x0A] = "battlecommandname-5"
ITEM_SPECIAL_EFFECT[0x0B] = "battlecommandname-14"
ITEM_SPECIAL_EFFECT[0x0C] = "battlecommandname-17"
ITEM_SPECIAL_EFFECT[0x0D] = "battlecommandname-13"
ITEM_SPECIAL_EFFECT[0x0E] = "itemname-167"
ITEM_SPECIAL_EFFECT[0x0F] = "itemname-169"
ITEM_SPECIAL_EFFECT[0x49] = "Vysage"
ITEM_SPECIAL_EFFECT[0x4A] = "Soul Calibur"
ITEM_SPECIAL_EFFECT[0x4B] = "Jump"
ITEM_SPECIAL_EFFECT[0x5E] = "Force Field"
ITEM_SPECIAL_EFFECT[0x5F] = "Run"
ITEM_SPECIAL_EFFECT[0x65] = "Paladin Icon"
ITEM_SPECIAL_EFFECT[0x66] = "HP drain + Regen"
ITEM_SPECIAL_EFFECT[0x69] = "Force Field"
ITEM_SPECIAL_EFFECT[0x6C] = "Charm"
ITEM_SPECIAL_EFFECT[0x79] = "1/2 HP/MP"
ITEM_SPECIAL_EFFECT[0x7A] = "1/4 HP/MP"
ITEM_SPECIAL_EFFECT[0x7B] = "Cast Quick"
ITEM_SPECIAL_EFFECT[0xFF] = "None"

# first character of name
ITEM_SUBTYPE = {
    0x63: "Cryogen",
    0x64: "Relic",
    0x65: "Rod",
    0x66: "Rod",
    0x67: "Spear",
    0x68: "Spear",
    0x69: "Shield",
    0x6A: "Knife",
    0x6B: "Large Sword",
    0x6C: "Sword",
    0x6D: "Shield",
    0x6E: "Light Helmet",
    0x6F: "Medium Helmet",
    0x70: "Mage Helmet",
    0x71: "Heavy Helmet",
    0x72: "Mage Armor",
    0x73: "Light Armor",
    0x74: "Cloak",
    0x75: "Special",
    0x76: "Scythe",
    0x77: "Anchor",
    0x78: "Axe",
    0x79: "Mace",
    0x7A: "Gun",
    0x7B: "Boomerang",
    0x7C: "Hammer",
    0x7D: "Item",
    0x7E: "Item",
    0x7F: "Tab",
    0xD8: "Knife",
    0xD9: "Sword",
    0xDA: "Spear",
    0xDB: "Katana",
    0xDC: "Rod",
    0xDD: "Glove",
    0xDE: "Stars",
    0xDF: "Flair",
    0xE0: "Ninja",
    0xE1: "Claw",
    0xE2: "Heavy Shield",
    0xE3: "Heavy Helmet",
    0xE4: "Heavy Armor",
    0xE5: "Aether",
    0xE6: "Scroll",
    0xE7: "Relic",
    0xFE: 'None',
    0xFF: 'None'
}

ATTPOW_EXCLUSIONS = [
    {"item_id": 164, "attack_power": 25},
    {"item_id": 165, "attack_power": 42}
]

MISC_ROTDS_MONSTER_1 = [
    'Dies at 0 MP',
    '???',
    'Name does not appear',
    'Doesn\'t die from ID attacks',
    'Human',
    'Dragon',
    'Critical attacks if Pig',
    'Undead'
]

MISC_ROTDS_MONSTER_2 = [
    'Hard to run from',
    'Attack first',
    'Block suplex',
    'Can\'t run from',
    'Can\'t scan',
    'Can\'t sketch',
    'Special event',
    'Can\'t control'
]

ELEMENTS_ROTDS = [
    'Fire',
    'Ice',
    'Lightning',
    'Poison',
    'Wind',
    'Holy',
    'Earth',
    'Water',
]

MAP_NAMES_ROTDS = [
    "World of Balance, World Map",
    "World of Ruin, World Map",
    "Zolom Trench, World Map",
    "'On that day...' etc.",
    "Oboro's Dream 1",
    "Mog's Explanation",
    "Daedalus, Deck",
    "Daedalus, Inside",
    "Daedalus, Back Room",
    "Choose A Scenario",
    "Daedalus, Roof",
    "Freebird, Roof",
    "Freebird, Main Room",
    "Freebird, Roof, Landing on Kefka's Tower",
    "Chocobo Stable, Forested (WOB)",
    "Chocobo Stable, Forested Inside",
    "Chocobo Stable, Forested (WOR)",
    "Freebird, Roof",
    "Fraust Cliff, Intro",
    "Fraust, Outside, Beginning (WOB)",
    "Fraust, Outside (WOB)",
    "Fraust, Outside, Beginning (WOB)",
    "Fraust, Outside, Battlefield (WOB)",
    "Fraust, Outside, Northern Cliff (WOB)",
    "Fraust, Weapons Shop (WOR)",
    "Fraust, Armor Shop (WOR)",
    "Fraust, Item Shop (WOR)",
    "Fraust, Relics Shop (WOR)",
    "Fraust, Inn (WOR)",
    "Fraust, Pub (WOR)",
    "Fraust, Elder's House",
    "___Chocobo Stable",
    "Fraust, Outside (WOR)",
    "Fraust, Outside, North (WOR)",
    "Fraust, Outside, Battlefield (WOR)",
    "Fraust, Outside, Northern Cliff (WOR)",
    "Fraust, Mines Cart Rail Rooms (WOR)",
    "Fraust, Mines Battle Room (WOR)",
    "Fraust, Mines 1 (WOR)",
    "Fraust, Outside, North, Beginning",
    "Fraust, Mines 1, Beginning (WOB)",
    "Fraust, Mines 1 (WOB)",
    "Fraust, Mines Esper Room, Beginning (WOB)",
    "Fraust, Mines Esper Room, Empty (WOB)",
    "Fraust, Moogle's Room (WOR)",
    "Dimensional Gateway",
    "Golbez Cave",
    "Esper World 2",
    "Fraust, Mines Checkpoint (WOB)",
    "Fraust, Mines 2 (WOB)",
    "Fraust, Mines Battle Room (WOB)",
    "Fraust, Moogle's Room (WOB)",
    "Cave to Durandal Castle, Room 2",
    "Durandal Castle, Submerging",
    "Durandal Castle, Outside",
    "Navarre Desert, Kefka and Troops",
    "Durandal Castle, King's Bedroom",
    "Durandal Castle, Throne Room",
    "Durandal Castle, Inside",
    "Durandal Castle, Library",
    "Durandal Castle, Basement 1",
    "Durandal Castle, Basement 2",
    "Durandal Castle, Basement 3",
    "Durandal Castle, Engine Room",
    "Durandal Castle, Treasure Room",
    "Durandal Castle, Regal Crown Room",
    "Durandal Castle, Outside, Nighttime",
    "Cave to Seascape Town (WOR)",
    "Cave to Seascape Town, Rooms",
    "Cave to Seascape Town (WOB)",
    "Cave to Seascape Town, Entrance",
    "Cave to Seascape Town, Room 2",
    "Cave to Seascape Town, Room 1",
    "Seascape Town, Outside (WOR)",
    "Seascape Town, Outside (WOB)",
    "Seascape Town, Inn/Relics",
    "Seascape Town, Arsenal",
    "Seascape Town, Pub",
    "___",
    "Seascape Town, Chocobo Stable",
    "Seascape Town, Rich Man's House",
    "___",
    "Seascape Town, Basement 1",
    "Seascape Town, Basement 1 Clock Room",
    "Seascape Town, Item Shop",
    "Seascape Town, Oyama's House",
    "Seascape Town, Basement 1 Monster Room",
    "Seascape Town, Basement 1 Save Point",
    "Seascape Town, Basement 2",
    "Cave to Durandal Castle, Entrance (WOR)",
    "Seascape Town, Dock (WOR)",
    "Cave to Durandal Castle, Room 1",
    "Ronan's House, Outside",
    "Ronan's House, Inside",
    "Mt. Zephyr, Entrance",
    "Mt. Zephyr, Outside",
    "Mt. Zephyr, Outside Bridge",
    "Mt. Zephyr, Outside Vargas Area",
    "___",
    "Mt. Zephyr, Cave",
    "Mt. Zephyr, Exit",
    "Mt. Zephyr, Cliffs",
    "Mt. Zephyr, Cave Save Point",
    "Developers' House",
    "Pirate's Cove, Treasure Room",
    "Metroid Lady's House",
    "Dark Scary Room",
    "Crimson Blades' Hideout, Entrance",
    "Crimson Blades' Hideout, Inside",
    "Crimson Blades' Hideout, Rooms",
    "Crimson Blades', Inn",
    "Tunnel to Mendearing River",
    "Mendearing River",
    "Mendearing River Cave",
    "Orphanage, Outside",
    "Orphanage, Inside",
    "Military Base Camp",
    "___",
    "Military Base Camp 2",
    "Mist Castle, Outside (WOB)",
    "Mist Castle, Outside Poisoning (WOB)",
    "___",
    "Mist Castle, Inside",
    "Mist Castle, Avalon's Room",
    "Avalon's Dream, Mist Castle, Outside",
    "Avalon's Dream, Mist Castle Rooms",
    "Oyama's Cabin, Outside",
    "Oyama's Cabin, Inside",
    "Ending, sky with birds",
    "Ending, Phantom Forest",
    "Orphanage, Outside (WOR)",
    "Dreadwood Forest 1",
    "Dreadwood Forest 2",
    "Dreadwood Forest 3",
    "Dreadwood Forest 4",
    "Ending, mountain bridge",
    "Skull Train, Docking Station 4",
    "Skull Train, Docking Station 2",
    "Skull Train, Docking Station 3",
    "Skull Train, Docking Station 1",
    "Skull Train, Outside 2",
    "Skull Train, Outside 1",
    "Avalon's Dream, Phantom Train, Outside",
    "Avalon's Dream, Phantom Train, Inside",
    "Skull Train, Inside 1",
    "Skull Train, Engineer's Room",
    "Skull Train, Restaurant",
    "Anney Village, Outside during Light of Judgement",
    "Skull Train, Inside 2",
    "Anney Village, Basement 2, After Proto-Babil 1",
    "Phantom Train, Inside 3",
    "Phantom Train, Inside 4",
    "Phantom Train, Inside Rooms",
    "Anney Village, Basement 2",
    "Waterfall Cave",
    "Waterfall Cliff",
    "Anney Village, Outside (WOB)",
    "Anney Village, Outside (WOR)",
    "Beast Plains Shore",
    "Anney Village, Inn",
    "Anney Village, Arsenal",
    "Anney Village, Relics",
    "Anney Village, Mail House",
    "Anney Village, Item Shop",
    "Anney Village, Basement 1",
    "Waterfall Entrance",
    "Beast Plains Cave to Waterfall",
    "Beast Plains Waterfall",
    "Kaldor Trade City , Outside",
    "Beast Plains Shore",
    "Kaldor Trade City , Inn",
    "Kaldor Trade City , Pub",
    "Kaldor Trade City , Chocobo Stable",
    "Oboro's Dream 2, Phantom Forest",
    "Zolom Trench Cave 1",
    "Mt. Etlich, Outside Bridge",
    "Mt. Etlich, Outside 1",
    "Mt. Etlich, Outside 2",
    "Mt. Etlich, Inside",
    "Mt. Etlich, Avalon's Room",
    "Mt. Etlich, Cliff",
    "Ending, Eiko, Oboro, Fusoya",
    "Anney Village, Basement 2, Before Kefka Fight",
    "Anney Village, Outside, Before Kefka Fight",
    "Hermit's Hideaway, Outside",
    "Hermit's Hideaway, Inside",
    "Kaldor Trade City , Ferry (WOB)",
    "Corwyn Village, Outside (WOB)",
    "Corwyn Village, Outside (WOR)",
    "Ending, Rapids",
    "Corwyn Village, Inn (WOR)",
    "___Corwyn Village",
    "___Corwyn Village, Arsenal",
    "Corwyn Village, General Store",
    "Corwyn Village, Chemist's House",
    "Taured, Flower Girl's House (WOR)",
    "Corwyn Village, Aerith's House",
    "Sunfall City, Outside",
    "Santa's Secret Shop",
    "Sunfall City, Auction House",
    "Sunfall City, Item Shop",
    "Sunfall City, Relics",
    "Sunfall City, Armor Shop",
    "Sunfall City, Weapon Shop",
    "Sunfall City, Chocobo Stable",
    "Sunfall City, Inn",
    "Guru's Mansion, Basement",
    "Guru's Mansion, Art Room",
    "Guru's Mansion, F1",
    "Ending, Avalon 1",
    "Ending, Shadow, Mog 1",
    "Ending, Golbez 1",
    "Ending, Arc 1",
    "Cliff, Otis waits for Evonne",
    "Ending, Freebird flying through sky",
    "Esper World, Lake",
    "Esper World, Outside",
    "Esper World, Gate",
    "Esper World, House",
    "___boat dock",
    "Rogue City, Outside",
    "The Beach",
    "Coliseum (WoB)",
    "Esper World House",
    "Rogue City, Inside House",
    "Rogue City, Aurora's Room",
    "Seascape Town (duplicate)",
    "Spellbound Castle",
    "Intro scene",
    "Spellbound Castle, Balcony",
    "Opera House, Theater",
    "Opera House, Switch Room",
    "Opera House, Theater Play 2",
    "Opera House, Theater Play 1",
    "Opera House, Ceiling",
    "Opera House, Castle Balcony",
    "Opera House, Main",
    "Opera House, Dressing Room",
    "___Opera House",
    "Ornyx, after Magitek Factory",
    "Imperial Castle, Cranes Activating",
    "Ornyx, Outside",
    "Imperial Castle",
    "Imperial Castle, Outside Roof",
    "Ornyx, Inn",
    "Ornyx, Weapon Shop",
    "Ornyx, Pub",
    "Ornyx, Armor Shop",
    "Ornyx, Healer's House",
    "Imperial Castle, Inside",
    "Imperial Castle, Banquet",
    "Imperial Castle, Bedroom",
    "Ornyx, Outside, Burning",
    "Ending, Avalon, Mog, Gogo 2",
    "Ending, Otis",
    "Ending, Shadow 2",
    "___Magitek Factory",
    "Ending, Serin and Ronan",
    "Ending, Freebird taking flight from Kefka's Tower",
    "Ending, Cloud and Tifa 1",
    "Ending, Oboro, Fusoya, Arc 2",
    "Magitek Factory, Room 1",
    "Magitek Factory, Room 2",
    "Magitek Factory, Room 3 (Espers)",
    "___Magitek Factory",
    "Magitek Factory, Elevator",
    "___Magitek Factory",
    "Ending, Aurora",
    "Magitek Factory, Room 4",
    "Magitek Factory, Room 5 (Save)",
    "Magitek Res. Facility, Room 1",
    "Magitek Factory, Minecart Dock",
    "Magitek Res. Facility, Room 2 (Panzer)",
    "Magitek Res. Facility, Espers",
    "___dummied",
    "Sarlaac's Stomach, Room 1",
    "Sarlaac's Stomach, Room 4",
    "Sarlaac's Stomach, Room 6 (Gogo)",
    "Sarlaac's Stomach, Room 2",
    "Sarlaac's Stomach, Room 3,5",
    "Fraust, Heartless Cave 1",
    "Fraust, Heartless Cave 2",
    "Fraust, Heartless Lair",
    "Taured, Outside (WOR)",
    "Mist Castle, Outside, Abandoned",
    "Laid-back Woods (WoR)",
    "Kefka's Tower, Inside From Crusher",
    "Taured, Inn (WOR)",
    "Taured, Weapon Shop (WOR)",
    "Taured, Armor Shop (WOR)",
    "Kefka's Tower, Guardian's Room",
    "Kefka's Tower, Junk Room",
    "Kefka's Tower, Inside from Factory Room",
    "Kefka's Tower, Inside 2",
    "Kefka's Tower, Inside 3",
    "Kefka's Tower, Factory Room (Top Level)",
    "Agarthan Tomb, Outside",
    "Agarthan Tomb, Basement 1",
    "Agarthan Tomb, Basement 2",
    "Agarthan Tomb, Basement 3",
    "Agarthan Tomb, Staircase",
    "Ending, Lunaris, Repairing burned house",
    "Kefka's Tower, Inside 1",
    "Kefka's Tower, Assassin Room",
    "Holtz, Outside (WOR)",
    "Holtz, Outside, Before House Collapse (WOR)",
    "Holtz, Item Shop (WOR)",
    "Holtz, Inn (WOR)",
    "Holtz, Weapon Shop (WOR)",
    "Holtz, Armor Shop (WOR)",
    "Holtz, Inside Collapsing House",
    "Holtz, Relics (WOR)",
    "Phoenix Cave, Big Lava Room, Drained",
    "Pheonix Cave, Big Lava Room",
    "Phoenix Cave, Main Room, Drained",
    "Phoenix Cave, Main Room",
    "Avalon's Dream, Three Stooges",
    "Pheonix Cave, Outside Entrance",
    "Avalon's Dream, Magitek Caves, Outside",
    "Avalon's Dream, Magitek Caves, Inside",
    "Avalon's Dream, Phantom Train, Inside 1",
    "Avalon's Dream, Phantom Train, Inside 2",
    "Alvantes, Outside (WOB)",
    "Alvantes, Outside (WOR)",
    "Alvantes, Inn",
    "Alvantes, Weapon Shop",
    "Alvantes, Armor Shop",
    "Alvantes, Item Shop",
    "Kefka's Tower, Room with Movers",
    "Alvantes, Pub",
    "Kefka's Tower, Atma's Room",
    "Alvantes, Ship Deck",
    "___Kefka's Tower, factory",
    "Kefka's Tower, Outside",
    "Kefka's Tower, Gold Dragon Room",
    "Kefka's Tower, Kefka's Lair 1",
    "Kefka's Tower, 4Ton Switch Room",
    "Kefka's Tower, Inside from Central Group",
    "Kefka's Tower, Inside from Eastern Group",
    "Lunaris, Outside, at Leo's Grave",
    "Lunaris, Outside, Kefka attacks",
    "___Lunaris",
    "Lunaris, Outside (WOB)",
    "Lunaris, Outside (WOR)",
    "Lunaris, Arsenal",
    "Lunaris, Inn",
    "Lunaris, Item Shop",
    "Lunaris, Elder's House",
    "Lunaris, Strago's House",
    "Lunaris, Relics",
    "Lunaris, Inside Burning House",
    "Kefka's Tower, Broken Capsules",
    "Skorne's Cave (WOR)",
    "Kefka's Tower, Red Carpet Rooms",
    "Kefka's Tower, Three Switch Room",
    "Kefka's Tower, Left Statue Room",
    "Kefka's Tower, Kefka's Lair 2",
    "Floating Continent, Save Point",
    "Tyrano Tower, Level 2",
    "Tyrano Tower, Level 3",
    "Tyrano Tower, Level 4",
    "Tyrano Tower, Entrance",
    "Tyrano Tower, Level 1",
    "Tyrano Tower, Roof",
    "Tyrano Tower, Treasure Room 2",
    "Tyrano Tower, Gem Box Room",
    "Tyrano Tower, Treasure Room 3",
    "Tyrano Tower, Treasure Room 4",
    "Tyrano Tower, Treasure Room 5",
    "Tyrano Tower, Treasure Room 1",
    "Solace Cavern, Statue Room",
    "Solace Cavern, Outside 2",
    "Solace Cavern, Outside 1",
    "Solace Cavern, Outside 3",
    "Solace Cavern",
    "Floating Continent, Destruction",
    "Imperial Base",
    "Imperial Base, House",
    "___Imperial Base",
    "Overhead View of World Map",
    "Mountains Destruction",
    "The Underworld, Room 1",
    "The Underworld, Basement 1",
    "The Underworld, Basement 3",
    "The Underworld, Basement 2",
    "The Underworld, Save Point",
    "___The Underworld, Basement 4",
    "___The Underworld",
    "Grasslands Destruction",
    "Highlands Destruction",
    "Sealed Gate",
    "Floating Continent shadow cast above Sunfall City",
    "Floating Continent, Breaking Apart",
    "Floating Continent, Outside",
    "Floating Continent Breakaway 1",
    "Oak's Island, Outside",
    "Oak's Island, Inside House",
    "Oak's Island, Beach",
    "Oak's Island, Cliff",
    "Oak's Island, Beach, no fish",
    "Ancient Cave 1",
    "Ancient Cave 2",
    "___Oak's Island, Beach",
    "Kraid's Lair",
    "Kraid's Lair, Entrance",
    "Ancient Castle, Inside",
    "Ancient Castle, Outside",
    "Ancient Castle, Eastern Room",
    "Kefka's Tower, Pipe Room",
    "Kefka's Tower, Factory Room (Bottom Level)",
    "Kefka's Tower, Final Room",
    "Kefka's Tower, Crusher Path Save Point",
    "Coliseum (WoR)",
    "___",
    "Duplicate Map [$074] (Cat Couple's Home)",
    "Duplicate Map [$074]_2 (Error's House)",
    "Duplicate Map [$074]_3 (Error's House WoR)",
    "Lunaris, Hole in the Ground",
    "Bishop's House",
    "Dream 1 (LSP)",
    "Dream 2 (Agent Smith)",
    "Dream 3 (Beavis & Butthead)",
    "Dream 4 (Cake)",
    "Ancient Castle, Inside duplicate (flashback)",
    "Angelo Dream 1 (Fat Buu)",
    "Angelo Dream 2 (Alien & Cow)",
    "Angelo Dream 3 (Laharl)",
    "Angelo Dream 4 (Zim & Gir)",
    "Navarre Desert, Kefka & Troops map 2",
    "Navarre Desert, Kefka & Troops map 3",
    "Navarre Desert, Kefka & Troops map 4",
    "Navarre Desert, Kefka & Troops map 5",
    "Navarre Desert, Kefka & Troops map 6",
    "Navarre Desert, Kefka & Troops map 7",
    "Navarre Desert, Kefka & Troops map 1",
    "Agartha Castle, Inside (unused)",
    "Agartha Castle, Rooms (unused)",
    "Agartha Castle, Outside (unused)",
    "Floating Continent, Outside, Nighttime (unused)",
    "Narshe, Mines 2 Passage (WoB)",
    "Narshe, Mines 2 Passage (WoR)",
    "Agartha Castle, Dungeon (unused)"
]

def get_byte_string_flags(strings, b):
    s = []
    if not b:
        return s
    for i in range(8):
        if b & (1 << i):
            s.append(strings[i])
    return s

def get_string_flags(list, b, length=None):
    flags = []
    if not b:
        return flags
    if length == None:
        for i in range(8):
            if b & (1 << i):
                flags.append(list[i])
    else:
        for i in range(length):
            if b & (1 << i):
                flags.append(list[i])
    return flags

def get_flags_string_from_byte(list, b, length=None):
    flags = get_string_flags(list, b, length)
    return get_flags_string(flags)

def get_flags_string(flags):
    flags = [f for f in flags if (not f.startswith("Not used")) or f == ""]
    return ", ".join(sorted(flags)) if len(flags) > 0 else "None"

