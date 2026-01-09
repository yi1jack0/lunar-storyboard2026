"""
Keywords Database for CNY Story Generator
30 Chinese New Year themed keywords with 10 story blocks and 10 design elements each
"""

import random

KEYWORDS = {
    "dragon": {
        "name": "Dragon",
        "icon": "🐉",
        "storyBlocks": [
            "watching dragon dance in street",
            "making paper dragon craft",
            "riding dragon carousel at fair",
            "chasing dragon shadow on wall",
            "wearing dragon costume happily",
            "drawing dragon in sketchbook",
            "reading dragon story book",
            "building dragon with LEGO blocks",
            "flying dragon kite in park",
            "hugging dragon plush toy"
        ],
        "designElements": [
            "dragon t-shirt", "dragon cap", "dragon backpack",
            "golden dragon embroidered jacket", "dragon scale pattern leggings",
            "dragon claw gloves", "red dragon hoodie", "dragon tail belt",
            "dragon wing hair clips", "dragon print sneakers"
        ]
    },
    "fireworks": {
        "name": "Fireworks",
        "icon": "🎆",
        "storyBlocks": [
            "watching fireworks from rooftop",
            "lighting sparklers in garden",
            "counting fireworks in night sky",
            "drawing colorful firework bursts",
            "cheering at big firework show",
            "making firework sounds with mouth",
            "waving sparkler in the air",
            "hiding ears from loud boom",
            "pointing at golden sparks",
            "dancing under firework glow"
        ],
        "designElements": [
            "sparkle pattern shirt", "star-print socks", "glitter bomb jacket",
            "firework burst skirt", "shimmering sequin bow", "light-up sneakers",
            "starlight earrings", "rainbow sparkle tutu", "explosion pattern pants",
            "cosmic glitter headband"
        ]
    },
    "lanterns": {
        "name": "Lanterns",
        "icon": "🏮",
        "storyBlocks": [
            "hanging lanterns on tree branch",
            "carrying lantern through temple",
            "making lantern with grandma",
            "painting stars on red lantern",
            "walking in lantern parade",
            "watching lanterns float on water",
            "counting lanterns in the street",
            "helping dad hang lanterns up",
            "holding lantern with big smile",
            "seeing lanterns light up at night"
        ],
        "designElements": [
            "lantern earrings", "red hoodie with lantern print", "paper lantern bag",
            "glowing lantern pendant", "lantern pattern dress", "red silk lantern scarf",
            "lantern charm bracelet", "illuminated lantern headband", "paper lantern shoes",
            "golden lantern belt buckle"
        ]
    },
    "red_envelope": {
        "name": "Red Envelope",
        "icon": "🧧",
        "storyBlocks": [
            "receiving red envelope from grandpa",
            "counting coins from red envelopes",
            "giving red envelope to cousin",
            "peeking inside red envelope",
            "saying thank you for hongbao",
            "putting red envelope under pillow",
            "showing red envelope to friends",
            "opening envelope with excitement",
            "hiding red envelope in pocket",
            "collecting many red envelopes"
        ],
        "designElements": [
            "red envelope pouch", "lucky money pin", "hongbao pattern dress",
            "gold coin button vest", "red envelope print shirt", "lucky red sash",
            "money symbol earrings", "fortune character hat", "prosperity belt",
            "golden edge red jacket"
        ]
    },
    "dumplings": {
        "name": "Dumplings",
        "icon": "🥟",
        "storyBlocks": [
            "wrapping dumplings with family",
            "eating dumplings at dinner table",
            "learning to fold dumpling shape",
            "rolling dough with rolling pin",
            "dipping dumpling in sauce",
            "counting dumplings on plate",
            "helping mom make dumpling filling",
            "laughing at funny shaped dumpling",
            "blowing on hot dumpling",
            "making tiny dumpling for self"
        ],
        "designElements": [
            "dumpling-shaped bag", "chef apron", "dumpling print pajamas",
            "pleated dumpling hat", "steamer basket backpack", "chopstick hair pins",
            "flour-dusted apron", "golden dumpling earrings", "bamboo steamer belt",
            "dim sum pattern socks"
        ]
    },
    "lion_dance": {
        "name": "Lion Dance",
        "icon": "🦁",
        "storyBlocks": [
            "watching lion dance at mall",
            "feeding lettuce to lion dancer",
            "hiding behind dad from lion",
            "clapping along to drums",
            "waving at dancing lion",
            "taking photo with lion",
            "following lion through crowd",
            "giggling at lion's funny face",
            "touching lion's fluffy costume",
            "imitating lion dance moves"
        ],
        "designElements": [
            "lion headband", "fluffy mane scarf", "lion dance costume vest",
            "golden lion mask hat", "red pompom shoes", "lion tail belt",
            "sequined lion cape", "furry lion paw gloves", "lion eye sunglasses",
            "dancing lion t-shirt"
        ]
    },
    "firecrackers": {
        "name": "Firecrackers",
        "icon": "🧨",
        "storyBlocks": [
            "covering ears from firecrackers",
            "throwing firecracker into bucket",
            "running from firecracker string",
            "watching firecrackers pop pop pop",
            "laughing at loud bang sound",
            "jumping from firecracker surprise",
            "pointing at red firecracker string",
            "counting pops from firecrackers",
            "holding ears and smiling",
            "picking up empty firecracker paper"
        ],
        "designElements": [
            "red and gold striped shirt", "firecracker string necklace", "bang pattern pants",
            "sparkler print dress", "explosive red jacket", "firecracker earrings",
            "fuse tassel belt", "pop art sneakers", "lucky red ribbon",
            "golden explosion hoodie"
        ]
    },
    "oranges": {
        "name": "Mandarin Oranges",
        "icon": "🍊",
        "storyBlocks": [
            "stacking oranges into pyramid",
            "peeling orange for little sister",
            "carrying oranges to neighbor",
            "smelling sweet orange scent",
            "counting oranges in basket",
            "giving oranges to grandma",
            "rolling orange on table",
            "squeezing orange juice",
            "picking best orange from pile",
            "sharing orange slices with friend"
        ],
        "designElements": [
            "orange-colored beanie", "citrus print dress", "mandarin orange bag",
            "tangerine earrings", "orange slice hair clips", "citrus scented scarf",
            "golden orange jacket", "fruit basket backpack", "orange peel shoes",
            "vitamin C bright socks"
        ]
    },
    "couplets": {
        "name": "Spring Couplets",
        "icon": "📜",
        "storyBlocks": [
            "pasting couplets on front door",
            "writing couplets with brush",
            "reading couplets with grandpa",
            "helping stick couplets straight",
            "dipping brush in red ink",
            "showing off calligraphy work",
            "learning characters from couplet",
            "decorating door frame with paper",
            "tracing big red characters",
            "hanging fortune scroll on wall"
        ],
        "designElements": [
            "calligraphy print jacket", "scroll pattern scarf", "brush stroke shirt",
            "chinese character hat", "red paper couplet bag", "ink splash pants",
            "fortune word pendant", "blessing character pin", "golden seal earrings",
            "poetry ribbon belt"
        ]
    },
    "reunion_dinner": {
        "name": "Reunion Dinner",
        "icon": "🍽️",
        "storyBlocks": [
            "sitting at round dinner table",
            "helping mom set the table",
            "toasting with family members",
            "laughing at uncle's funny joke",
            "passing dishes around table",
            "clinking glasses with cousins",
            "eating favorite new year dish",
            "hugging relatives at dinner",
            "saying cheers to everyone",
            "taking family photo at table"
        ],
        "designElements": [
            "formal vest", "bow tie", "fancy dinner dress",
            "golden button blazer", "silk table napkin scarf", "porcelain pattern shirt",
            "chopstick holder belt", "feast print skirt", "family crest pin",
            "celebration ribbon headband"
        ]
    },
    "temple": {
        "name": "Temple",
        "icon": "⛩️",
        "storyBlocks": [
            "praying at temple with incense",
            "ringing temple bell for luck",
            "walking through temple garden",
            "lighting incense stick carefully",
            "making a wish at altar",
            "throwing coins in fountain",
            "bowing at temple entrance",
            "reading fortune stick result",
            "touching lucky turtle statue",
            "listening to temple bells chime"
        ],
        "designElements": [
            "prayer beads bracelet", "incense holder bag", "temple roof hat",
            "monk robe jacket", "meditation zen scarf", "temple bell earrings",
            "lotus flower shoes", "golden buddha pendant", "peace symbol shirt",
            "sacred garden print skirt"
        ]
    },
    "gold_coins": {
        "name": "Gold Coins",
        "icon": "🪙",
        "storyBlocks": [
            "stacking gold chocolate coins",
            "finding coins in lucky tree",
            "shaking piggy bank of coins",
            "unwrapping chocolate gold coin",
            "counting coins with grandma",
            "putting coins in lucky jar",
            "showing off shiny coin collection",
            "trading coins with brother",
            "hiding coins in special box",
            "eating chocolate coin happily"
        ],
        "designElements": [
            "gold coin necklace", "shiny belt buckle", "treasure chest bag",
            "coin pattern jacket", "golden chain bracelet", "lucky coin earrings",
            "wealth symbol hat", "prosperity shirt", "money tree print pants",
            "fortune gold sneakers"
        ]
    },
    "kumquat": {
        "name": "Kumquat Tree",
        "icon": "🌳",
        "storyBlocks": [
            "watering kumquat tree at home",
            "picking kumquats from tree",
            "decorating kumquat with ribbons",
            "counting fruits on little tree",
            "tying red ribbon on branch",
            "showing tree to visiting guests",
            "eating sour kumquat with face",
            "moving tree to sunny spot",
            "touching tiny orange fruits",
            "admiring decorated lucky tree"
        ],
        "designElements": [
            "green leaf hair clips", "fruit print skirt", "kumquat earrings",
            "tree branch necklace", "garden apron", "golden fruit brooch",
            "leafy green jacket", "prosperity plant bag", "citrus blossom headband",
            "gardener boots"
        ]
    },
    "horse": {
        "name": "Horse",
        "icon": "🐴",
        "storyBlocks": [
            "riding a carousel horse at fair",
            "petting gentle pony at farm",
            "watching horse gallop in field",
            "brushing horse's mane softly",
            "feeding apple to friendly horse",
            "sitting on rocking horse happily",
            "drawing a galloping horse",
            "wearing horse costume for play",
            "reading horse adventure book",
            "seeing horse in stable"
        ],
        "designElements": [
            "horse pattern sweater", "pony tail bow", "horseshoe necklace",
            "galloping horse t-shirt", "riding boots", "horse mane scarf",
            "lucky horseshoe belt", "pony print dress", "stable keeper apron",
            "horse ear headband"
        ]
    },
    "moon": {
        "name": "Moon",
        "icon": "🌙",
        "storyBlocks": [
            "gazing at full moon outside",
            "drawing moon in sketchbook",
            "wishing upon bright moon",
            "pointing at moon with finger",
            "listening to moon rabbit story",
            "watching moon rise over roof",
            "seeing reflection in water",
            "counting stars around moon",
            "making moon shadow puppets",
            "taking photo of big moon"
        ],
        "designElements": [
            "crescent moon pendant", "star-spotted pajamas", "lunar phase dress",
            "moonbeam silver jacket", "night sky scarf", "glowing moon earrings",
            "starlight hair clips", "cosmic pattern pants", "moon goddess crown",
            "celestial sneakers"
        ]
    },
    "bamboo": {
        "name": "Bamboo",
        "icon": "🎋",
        "storyBlocks": [
            "walking through bamboo forest",
            "tying wish ribbon on bamboo",
            "cutting bamboo with grandpa",
            "listening to wind in bamboo",
            "hiding behind tall bamboo",
            "touching smooth bamboo trunk",
            "writing wish on bamboo strip",
            "counting bamboo poles in row",
            "running through bamboo path",
            "finding panda picture on bamboo"
        ],
        "designElements": [
            "bamboo print pants", "panda backpack", "bamboo shoot earrings",
            "forest green jacket", "zen garden scarf", "bamboo stalk belt",
            "panda bear hat", "nature walk boots", "bamboo leaf hair pins",
            "peaceful grove shirt"
        ]
    },
    "koi": {
        "name": "Koi Fish",
        "icon": "🐟",
        "storyBlocks": [
            "feeding koi fish at pond",
            "watching koi swim in fountain",
            "drawing koi fish painting",
            "counting koi fish colors",
            "tossing food pellets in water",
            "following koi with finger",
            "naming favorite koi fish",
            "seeing koi jump out of water",
            "touching water surface gently",
            "taking photo of golden koi"
        ],
        "designElements": [
            "koi fish shoes", "wave pattern socks", "golden carp dress",
            "pond lily hair clip", "swimming fish jacket", "water ripple pants",
            "koi scale earrings", "fish pond bag", "lucky carp necklace",
            "ocean wave headband"
        ]
    },
    "lucky_cat": {
        "name": "Lucky Cat",
        "icon": "🐱",
        "storyBlocks": [
            "waving at lucky cat statue",
            "placing lucky cat on shelf",
            "buying lucky cat at shop",
            "watching paw wave up down",
            "pressing lucky cat button",
            "choosing lucky cat color",
            "giving lucky cat as gift",
            "lining up lucky cat collection",
            "petting lucky cat head",
            "copying lucky cat wave"
        ],
        "designElements": [
            "cat ear headband", "paw print gloves", "maneki neko shirt",
            "waving cat bag", "golden bell collar", "lucky cat dress",
            "fortune feline socks", "cat whisker face paint", "beckoning cat pendant",
            "meow pattern pants"
        ]
    },
    "fan": {
        "name": "Paper Fan",
        "icon": "🪭",
        "storyBlocks": [
            "fanning self with paper fan",
            "painting flowers on paper fan",
            "dancing with two paper fans",
            "opening and closing fan fast",
            "hiding face behind pretty fan",
            "showing painted fan to friend",
            "cooling grandma with big fan",
            "practicing fan dance moves",
            "folding fan very carefully",
            "waving fan at summer heat"
        ],
        "designElements": [
            "floral fan accessory", "kimono-style jacket", "folding fan earrings",
            "fan dance dress", "breeze pattern scarf", "paper fan bag",
            "painted flower shoes", "elegant fan hair pin", "wind pattern pants",
            "dancing silk belt"
        ]
    },
    "tea_cup": {
        "name": "Tea Cup",
        "icon": "🍵",
        "storyBlocks": [
            "holding warm tea cup carefully",
            "blowing on hot tea in cup",
            "sipping tea from tiny cup",
            "watching steam rise from cup",
            "clinking tea cups with grandma",
            "placing tea cup on saucer",
            "pouring tea into pretty cup",
            "admiring painted tea cup",
            "carrying tea cup to table",
            "washing tea cups after party"
        ],
        "designElements": [
            "tea cup shaped bag", "ceramic cup earrings", "cup and saucer print dress",
            "porcelain cup necklace", "tea cup pattern shirt", "dainty cup bracelet",
            "teacup apron", "vintage cup headband", "saucer plate belt",
            "steam pattern scarf"
        ]
    },
    "dog": {
        "name": "Dog",
        "icon": "🐕",
        "storyBlocks": [
            "playing fetch with puppy",
            "walking dog in the park",
            "hugging fluffy dog tightly",
            "teaching dog new tricks",
            "feeding dog a yummy treat",
            "brushing dog's soft fur",
            "playing tug of war with dog",
            "watching dog chase its tail",
            "cuddling with sleepy dog",
            "giving dog a fun bath"
        ],
        "designElements": [
            "puppy print sweater", "dog ear headband", "paw print shoes",
            "woof woof t-shirt", "dog bone necklace", "fluffy dog backpack",
            "puppy face hat", "dog collar bracelet", "bark pattern pants",
            "wagging tail scarf"
        ]
    },
    "rice_cake": {
        "name": "Rice Cake",
        "icon": "🍰",
        "storyBlocks": [
            "slicing sticky rice cake",
            "steaming rice cake in kitchen",
            "tasting sweet rice cake",
            "helping mom make rice cake",
            "poking sticky rice cake",
            "decorating rice cake with nuts",
            "watching rice cake steam rise",
            "sharing rice cake with sister",
            "licking fingers after eating",
            "wrapping rice cake as gift"
        ],
        "designElements": [
            "cake-shaped hat", "sweet pattern sweater", "nian gao dress",
            "sticky rice earrings", "steamer basket bag", "sugar glaze jacket",
            "dessert print socks", "sweet treat headband", "cake slice pendant",
            "kitchen chef shoes"
        ]
    },
    "candy": {
        "name": "Candy Box",
        "icon": "🍬",
        "storyBlocks": [
            "opening candy box on table",
            "arranging candies in tray",
            "sharing candy with friends",
            "choosing favorite candy color",
            "counting candies in each slot",
            "sneaking candy from box",
            "offering candy to guests",
            "unwrapping candy wrapper",
            "sorting candies by type",
            "saving best candy for last"
        ],
        "designElements": [
            "candy-colored bracelets", "lollipop hairpin", "sweet wrapper dress",
            "candy jar bag", "sugar plum earrings", "rainbow candy jacket",
            "gummy bear socks", "chocolate coin necklace", "toffee pattern pants",
            "cotton candy headband"
        ]
    },
    "incense": {
        "name": "Incense",
        "icon": "🪔",
        "storyBlocks": [
            "holding incense at altar",
            "lighting incense with match",
            "watching incense smoke curl",
            "placing incense in holder",
            "smelling incense sweet scent",
            "bowing while holding incense",
            "counting incense sticks left",
            "blowing out incense flame",
            "watching red tip glow",
            "praying with incense together"
        ],
        "designElements": [
            "zen meditation scarf", "incense stick earrings", "smoke swirl dress",
            "sandalwood bead bracelet", "altar cloth jacket", "peaceful pattern pants",
            "spirit lantern bag", "calming mist shirt", "prayer ribbon belt",
            "sacred ash headband"
        ]
    },
    "pig": {
        "name": "Pig",
        "icon": "🐷",
        "storyBlocks": [
            "feeding cute piglet at farm",
            "hugging round piggy plush",
            "watching pig roll in mud",
            "petting pig's soft snout",
            "hearing pig oink loudly",
            "putting coins in piggy bank",
            "drawing chubby pink pig",
            "wearing pig costume happily",
            "reading pig storybook",
            "seeing piglets follow mama"
        ],
        "designElements": [
            "pig snout headband", "oink oink t-shirt", "piggy print pants",
            "curly tail belt", "piglet backpack", "pink pig slippers",
            "piggy bank purse", "pig ear hat", "muddy paw socks",
            "round pig sweater"
        ]
    },
    "plum_blossom": {
        "name": "Plum Blossom",
        "icon": "🌸",
        "storyBlocks": [
            "smelling plum blossoms outside",
            "painting plum blossom art",
            "picking plum blossom branch",
            "counting petals on flower",
            "putting blossom in hair",
            "taking photo with blossoms",
            "touching soft pink petals",
            "finding first spring blossom",
            "drawing blossom with crayons",
            "giving blossom to mother"
        ],
        "designElements": [
            "blossom hair clip", "pink floral dress", "plum petal earrings",
            "spring branch necklace", "flower garden jacket", "petal pattern pants",
            "cherry blossom bag", "sweet bloom scarf", "nature print shoes",
            "garden fairy headband"
        ]
    },
    "drums": {
        "name": "Drums",
        "icon": "🥁",
        "storyBlocks": [
            "beating drums in parade",
            "dancing to drum rhythm",
            "carrying drum on shoulder",
            "hitting drum with big stick",
            "marching with drum band",
            "keeping beat with others",
            "practicing drum at home",
            "covering ears from loud drum",
            "doing drum roll excitedly",
            "following drum leader steps"
        ],
        "designElements": [
            "drumstick holders", "rhythm pattern shirt", "percussion vest",
            "taiko drum bag", "beat pattern pants", "cymbal earrings",
            "parade leader hat", "drumroll belt", "musical note shoes",
            "thunder rhythm jacket"
        ]
    },
    "phoenix": {
        "name": "Phoenix",
        "icon": "🦚",
        "storyBlocks": [
            "admiring phoenix decoration",
            "folding origami phoenix",
            "wearing phoenix hairpin",
            "drawing colorful phoenix picture",
            "reading phoenix legend story",
            "finding phoenix on new year art",
            "pretending to fly like phoenix",
            "touching phoenix feather ornament",
            "counting colors on phoenix",
            "hanging phoenix decoration up"
        ],
        "designElements": [
            "feathered cape", "phoenix wing clips", "firebird dress",
            "golden plume jacket", "rebirth pattern pants", "flame feather earrings",
            "mythical bird bag", "rising sun scarf", "immortal phoenix necklace",
            "legend crown headband"
        ]
    },
    "noodles": {
        "name": "Noodles",
        "icon": "🍜",
        "storyBlocks": [
            "slurping long noodles happily",
            "cooking noodles with mom",
            "twirling noodles with chopsticks",
            "blowing on hot noodle soup",
            "stretching long noodle strand",
            "adding toppings to noodles",
            "learning to use chopsticks",
            "sharing noodle bowl with dad",
            "making funny noodle mustache",
            "eating birthday longevity noodles"
        ],
        "designElements": [
            "noodle bowl hat", "chopstick hair sticks", "ramen pattern shirt",
            "steam rising jacket", "noodle strand necklace", "soup bowl bag",
            "slurp sound socks", "chef's kitchen apron", "long life pants",
            "udon wave headband"
        ]
    },
    "jade": {
        "name": "Jade",
        "icon": "💚",
        "storyBlocks": [
            "wearing jade bracelet gift",
            "polishing jade pendant carefully",
            "admiring jade Buddha statue",
            "touching smooth jade stone",
            "receiving jade gift from grandma",
            "looking through jade light",
            "comparing jade colors",
            "putting jade under pillow",
            "showing jade to school friends",
            "wearing lucky jade necklace"
        ],
        "designElements": [
            "jade bangle", "emerald green silk scarf", "carved jade pendant",
            "stone pattern dress", "crystal clarity jacket", "gem stone earrings",
            "precious rock bag", "jade emperor belt", "fortune stone necklace",
            "noble green headband"
        ]
    }
}


def get_all_keyword_ids():
    """Return list of all keyword IDs."""
    return list(KEYWORDS.keys())


def get_keyword(keyword_id, story_count=3):
    """Get a single keyword by ID with random design elements and story blocks."""
    if keyword_id not in KEYWORDS:
        return None
    keyword = KEYWORDS[keyword_id]
    
    # Randomly select design elements (always 3)
    random_elements = random.sample(keyword["designElements"], min(3, len(keyword["designElements"])))
    
    # Randomly select story blocks (configurable count)
    story_count = min(story_count, len(keyword["storyBlocks"]))
    random_stories = random.sample(keyword["storyBlocks"], story_count)
    
    return {
        "id": keyword_id,
        "name": keyword["name"],
        "icon": keyword["icon"],
        "storyBlocks": random_stories,
        "designElements": random_elements,
        "allStoryBlocks": keyword["storyBlocks"]  # For frame selection
    }


def get_keyword_summary(keyword_id):
    """Get keyword without story blocks (for random list)."""
    if keyword_id not in KEYWORDS:
        return None
    keyword = KEYWORDS[keyword_id]
    return {
        "id": keyword_id,
        "name": keyword["name"],
        "icon": keyword["icon"]
    }
