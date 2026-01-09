"""
Story Templates for Storyboard Generator
Templates provide narrative structure with camera views, compositions, and moods for each frame.
"""

STORY_TEMPLATES = [
    {
        "template_id": 1,
        "name": "Festival Journey",
        "theme": "Exploring the festival from arrival to celebration",
        "panels": {
            "2": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "full_body", "description": "Arriving at the festive night market for [activity_1]", "composition": "Wide shot showing environment and character entrance", "mood": "Excited anticipation"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "climax", "view": "face_closeup", "description": "Experiencing the magical moment of [activity_2]", "composition": "Close-up capturing emotional reaction", "mood": "Wonder and joy"}
            ],
            "3": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "full_body", "description": "Arriving at the bustling festival for [activity_1]", "composition": "Wide establishing shot", "mood": "Excitement"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "half_body", "description": "Engaging with [activity_2] in the crowd", "composition": "Medium shot showing interaction", "mood": "Engaged participation"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "climax", "view": "face_closeup", "description": "Experiencing the peak moment of [activity_3]", "composition": "Emotional close-up", "mood": "Pure joy"}
            ],
            "4": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "half_body", "description": "Preparing for the festival with [activity_1]", "composition": "Medium shot of preparation", "mood": "Anticipation"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "full_body", "description": "Arriving and joining [activity_2]", "composition": "Wide shot in busy environment", "mood": "Excitement building"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "rising", "view": "three_quarter", "description": "Participating in [activity_3]", "composition": "Three-quarter view showing action", "mood": "Active engagement"},
                {"panel": 4, "slot": "activity_4", "narrative_type": "climax", "view": "face_closeup", "description": "Celebrating the peak of [activity_4]", "composition": "Intimate emotional moment", "mood": "Overwhelming happiness"}
            ],
            "5": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "full_body", "description": "Beginning the festival day with [activity_1]", "composition": "Wide establishing shot", "mood": "Fresh excitement"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "half_body", "description": "Discovering [activity_2] at the market", "composition": "Medium discovery shot", "mood": "Curious exploration"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "rising", "view": "three_quarter", "description": "Engaging with [activity_3]", "composition": "Dynamic action angle", "mood": "Growing excitement"},
                {"panel": 4, "slot": "activity_4", "narrative_type": "climax", "view": "face_closeup", "description": "Experiencing the magical moment of [activity_4]", "composition": "Emotional close-up", "mood": "Peak joy"},
                {"panel": 5, "slot": "activity_5", "narrative_type": "resolution", "view": "profile", "description": "Reflecting on [activity_5] as evening falls", "composition": "Contemplative side view", "mood": "Peaceful satisfaction"}
            ],
            "6": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "half_body", "description": "Morning preparations with [activity_1]", "composition": "Intimate preparation scene", "mood": "Calm anticipation"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "full_body", "description": "Arriving at the festival for [activity_2]", "composition": "Wide arrival shot", "mood": "Building excitement"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "rising", "view": "three_quarter", "description": "Exploring [activity_3] in the crowd", "composition": "Dynamic exploration angle", "mood": "Active discovery"},
                {"panel": 4, "slot": "activity_4", "narrative_type": "rising", "view": "half_body", "description": "Participating in [activity_4]", "composition": "Engaged participation shot", "mood": "Full engagement"},
                {"panel": 5, "slot": "activity_5", "narrative_type": "climax", "view": "face_closeup", "description": "Experiencing the peak of [activity_5]", "composition": "Emotional climax close-up", "mood": "Overwhelming joy"},
                {"panel": 6, "slot": "activity_6", "narrative_type": "resolution", "view": "profile", "description": "Ending the day with [activity_6]", "composition": "Peaceful reflection angle", "mood": "Contented conclusion"}
            ]
        }
    },
    {
        "template_id": 2,
        "name": "Family Reunion",
        "theme": "Celebrating with family from preparation to togetherness",
        "panels": {
            "2": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "full_body", "description": "Gathering family for [activity_1]", "composition": "Group establishing shot", "mood": "Warm togetherness"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "climax", "view": "face_closeup", "description": "Sharing a special moment during [activity_2]", "composition": "Intimate family moment", "mood": "Love and connection"}
            ],
            "3": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "half_body", "description": "Helping family prepare for [activity_1]", "composition": "Collaborative preparation", "mood": "Cooperative warmth"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "full_body", "description": "Gathering everyone for [activity_2]", "composition": "Full family scene", "mood": "United celebration"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "climax", "view": "face_closeup", "description": "Experiencing the joy of [activity_3] together", "composition": "Personal emotional moment", "mood": "Deep happiness"}
            ],
            "4": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "half_body", "description": "Beginning preparations with [activity_1]", "composition": "Preparation in progress", "mood": "Busy anticipation"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "full_body", "description": "Welcoming family for [activity_2]", "composition": "Arrival and greeting", "mood": "Joyful reunion"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "rising", "view": "three_quarter", "description": "Sharing [activity_3] with loved ones", "composition": "Group interaction", "mood": "Shared enjoyment"},
                {"panel": 4, "slot": "activity_4", "narrative_type": "climax", "view": "face_closeup", "description": "Treasuring the moment of [activity_4]", "composition": "Heartfelt emotion", "mood": "Gratitude and love"}
            ],
            "5": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "full_body", "description": "Setting up for family celebration with [activity_1]", "composition": "Wide preparation scene", "mood": "Excited preparation"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "half_body", "description": "Greeting family members for [activity_2]", "composition": "Warm welcomes", "mood": "Happiness at reunion"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "rising", "view": "three_quarter", "description": "Enjoying [activity_3] together", "composition": "Family bonding", "mood": "Collective joy"},
                {"panel": 4, "slot": "activity_4", "narrative_type": "climax", "view": "face_closeup", "description": "Cherishing [activity_4] with family", "composition": "Emotional peak", "mood": "Love overflowing"},
                {"panel": 5, "slot": "activity_5", "narrative_type": "resolution", "view": "profile", "description": "Ending with peaceful [activity_5]", "composition": "Calm reflection", "mood": "Contentment"}
            ],
            "6": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "half_body", "description": "Early morning [activity_1] preparations", "composition": "Quiet beginning", "mood": "Peaceful start"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "full_body", "description": "Family arriving for [activity_2]", "composition": "Gathering scene", "mood": "Growing warmth"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "rising", "view": "three_quarter", "description": "Working together on [activity_3]", "composition": "Collaboration", "mood": "Teamwork joy"},
                {"panel": 4, "slot": "activity_4", "narrative_type": "rising", "view": "half_body", "description": "Sharing [activity_4] around the table", "composition": "Gathering together", "mood": "United celebration"},
                {"panel": 5, "slot": "activity_5", "narrative_type": "climax", "view": "face_closeup", "description": "Experiencing the special moment of [activity_5]", "composition": "Intimate emotion", "mood": "Heart full"},
                {"panel": 6, "slot": "activity_6", "narrative_type": "resolution", "view": "profile", "description": "Reflecting on [activity_6] as day ends", "composition": "Peaceful conclusion", "mood": "Grateful satisfaction"}
            ]
        }
    },
    {
        "template_id": 3,
        "name": "Discovery Adventure",
        "theme": "Exploring new experiences and finding wonder",
        "panels": {
            "2": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "full_body", "description": "Discovering something new with [activity_1]", "composition": "Moment of discovery", "mood": "Curiosity"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "climax", "view": "face_closeup", "description": "Amazed by [activity_2]", "composition": "Wonder revealed", "mood": "Awe and delight"}
            ],
            "3": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "full_body", "description": "Venturing into [activity_1]", "composition": "Beginning exploration", "mood": "Adventurous spirit"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "half_body", "description": "Encountering [activity_2]", "composition": "Discovery moment", "mood": "Excited curiosity"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "climax", "view": "face_closeup", "description": "Marveling at [activity_3]", "composition": "Amazement captured", "mood": "Wonder"}
            ],
            "4": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "full_body", "description": "Setting out to explore [activity_1]", "composition": "Journey begins", "mood": "Eager exploration"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "half_body", "description": "Finding [activity_2] along the way", "composition": "First discovery", "mood": "Pleasant surprise"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "rising", "view": "three_quarter", "description": "Trying [activity_3] for the first time", "composition": "New experience", "mood": "Thrilled adventure"},
                {"panel": 4, "slot": "activity_4", "narrative_type": "climax", "view": "face_closeup", "description": "Being amazed by [activity_4]", "composition": "Peak wonder", "mood": "Pure amazement"}
            ],
            "5": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "full_body", "description": "Beginning the quest with [activity_1]", "composition": "Wide adventure start", "mood": "Determined curiosity"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "half_body", "description": "Stumbling upon [activity_2]", "composition": "Unexpected find", "mood": "Delighted surprise"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "rising", "view": "three_quarter", "description": "Investigating [activity_3] closely", "composition": "Engaged examination", "mood": "Fascinated focus"},
                {"panel": 4, "slot": "activity_4", "narrative_type": "climax", "view": "face_closeup", "description": "Discovering the magic of [activity_4]", "composition": "Revelation moment", "mood": "Breathtaking wonder"},
                {"panel": 5, "slot": "activity_5", "narrative_type": "resolution", "view": "profile", "description": "Reflecting on the adventure of [activity_5]", "composition": "Contemplative view", "mood": "Satisfied discovery"}
            ],
            "6": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "half_body", "description": "Preparing for exploration with [activity_1]", "composition": "Ready to explore", "mood": "Anticipatory excitement"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "full_body", "description": "Encountering [activity_2] in the festival", "composition": "First sighting", "mood": "Intrigued interest"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "rising", "view": "three_quarter", "description": "Getting closer to [activity_3]", "composition": "Approaching wonder", "mood": "Building excitement"},
                {"panel": 4, "slot": "activity_4", "narrative_type": "rising", "view": "half_body", "description": "Experiencing [activity_4] up close", "composition": "Immersed in discovery", "mood": "Captivated attention"},
                {"panel": 5, "slot": "activity_5", "narrative_type": "climax", "view": "face_closeup", "description": "Being transformed by [activity_5]", "composition": "Emotional revelation", "mood": "Life-changing wonder"},
                {"panel": 6, "slot": "activity_6", "narrative_type": "resolution", "view": "profile", "description": "Cherishing the memory of [activity_6]", "composition": "Grateful reflection", "mood": "Peaceful joy"}
            ]
        }
    },
    {
        "template_id": 4,
        "name": "Traditional Celebration",
        "theme": "Honoring customs and cultural traditions",
        "panels": {
            "2": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "full_body", "description": "Participating in traditional [activity_1]", "composition": "Cultural practice", "mood": "Respectful reverence"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "climax", "view": "face_closeup", "description": "Feeling the spirit of [activity_2]", "composition": "Spiritual connection", "mood": "Deep meaning"}
            ],
            "3": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "half_body", "description": "Learning the tradition of [activity_1]", "composition": "Cultural education", "mood": "Thoughtful learning"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "full_body", "description": "Joining in [activity_2] with community", "composition": "Collective tradition", "mood": "Unity and pride"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "climax", "view": "face_closeup", "description": "Connecting deeply with [activity_3]", "composition": "Spiritual moment", "mood": "Profound respect"}
            ],
            "4": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "half_body", "description": "Preparing for traditional [activity_1]", "composition": "Ritual preparation", "mood": "Careful reverence"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "full_body", "description": "Performing ceremonial [activity_2]", "composition": "Full ritual scene", "mood": "Solemn celebration"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "rising", "view": "three_quarter", "description": "Honoring ancestors with [activity_3]", "composition": "Respectful offering", "mood": "Grateful remembrance"},
                {"panel": 4, "slot": "activity_4", "narrative_type": "climax", "view": "face_closeup", "description": "Receiving blessings through [activity_4]", "composition": "Blessed moment", "mood": "Spiritual peace"}
            ],
            "5": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "full_body", "description": "Beginning sacred tradition with [activity_1]", "composition": "Ceremonial opening", "mood": "Reverent start"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "half_body", "description": "Following customs of [activity_2]", "composition": "Traditional practice", "mood": "Focused devotion"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "rising", "view": "three_quarter", "description": "Joining elders in [activity_3]", "composition": "Intergenerational unity", "mood": "Cultural continuity"},
                {"panel": 4, "slot": "activity_4", "narrative_type": "climax", "view": "face_closeup", "description": "Understanding the meaning of [activity_4]", "composition": "Moment of insight", "mood": "Spiritual awakening"},
                {"panel": 5, "slot": "activity_5", "narrative_type": "resolution", "view": "profile", "description": "Carrying forward [activity_5]", "composition": "Legacy honored", "mood": "Proud heritage"}
            ],
            "6": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "half_body", "description": "Preparing offerings for [activity_1]", "composition": "Sacred preparation", "mood": "Mindful devotion"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "full_body", "description": "Entering sacred space for [activity_2]", "composition": "Ceremonial entry", "mood": "Respectful approach"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "rising", "view": "three_quarter", "description": "Performing ritual [activity_3]", "composition": "Careful execution", "mood": "Precise reverence"},
                {"panel": 4, "slot": "activity_4", "narrative_type": "rising", "view": "half_body", "description": "Sharing tradition of [activity_4]", "composition": "Teaching moment", "mood": "Passing wisdom"},
                {"panel": 5, "slot": "activity_5", "narrative_type": "climax", "view": "face_closeup", "description": "Receiving the blessing of [activity_5]", "composition": "Divine connection", "mood": "Transcendent peace"},
                {"panel": 6, "slot": "activity_6", "narrative_type": "resolution", "view": "profile", "description": "Honoring completion with [activity_6]", "composition": "Ceremonial close", "mood": "Fulfilled gratitude"}
            ]
        }
    },
    {
        "template_id": 5,
        "name": "Festive Performance",
        "theme": "Showcasing talent and entertainment",
        "panels": {
            "2": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "full_body", "description": "Watching spectacular [activity_1]", "composition": "Performance in action", "mood": "Entertained excitement"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "climax", "view": "face_closeup", "description": "Captivated by [activity_2]", "composition": "Mesmerized reaction", "mood": "Thrilled awe"}
            ],
            "3": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "full_body", "description": "Arriving to see [activity_1]", "composition": "Audience perspective", "mood": "Eager anticipation"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "half_body", "description": "Watching [activity_2] unfold", "composition": "Engaged viewing", "mood": "Growing excitement"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "climax", "view": "face_closeup", "description": "Amazed by the finale of [activity_3]", "composition": "Peak excitement", "mood": "Explosive joy"}
            ],
            "4": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "half_body", "description": "Finding spot to watch [activity_1]", "composition": "Settling in", "mood": "Excited preparation"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "full_body", "description": "Performance of [activity_2] begins", "composition": "Show starts", "mood": "Captive attention"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "rising", "view": "three_quarter", "description": "Spectacular moment in [activity_3]", "composition": "Dramatic highlight", "mood": "Breathless amazement"},
                {"panel": 4, "slot": "activity_4", "narrative_type": "climax", "view": "face_closeup", "description": "Grand finale of [activity_4]", "composition": "Ultimate thrill", "mood": "Ecstatic celebration"}
            ],
            "5": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "full_body", "description": "Gathering to watch [activity_1]", "composition": "Crowd assembles", "mood": "Collective anticipation"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "half_body", "description": "Opening act of [activity_2]", "composition": "Performance begins", "mood": "Engaged interest"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "rising", "view": "three_quarter", "description": "Building intensity of [activity_3]", "composition": "Rising action", "mood": "Mounting excitement"},
                {"panel": 4, "slot": "activity_4", "narrative_type": "climax", "view": "face_closeup", "description": "Climactic moment of [activity_4]", "composition": "Peak performance", "mood": "Overwhelming thrill"},
                {"panel": 5, "slot": "activity_5", "narrative_type": "resolution", "view": "profile", "description": "Applauding [activity_5]", "composition": "Appreciative response", "mood": "Satisfied admiration"}
            ],
            "6": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "half_body", "description": "Anticipating the show with [activity_1]", "composition": "Pre-show excitement", "mood": "Buzzing anticipation"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "full_body", "description": "Curtain rises on [activity_2]", "composition": "Grand opening", "mood": "Immediate engagement"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "rising", "view": "three_quarter", "description": "First act highlights with [activity_3]", "composition": "Building momentum", "mood": "Growing fascination"},
                {"panel": 4, "slot": "activity_4", "narrative_type": "rising", "view": "half_body", "description": "Second act featuring [activity_4]", "composition": "Sustained excellence", "mood": "Deepening appreciation"},
                {"panel": 5, "slot": "activity_5", "narrative_type": "climax", "view": "face_closeup", "description": "Spectacular finale with [activity_5]", "composition": "Ultimate spectacle", "mood": "Pure exhilaration"},
                {"panel": 6, "slot": "activity_6", "narrative_type": "resolution", "view": "profile", "description": "Standing ovation for [activity_6]", "composition": "Grateful tribute", "mood": "Joyful celebration"}
            ]
        }
    },
    {
        "template_id": 6,
        "name": "Friendship Quest",
        "theme": "Sharing adventures with friends",
        "panels": {
            "2": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "full_body", "description": "Meeting friends for [activity_1]", "composition": "Friends together", "mood": "Happy reunion"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "climax", "view": "face_closeup", "description": "Laughing together at [activity_2]", "composition": "Shared joy", "mood": "Carefree happiness"}
            ],
            "3": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "full_body", "description": "Planning adventure with friends at [activity_1]", "composition": "Group coordination", "mood": "Playful energy"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "half_body", "description": "Exploring [activity_2] together", "composition": "Shared discovery", "mood": "Collaborative fun"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "climax", "view": "face_closeup", "description": "Creating memories with [activity_3]", "composition": "Friendship bond", "mood": "Cherished togetherness"}
            ],
            "4": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "half_body", "description": "Gathering friends for [activity_1]", "composition": "Group assembly", "mood": "Excited gathering"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "full_body", "description": "Racing through [activity_2] with friends", "composition": "Dynamic group action", "mood": "Competitive fun"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "rising", "view": "three_quarter", "description": "Sharing [activity_3] together", "composition": "Bonding moment", "mood": "Warm connection"},
                {"panel": 4, "slot": "activity_4", "narrative_type": "climax", "view": "face_closeup", "description": "Celebrating friendship during [activity_4]", "composition": "Emotional closeness", "mood": "Deep appreciation"}
            ],
            "5": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "full_body", "description": "Setting out with friends for [activity_1]", "composition": "Group departure", "mood": "Adventure begins"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "half_body", "description": "Discovering [activity_2] as a team", "composition": "Shared exploration", "mood": "Collective excitement"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "rising", "view": "three_quarter", "description": "Competing in [activity_3]", "composition": "Friendly competition", "mood": "Playful rivalry"},
                {"panel": 4, "slot": "activity_4", "narrative_type": "climax", "view": "face_closeup", "description": "Winning together at [activity_4]", "composition": "Victory moment", "mood": "Triumphant joy"},
                {"panel": 5, "slot": "activity_5", "narrative_type": "resolution", "view": "profile", "description": "Promising to do [activity_5] again", "composition": "Future planning", "mood": "Lasting friendship"}
            ],
            "6": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "half_body", "description": "Coordinating with friends about [activity_1]", "composition": "Planning together", "mood": "Strategic excitement"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "full_body", "description": "Arriving together at [activity_2]", "composition": "Unified arrival", "mood": "Team spirit"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "rising", "view": "three_quarter", "description": "Working together on [activity_3]", "composition": "Cooperation", "mood": "Supportive teamwork"},
                {"panel": 4, "slot": "activity_4", "narrative_type": "rising", "view": "half_body", "description": "Encouraging each other through [activity_4]", "composition": "Mutual support", "mood": "Uplifting unity"},
                {"panel": 5, "slot": "activity_5", "narrative_type": "climax", "view": "face_closeup", "description": "Achieving goal with [activity_5]", "composition": "Shared victory", "mood": "Collective triumph"},
                {"panel": 6, "slot": "activity_6", "narrative_type": "resolution", "view": "profile", "description": "Reflecting on friendship through [activity_6]", "composition": "Grateful bonds", "mood": "Enduring connection"}
            ]
        }
    },
    {
        "template_id": 7,
        "name": "Culinary Journey",
        "theme": "Discovering and enjoying festive foods",
        "panels": {
            "2": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "full_body", "description": "Approaching delicious [activity_1]", "composition": "Food discovery", "mood": "Hungry anticipation"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "climax", "view": "face_closeup", "description": "Savoring the taste of [activity_2]", "composition": "Taste experience", "mood": "Delicious satisfaction"}
            ],
            "3": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "half_body", "description": "Preparing ingredients for [activity_1]", "composition": "Cooking preparation", "mood": "Focused creation"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "full_body", "description": "Making traditional [activity_2]", "composition": "Culinary craft", "mood": "Creative engagement"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "climax", "view": "face_closeup", "description": "Tasting the final [activity_3]", "composition": "First bite joy", "mood": "Culinary delight"}
            ],
            "4": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "half_body", "description": "Shopping for ingredients at [activity_1]", "composition": "Market selection", "mood": "Careful choosing"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "full_body", "description": "Cooking festive [activity_2]", "composition": "Kitchen activity", "mood": "Productive cooking"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "rising", "view": "three_quarter", "description": "Presenting beautiful [activity_3]", "composition": "Food display", "mood": "Proud presentation"},
                {"panel": 4, "slot": "activity_4", "narrative_type": "climax", "view": "face_closeup", "description": "Enjoying delicious [activity_4]", "composition": "Taste satisfaction", "mood": "Blissful indulgence"}
            ],
            "5": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "full_body", "description": "Exploring food stalls at [activity_1]", "composition": "Market browsing", "mood": "Curious exploration"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "half_body", "description": "Trying sample of [activity_2]", "composition": "Taste testing", "mood": "Adventurous sampling"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "rising", "view": "three_quarter", "description": "Ordering favorite [activity_3]", "composition": "Selection made", "mood": "Excited decision"},
                {"panel": 4, "slot": "activity_4", "narrative_type": "climax", "view": "face_closeup", "description": "Experiencing amazing [activity_4]", "composition": "Flavor explosion", "mood": "Taste ecstasy"},
                {"panel": 5, "slot": "activity_5", "narrative_type": "resolution", "view": "profile", "description": "Satisfied after [activity_5]", "composition": "Contentment", "mood": "Happy fullness"}
            ],
            "6": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "half_body", "description": "Gathering ingredients for [activity_1]", "composition": "Ingredient prep", "mood": "Organized preparation"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "full_body", "description": "Beginning to cook [activity_2]", "composition": "Cooking starts", "mood": "Active creation"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "rising", "view": "three_quarter", "description": "Adding special touch to [activity_3]", "composition": "Careful refinement", "mood": "Artistic precision"},
                {"panel": 4, "slot": "activity_4", "narrative_type": "rising", "view": "half_body", "description": "Plating beautiful [activity_4]", "composition": "Visual presentation", "mood": "Aesthetic pride"},
                {"panel": 5, "slot": "activity_5", "narrative_type": "climax", "view": "face_closeup", "description": "First delicious bite of [activity_5]", "composition": "Taste revelation", "mood": "Culinary perfection"},
                {"panel": 6, "slot": "activity_6", "narrative_type": "resolution", "view": "profile", "description": "Sharing recipe of [activity_6]", "composition": "Generous sharing", "mood": "Community connection"}
            ]
        }
    },
    {
        "template_id": 8,
        "name": "Lucky Wishes",
        "theme": "Making wishes and receiving blessings",
        "panels": {
            "2": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "full_body", "description": "Preparing wish with [activity_1]", "composition": "Hopeful preparation", "mood": "Optimistic hope"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "climax", "view": "face_closeup", "description": "Making heartfelt wish at [activity_2]", "composition": "Sincere desire", "mood": "Hopeful belief"}
            ],
            "3": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "half_body", "description": "Writing wishes for [activity_1]", "composition": "Thoughtful writing", "mood": "Reflective hoping"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "full_body", "description": "Offering wishes at [activity_2]", "composition": "Ceremonial offering", "mood": "Reverent hope"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "climax", "view": "face_closeup", "description": "Believing in [activity_3]", "composition": "Faith moment", "mood": "Powerful conviction"}
            ],
            "4": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "half_body", "description": "Selecting symbols for [activity_1]", "composition": "Lucky selection", "mood": "Hopeful choosing"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "full_body", "description": "Participating in [activity_2] ritual", "composition": "Blessing ceremony", "mood": "Reverent participation"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "rising", "view": "three_quarter", "description": "Receiving good fortune from [activity_3]", "composition": "Blessing received", "mood": "Grateful acceptance"},
                {"panel": 4, "slot": "activity_4", "narrative_type": "climax", "view": "face_closeup", "description": "Feeling blessed by [activity_4]", "composition": "Divine grace", "mood": "Blessed gratitude"}
            ],
            "5": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "full_body", "description": "Approaching sacred place for [activity_1]", "composition": "Pilgrimage approach", "mood": "Humble seeking"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "half_body", "description": "Preparing offering for [activity_2]", "composition": "Respectful offering", "mood": "Sincere devotion"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "rising", "view": "three_quarter", "description": "Praying during [activity_3]", "composition": "Prayer posture", "mood": "Deep supplication"},
                {"panel": 4, "slot": "activity_4", "narrative_type": "climax", "view": "face_closeup", "description": "Receiving answer through [activity_4]", "composition": "Divine response", "mood": "Spiritual clarity"},
                {"panel": 5, "slot": "activity_5", "narrative_type": "resolution", "view": "profile", "description": "Carrying blessing of [activity_5]", "composition": "Blessed departure", "mood": "Peaceful assurance"}
            ],
            "6": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "half_body", "description": "Preparing heart for [activity_1]", "composition": "Spiritual readiness", "mood": "Quiet preparation"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "full_body", "description": "Entering sacred space of [activity_2]", "composition": "Reverent entry", "mood": "Holy anticipation"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "rising", "view": "three_quarter", "description": "Offering prayers with [activity_3]", "composition": "Prayerful devotion", "mood": "Earnest seeking"},
                {"panel": 4, "slot": "activity_4", "narrative_type": "rising", "view": "half_body", "description": "Meditating on [activity_4]", "composition": "Contemplative stillness", "mood": "Deep reflection"},
                {"panel": 5, "slot": "activity_5", "narrative_type": "climax", "view": "face_closeup", "description": "Experiencing divine presence in [activity_5]", "composition": "Transcendent moment", "mood": "Overwhelming grace"},
                {"panel": 6, "slot": "activity_6", "narrative_type": "resolution", "view": "profile", "description": "Leaving with blessing of [activity_6]", "composition": "Transformed exit", "mood": "Renewed spirit"}
            ]
        }
    },
    {
        "template_id": 9,
        "name": "Night Market Magic",
        "theme": "Wandering through vibrant festival atmosphere",
        "panels": {
            "2": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "full_body", "description": "Entering glowing night market for [activity_1]", "composition": "Atmospheric entrance", "mood": "Enchanted wonder"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "climax", "view": "face_closeup", "description": "Mesmerized by lights of [activity_2]", "composition": "Illuminated face", "mood": "Magical amazement"}
            ],
            "3": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "full_body", "description": "Wandering into festival area of [activity_1]", "composition": "Wide atmospheric shot", "mood": "Curious exploration"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "half_body", "description": "Pausing to admire [activity_2]", "composition": "Appreciative viewing", "mood": "Aesthetic pleasure"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "climax", "view": "face_closeup", "description": "Captivated by beauty of [activity_3]", "composition": "Enchanted expression", "mood": "Spellbound wonder"}
            ],
            "4": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "half_body", "description": "Stepping into twilight festival with [activity_1]", "composition": "Dusk transition", "mood": "Magical hour"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "full_body", "description": "Walking through illuminated [activity_2]", "composition": "Glowing pathway", "mood": "Dreamy wandering"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "rising", "view": "three_quarter", "description": "Discovering hidden gem of [activity_3]", "composition": "Secret finding", "mood": "Delighted discovery"},
                {"panel": 4, "slot": "activity_4", "narrative_type": "climax", "view": "face_closeup", "description": "Lost in magic of [activity_4]", "composition": "Transported wonder", "mood": "Ethereal bliss"}
            ],
            "5": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "full_body", "description": "Entering night market gateway at [activity_1]", "composition": "Portal entrance", "mood": "Threshold excitement"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "half_body", "description": "Browsing colorful stalls of [activity_2]", "composition": "Vibrant exploration", "mood": "Sensory delight"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "rising", "view": "three_quarter", "description": "Finding treasure at [activity_3]", "composition": "Discovery moment", "mood": "Excited finding"},
                {"panel": 4, "slot": "activity_4", "narrative_type": "climax", "view": "face_closeup", "description": "Experiencing peak of [activity_4]", "composition": "Magical realization", "mood": "Pure enchantment"},
                {"panel": 5, "slot": "activity_5", "narrative_type": "resolution", "view": "profile", "description": "Leaving with memories of [activity_5]", "composition": "Reflective departure", "mood": "Nostalgic happiness"}
            ],
            "6": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "half_body", "description": "Anticipating night market adventure at [activity_1]", "composition": "Expectant arrival", "mood": "Buzzing excitement"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "full_body", "description": "Immersing in atmosphere of [activity_2]", "composition": "Full immersion", "mood": "Sensory overload"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "rising", "view": "three_quarter", "description": "Engaging with vendors at [activity_3]", "composition": "Interactive moment", "mood": "Social connection"},
                {"panel": 4, "slot": "activity_4", "narrative_type": "rising", "view": "half_body", "description": "Sampling delights of [activity_4]", "composition": "Tasting experience", "mood": "Culinary adventure"},
                {"panel": 5, "slot": "activity_5", "narrative_type": "climax", "view": "face_closeup", "description": "Finding perfect moment in [activity_5]", "composition": "Peak experience", "mood": "Transcendent joy"},
                {"panel": 6, "slot": "activity_6", "narrative_type": "resolution", "view": "profile", "description": "Treasuring night of [activity_6]", "composition": "Grateful conclusion", "mood": "Blessed memories"}
            ]
        }
    },
    {
        "template_id": 10,
        "name": "Generational Bonds",
        "theme": "Connecting across generations and honoring elders",
        "panels": {
            "2": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "full_body", "description": "Learning from elders about [activity_1]", "composition": "Teaching moment", "mood": "Respectful listening"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "climax", "view": "face_closeup", "description": "Understanding wisdom of [activity_2]", "composition": "Insight received", "mood": "Grateful comprehension"}
            ],
            "3": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "half_body", "description": "Sitting with grandparents for [activity_1]", "composition": "Intergenerational gathering", "mood": "Peaceful togetherness"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "full_body", "description": "Participating in family [activity_2]", "composition": "Shared tradition", "mood": "Connected heritage"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "climax", "view": "face_closeup", "description": "Receiving blessing through [activity_3]", "composition": "Elder's blessing", "mood": "Honored gratitude"}
            ],
            "4": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "half_body", "description": "Helping grandparents with [activity_1]", "composition": "Service to elders", "mood": "Caring respect"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "full_body", "description": "Learning traditional skills of [activity_2]", "composition": "Knowledge transfer", "mood": "Eager learning"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "rising", "view": "three_quarter", "description": "Hearing family stories during [activity_3]", "composition": "Storytelling moment", "mood": "Captive interest"},
                {"panel": 4, "slot": "activity_4", "narrative_type": "climax", "view": "face_closeup", "description": "Feeling connected through [activity_4]", "composition": "Emotional bond", "mood": "Deep belonging"}
            ],
            "5": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "full_body", "description": "Gathering three generations for [activity_1]", "composition": "Family assembly", "mood": "Unified heritage"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "half_body", "description": "Observing elder wisdom in [activity_2]", "composition": "Respectful watching", "mood": "Admiring reverence"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "rising", "view": "three_quarter", "description": "Practicing alongside grandparents with [activity_3]", "composition": "Side by side", "mood": "Shared experience"},
                {"panel": 4, "slot": "activity_4", "narrative_type": "climax", "view": "face_closeup", "description": "Receiving approval for [activity_4]", "composition": "Elder's pride", "mood": "Validated achievement"},
                {"panel": 5, "slot": "activity_5", "narrative_type": "resolution", "view": "profile", "description": "Promising to continue [activity_5]", "composition": "Legacy commitment", "mood": "Solemn dedication"}
            ],
            "6": [
                {"panel": 1, "slot": "activity_1", "narrative_type": "establishing", "view": "half_body", "description": "Preparing to honor elders with [activity_1]", "composition": "Respectful preparation", "mood": "Dutiful care"},
                {"panel": 2, "slot": "activity_2", "narrative_type": "rising", "view": "full_body", "description": "Presenting offering to grandparents at [activity_2]", "composition": "Ceremonial respect", "mood": "Filial devotion"},
                {"panel": 3, "slot": "activity_3", "narrative_type": "rising", "view": "three_quarter", "description": "Listening to life lessons during [activity_3]", "composition": "Attentive learning", "mood": "Humble reception"},
                {"panel": 4, "slot": "activity_4", "narrative_type": "rising", "view": "half_body", "description": "Sharing accomplishments through [activity_4]", "composition": "Proud sharing", "mood": "Seeking approval"},
                {"panel": 5, "slot": "activity_5", "narrative_type": "climax", "view": "face_closeup", "description": "Receiving ancestral blessing in [activity_5]", "composition": "Sacred transmission", "mood": "Profound gratitude"},
                {"panel": 6, "slot": "activity_6", "narrative_type": "resolution", "view": "profile", "description": "Carrying forward family legacy through [activity_6]", "composition": "Future guardian", "mood": "Honored responsibility"}
            ]
        }
    }
,
    {
        "template_id": 11,
        "name": "Pet Playtime",
        "theme": "Fun adventures with beloved animal friends",
        "panels": {
            "2": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Meeting fluffy friend for [activity_1]",
                    "composition": "Happy greeting with pet",
                    "mood": "Excited love"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Giggling while playing [activity_2]",
                    "composition": "Joyful laughter",
                    "mood": "Pure happiness"
                }
            ],
            "3": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Waking up excited for [activity_1] with pet",
                    "composition": "Morning cuddles",
                    "mood": "Cozy warmth"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Running around during [activity_2]",
                    "composition": "Playful chase",
                    "mood": "Energetic fun"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Hugging pet after [activity_3]",
                    "composition": "Loving embrace",
                    "mood": "Tender love"
                }
            ],
            "4": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Preparing treats for [activity_1]",
                    "composition": "Caring preparation",
                    "mood": "Thoughtful kindness"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Playing fetch during [activity_2]",
                    "composition": "Active play",
                    "mood": "Bouncy energy"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Teaching tricks for [activity_3]",
                    "composition": "Patient training",
                    "mood": "Proud achievement"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Snuggling together after [activity_4]",
                    "composition": "Peaceful cuddles",
                    "mood": "Unconditional love"
                }
            ],
            "5": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Starting the day with [activity_1]",
                    "composition": "Morning routine",
                    "mood": "Fresh excitement"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Going for walk during [activity_2]",
                    "composition": "Outdoor adventure",
                    "mood": "Happy exploration"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Making new friends at [activity_3]",
                    "composition": "Social play",
                    "mood": "Friendly excitement"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Best moment of [activity_4]",
                    "composition": "Peak joy",
                    "mood": "Overflowing happiness"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Tired but happy after [activity_5]",
                    "composition": "Sleepy contentment",
                    "mood": "Peaceful rest"
                }
            ],
            "6": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Greeting pet good morning for [activity_1]",
                    "composition": "Loving wake-up",
                    "mood": "Eager affection"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Feeding time during [activity_2]",
                    "composition": "Caring responsibility",
                    "mood": "Nurturing love"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Playing games with [activity_3]",
                    "composition": "Silly fun",
                    "mood": "Giggly play"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Grooming pet during [activity_4]",
                    "composition": "Gentle care",
                    "mood": "Tender attention"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Sharing special moment in [activity_5]",
                    "composition": "Heart connection",
                    "mood": "Deep bond"
                },
                {
                    "panel": 6,
                    "slot": "activity_6",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Saying goodnight after [activity_6]",
                    "composition": "Sweet farewell",
                    "mood": "Loving dreams"
                }
            ]
        }
    },
    {
        "template_id": 12,
        "name": "Birthday Surprise",
        "theme": "Celebrating a special birthday with joy and surprises",
        "panels": {
            "2": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Waking up excited for [activity_1]",
                    "composition": "Birthday morning",
                    "mood": "Thrilled anticipation"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Blowing candles during [activity_2]",
                    "composition": "Wish moment",
                    "mood": "Magical happiness"
                }
            ],
            "3": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Putting on party clothes for [activity_1]",
                    "composition": "Getting ready",
                    "mood": "Excited preparation"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Opening presents during [activity_2]",
                    "composition": "Surprise unwrapping",
                    "mood": "Delighted discovery"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Making birthday wish at [activity_3]",
                    "composition": "Candlelit face",
                    "mood": "Hopeful joy"
                }
            ],
            "4": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Decorating for [activity_1]",
                    "composition": "Colorful setup",
                    "mood": "Creative excitement"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Welcoming friends for [activity_2]",
                    "composition": "Happy arrivals",
                    "mood": "Joyful gathering"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Playing party games at [activity_3]",
                    "composition": "Fun activities",
                    "mood": "Playful competition"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Seeing birthday cake at [activity_4]",
                    "composition": "Amazed expression",
                    "mood": "Overwhelming joy"
                }
            ],
            "5": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Birthday morning surprise with [activity_1]",
                    "composition": "Wake-up celebration",
                    "mood": "Startled delight"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Special breakfast for [activity_2]",
                    "composition": "Yummy treats",
                    "mood": "Pampered happiness"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Party time during [activity_3]",
                    "composition": "Celebration scene",
                    "mood": "Festive energy"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Making wish during [activity_4]",
                    "composition": "Glowing candlelight",
                    "mood": "Magical moment"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Happy memories from [activity_5]",
                    "composition": "Grateful reflection",
                    "mood": "Blessed feeling"
                }
            ],
            "6": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Counting down to [activity_1]",
                    "composition": "Eager anticipation",
                    "mood": "Bubbling excitement"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Surprise party for [activity_2]",
                    "composition": "Big reveal",
                    "mood": "Shocked joy"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Dancing and singing at [activity_3]",
                    "composition": "Party moves",
                    "mood": "Carefree fun"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Opening favorite gift at [activity_4]",
                    "composition": "Treasure revealed",
                    "mood": "Ecstatic discovery"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Birthday song during [activity_5]",
                    "composition": "Center of attention",
                    "mood": "Loved celebration"
                },
                {
                    "panel": 6,
                    "slot": "activity_6",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Thankful heart after [activity_6]",
                    "composition": "Peaceful gratitude",
                    "mood": "Complete happiness"
                }
            ]
        }
    },
    {
        "template_id": 13,
        "name": "Garden Adventure",
        "theme": "Discovering natures wonders in the garden",
        "panels": {
            "2": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Stepping into garden for [activity_1]",
                    "composition": "Nature entrance",
                    "mood": "Curious wonder"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Amazed by butterfly during [activity_2]",
                    "composition": "Nature magic",
                    "mood": "Gentle awe"
                }
            ],
            "3": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Starting garden exploration with [activity_1]",
                    "composition": "Adventure begins",
                    "mood": "Eager curiosity"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Finding tiny creatures during [activity_2]",
                    "composition": "Small discoveries",
                    "mood": "Fascinated attention"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Smelling beautiful flowers at [activity_3]",
                    "composition": "Sensory delight",
                    "mood": "Sweet happiness"
                }
            ],
            "4": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Getting gardening tools for [activity_1]",
                    "composition": "Ready to dig",
                    "mood": "Helpful enthusiasm"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Planting seeds during [activity_2]",
                    "composition": "Creating life",
                    "mood": "Nurturing care"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Watering plants at [activity_3]",
                    "composition": "Gentle shower",
                    "mood": "Patient tending"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Watching plant grow after [activity_4]",
                    "composition": "Growth miracle",
                    "mood": "Proud amazement"
                }
            ],
            "5": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Morning dew exploration at [activity_1]",
                    "composition": "Fresh start",
                    "mood": "Peaceful wonder"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Meeting garden friends during [activity_2]",
                    "composition": "Bug encounters",
                    "mood": "Friendly curiosity"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Picking vegetables at [activity_3]",
                    "composition": "Harvest time",
                    "mood": "Accomplished pride"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Finding rainbow flower at [activity_4]",
                    "composition": "Special discovery",
                    "mood": "Magical delight"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Resting under tree after [activity_5]",
                    "composition": "Nature peace",
                    "mood": "Serene contentment"
                }
            ],
            "6": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Putting on sun hat for [activity_1]",
                    "composition": "Adventure prep",
                    "mood": "Ready excitement"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Exploring flower beds during [activity_2]",
                    "composition": "Colorful journey",
                    "mood": "Visual delight"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Building fairy house at [activity_3]",
                    "composition": "Creative play",
                    "mood": "Imaginative fun"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Catching raindrops during [activity_4]",
                    "composition": "Playful weather",
                    "mood": "Silly joy"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Seeing rainbow after [activity_5]",
                    "composition": "Nature reward",
                    "mood": "Breathless wonder"
                },
                {
                    "panel": 6,
                    "slot": "activity_6",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Dreaming of tomorrows [activity_6]",
                    "composition": "Hopeful ending",
                    "mood": "Anticipating joy"
                }
            ]
        }
    },
    {
        "template_id": 14,
        "name": "Beach Day Fun",
        "theme": "Sunny adventures by the sea",
        "panels": {
            "2": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Arriving at beach for [activity_1]",
                    "composition": "Ocean greeting",
                    "mood": "Excited arrival"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Splashing in waves during [activity_2]",
                    "composition": "Water joy",
                    "mood": "Refreshing happiness"
                }
            ],
            "3": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Setting up umbrella for [activity_1]",
                    "composition": "Beach camp",
                    "mood": "Settling in"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Building sandcastle during [activity_2]",
                    "composition": "Sandy creation",
                    "mood": "Creative focus"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Finding seashell at [activity_3]",
                    "composition": "Treasure moment",
                    "mood": "Delighted discovery"
                }
            ],
            "4": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Packing beach bag for [activity_1]",
                    "composition": "Excited preparation",
                    "mood": "Eager anticipation"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Running on sand during [activity_2]",
                    "composition": "Barefoot freedom",
                    "mood": "Wild joy"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Swimming in ocean at [activity_3]",
                    "composition": "Water adventure",
                    "mood": "Brave fun"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Watching sunset after [activity_4]",
                    "composition": "Golden glow",
                    "mood": "Peaceful wonder"
                }
            ],
            "5": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "First sight of ocean at [activity_1]",
                    "composition": "Ocean reveal",
                    "mood": "Awestruck excitement"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Digging in sand during [activity_2]",
                    "composition": "Sandy play",
                    "mood": "Absorbed creation"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Chasing waves at [activity_3]",
                    "composition": "Wave game",
                    "mood": "Giggly excitement"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Eating ice cream during [activity_4]",
                    "composition": "Sweet treat",
                    "mood": "Tasty happiness"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Tired and happy after [activity_5]",
                    "composition": "Beach dreams",
                    "mood": "Sun-kissed contentment"
                }
            ],
            "6": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Applying sunscreen for [activity_1]",
                    "composition": "Getting ready",
                    "mood": "Careful preparation"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "First step in water at [activity_2]",
                    "composition": "Cool splash",
                    "mood": "Refreshing thrill"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Making sand art during [activity_3]",
                    "composition": "Beach creativity",
                    "mood": "Artistic joy"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Collecting shells at [activity_4]",
                    "composition": "Treasure hunt",
                    "mood": "Curious searching"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Perfect wave moment at [activity_5]",
                    "composition": "Ocean magic",
                    "mood": "Pure exhilaration"
                },
                {
                    "panel": 6,
                    "slot": "activity_6",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Saying goodbye to beach after [activity_6]",
                    "composition": "Sunset farewell",
                    "mood": "Grateful memories"
                }
            ]
        }
    },
    {
        "template_id": 15,
        "name": "Bedtime Story",
        "theme": "Cozy journey from day to dreamland",
        "panels": {
            "2": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Getting cozy for [activity_1]",
                    "composition": "Bedtime setting",
                    "mood": "Sleepy comfort"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Drifting to sleep during [activity_2]",
                    "composition": "Peaceful closing",
                    "mood": "Sweet dreams"
                }
            ],
            "3": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Bath time fun with [activity_1]",
                    "composition": "Bubbly play",
                    "mood": "Splashy giggles"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Putting on pajamas for [activity_2]",
                    "composition": "Cozy dressing",
                    "mood": "Soft comfort"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Goodnight kiss after [activity_3]",
                    "composition": "Loving moment",
                    "mood": "Secure love"
                }
            ],
            "4": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Finishing playtime with [activity_1]",
                    "composition": "Day winding down",
                    "mood": "Gentle transition"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Warm bath during [activity_2]",
                    "composition": "Relaxing soak",
                    "mood": "Calming peace"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Story time at [activity_3]",
                    "composition": "Book magic",
                    "mood": "Imagination wonder"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Dreaming sweetly after [activity_4]",
                    "composition": "Peaceful sleep",
                    "mood": "Safe dreams"
                }
            ],
            "5": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Sun setting during [activity_1]",
                    "composition": "Evening begins",
                    "mood": "Quiet transition"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Tidying toys after [activity_2]",
                    "composition": "Responsible care",
                    "mood": "Helpful spirit"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Brushing teeth during [activity_3]",
                    "composition": "Healthy routine",
                    "mood": "Good habits"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Hugging stuffed friend at [activity_4]",
                    "composition": "Cuddly comfort",
                    "mood": "Secure warmth"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Stargazing before [activity_5]",
                    "composition": "Dreamy wonder",
                    "mood": "Magical peace"
                }
            ],
            "6": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Evening snack time with [activity_1]",
                    "composition": "Cozy kitchen",
                    "mood": "Warm tummy"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Bubble bath fun at [activity_2]",
                    "composition": "Splashing joy",
                    "mood": "Clean happiness"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Choosing favorite book for [activity_3]",
                    "composition": "Excited selection",
                    "mood": "Story anticipation"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Snuggling in bed during [activity_4]",
                    "composition": "Cozy nest",
                    "mood": "Wrapped warmth"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Listening to lullaby at [activity_5]",
                    "composition": "Musical peace",
                    "mood": "Soothed heart"
                },
                {
                    "panel": 6,
                    "slot": "activity_6",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Sweet dreams of [activity_6]",
                    "composition": "Dream clouds",
                    "mood": "Floating wonder"
                }
            ]
        }
    },
    {
        "template_id": 16,
        "name": "Playground Heroes",
        "theme": "Brave adventures on the playground",
        "panels": {
            "2": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Racing to playground for [activity_1]",
                    "composition": "Eager arrival",
                    "mood": "Bursting energy"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Flying high on swing during [activity_2]",
                    "composition": "Soaring joy",
                    "mood": "Free happiness"
                }
            ],
            "3": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Entering playground for [activity_1]",
                    "composition": "Adventure start",
                    "mood": "Excited anticipation"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Climbing high during [activity_2]",
                    "composition": "Brave ascent",
                    "mood": "Determined courage"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Reaching the top at [activity_3]",
                    "composition": "Victory moment",
                    "mood": "Proud achievement"
                }
            ],
            "4": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Choosing first activity with [activity_1]",
                    "composition": "Exciting choice",
                    "mood": "Happy decision"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Sliding down big slide at [activity_2]",
                    "composition": "Speedy descent",
                    "mood": "Thrilling rush"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Playing pretend during [activity_3]",
                    "composition": "Imagination play",
                    "mood": "Creative adventure"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Making new friend at [activity_4]",
                    "composition": "Friendship spark",
                    "mood": "Connected joy"
                }
            ],
            "5": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Spotting playground for [activity_1]",
                    "composition": "Destination seen",
                    "mood": "Rising excitement"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Testing monkey bars during [activity_2]",
                    "composition": "Strength challenge",
                    "mood": "Focused effort"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Racing friends at [activity_3]",
                    "composition": "Friendly competition",
                    "mood": "Playful rivalry"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Conquering fear at [activity_4]",
                    "composition": "Brave moment",
                    "mood": "Triumphant courage"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Resting happily after [activity_5]",
                    "composition": "Tired triumph",
                    "mood": "Satisfied exhaustion"
                }
            ],
            "6": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Getting ready for [activity_1]",
                    "composition": "Preparation moment",
                    "mood": "Eager readiness"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "First climb of [activity_2]",
                    "composition": "Starting adventure",
                    "mood": "Brave beginning"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Playing tag during [activity_3]",
                    "composition": "Chasing fun",
                    "mood": "Energetic joy"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Helping friend at [activity_4]",
                    "composition": "Kind gesture",
                    "mood": "Caring heart"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Best jump ever during [activity_5]",
                    "composition": "Peak achievement",
                    "mood": "Ecstatic pride"
                },
                {
                    "panel": 6,
                    "slot": "activity_6",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Waving goodbye after [activity_6]",
                    "composition": "Happy farewell",
                    "mood": "Promise to return"
                }
            ]
        }
    },
    {
        "template_id": 17,
        "name": "Rainy Day Magic",
        "theme": "Finding indoor fun and cozy adventures",
        "panels": {
            "2": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Watching rain from window for [activity_1]",
                    "composition": "Cozy observation",
                    "mood": "Peaceful curiosity"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Giggling during [activity_2]",
                    "composition": "Pure joy",
                    "mood": "Indoor happiness"
                }
            ],
            "3": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Noticing rainy day at [activity_1]",
                    "composition": "Weather reveal",
                    "mood": "Cozy realization"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Building blanket fort for [activity_2]",
                    "composition": "Creative construction",
                    "mood": "Imaginative excitement"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Hiding in fort during [activity_3]",
                    "composition": "Secret joy",
                    "mood": "Cozy delight"
                }
            ],
            "4": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Listening to rain during [activity_1]",
                    "composition": "Sound appreciation",
                    "mood": "Calm wonder"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Arts and crafts at [activity_2]",
                    "composition": "Creative play",
                    "mood": "Focused fun"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Baking cookies during [activity_3]",
                    "composition": "Kitchen helpers",
                    "mood": "Yummy anticipation"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Eating warm cookies at [activity_4]",
                    "composition": "Taste victory",
                    "mood": "Delicious happiness"
                }
            ],
            "5": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Waking to rain sounds at [activity_1]",
                    "composition": "Cozy morning",
                    "mood": "Sleepy comfort"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Hot chocolate time during [activity_2]",
                    "composition": "Warm drink",
                    "mood": "Toasty warmth"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Playing board games at [activity_3]",
                    "composition": "Family fun",
                    "mood": "Competitive giggles"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Puddle jumping outside at [activity_4]",
                    "composition": "Splash adventure",
                    "mood": "Wild joy"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Drying off happy after [activity_5]",
                    "composition": "Warm again",
                    "mood": "Contented tired"
                }
            ],
            "6": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Planning rainy activities for [activity_1]",
                    "composition": "Ideas forming",
                    "mood": "Creative thinking"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Dance party during [activity_2]",
                    "composition": "Living room moves",
                    "mood": "Energetic fun"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Drawing pictures at [activity_3]",
                    "composition": "Artistic focus",
                    "mood": "Creative peace"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Reading stories during [activity_4]",
                    "composition": "Book adventure",
                    "mood": "Imagination flight"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Seeing rainbow appear at [activity_5]",
                    "composition": "Nature surprise",
                    "mood": "Magical wonder"
                },
                {
                    "panel": 6,
                    "slot": "activity_6",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Thankful for rainy day at [activity_6]",
                    "composition": "Grateful reflection",
                    "mood": "Appreciated day"
                }
            ]
        }
    },
    {
        "template_id": 18,
        "name": "Art Studio Fun",
        "theme": "Creating colorful masterpieces",
        "panels": {
            "2": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Setting up art supplies for [activity_1]",
                    "composition": "Creative preparation",
                    "mood": "Excited anticipation"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Proud of creation after [activity_2]",
                    "composition": "Artist triumph",
                    "mood": "Creative pride"
                }
            ],
            "3": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Choosing colors for [activity_1]",
                    "composition": "Color selection",
                    "mood": "Decision excitement"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Painting carefully during [activity_2]",
                    "composition": "Focused creation",
                    "mood": "Absorbed concentration"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Showing artwork at [activity_3]",
                    "composition": "Presentation pride",
                    "mood": "Joyful accomplishment"
                }
            ],
            "4": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Wearing art smock for [activity_1]",
                    "composition": "Ready to create",
                    "mood": "Prepared excitement"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Mixing paints during [activity_2]",
                    "composition": "Color magic",
                    "mood": "Experimental joy"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Adding special details at [activity_3]",
                    "composition": "Careful touch",
                    "mood": "Precise focus"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Stepping back to admire at [activity_4]",
                    "composition": "Artist satisfaction",
                    "mood": "Proud achievement"
                }
            ],
            "5": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Entering art space for [activity_1]",
                    "composition": "Creative space",
                    "mood": "Inspired feeling"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Sketching ideas during [activity_2]",
                    "composition": "Planning creation",
                    "mood": "Thoughtful imagination"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Using different materials at [activity_3]",
                    "composition": "Mixed media",
                    "mood": "Adventurous creating"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Finishing masterpiece at [activity_4]",
                    "composition": "Final flourish",
                    "mood": "Accomplished joy"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Gifting art to someone at [activity_5]",
                    "composition": "Generous sharing",
                    "mood": "Giving happiness"
                }
            ],
            "6": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Looking at blank canvas for [activity_1]",
                    "composition": "Possibility moment",
                    "mood": "Wondering excitement"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "First brushstroke during [activity_2]",
                    "composition": "Beginning creation",
                    "mood": "Bold start"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Getting messy with [activity_3]",
                    "composition": "Happy mess",
                    "mood": "Carefree creation"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Adding glitter at [activity_4]",
                    "composition": "Sparkle magic",
                    "mood": "Dazzling delight"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Declaring it done at [activity_5]",
                    "composition": "Artist decision",
                    "mood": "Satisfied completion"
                },
                {
                    "panel": 6,
                    "slot": "activity_6",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Hanging art on wall after [activity_6]",
                    "composition": "Display pride",
                    "mood": "Lasting accomplishment"
                }
            ]
        }
    },
    {
        "template_id": 19,
        "name": "Treehouse Treasure",
        "theme": "Secret hideaway adventures",
        "panels": {
            "2": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Climbing up to treehouse for [activity_1]",
                    "composition": "Ascending adventure",
                    "mood": "Eager exploration"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Looking out at view during [activity_2]",
                    "composition": "King of the world",
                    "mood": "Triumphant joy"
                }
            ],
            "3": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Approaching secret treehouse for [activity_1]",
                    "composition": "Secret spot",
                    "mood": "Mysterious excitement"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Setting up hideout during [activity_2]",
                    "composition": "Personal space",
                    "mood": "Creative organizing"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Feeling like captain at [activity_3]",
                    "composition": "Pretend adventure",
                    "mood": "Imaginative power"
                }
            ],
            "4": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Packing supplies for [activity_1]",
                    "composition": "Adventure prep",
                    "mood": "Organized excitement"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Making the climb during [activity_2]",
                    "composition": "Brave ascent",
                    "mood": "Determined courage"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Decorating hideout at [activity_3]",
                    "composition": "Personal touches",
                    "mood": "Creative ownership"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Spotting bird nest at [activity_4]",
                    "composition": "Nature discovery",
                    "mood": "Wonder amazement"
                }
            ],
            "5": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Running to treehouse for [activity_1]",
                    "composition": "Eager arrival",
                    "mood": "Cant wait excitement"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Using secret password at [activity_2]",
                    "composition": "Club rules",
                    "mood": "Playful secrecy"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Reading comics during [activity_3]",
                    "composition": "Private enjoyment",
                    "mood": "Peaceful escape"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Finding hidden treasure at [activity_4]",
                    "composition": "Discovery moment",
                    "mood": "Thrilled surprise"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Watching sunset from treehouse at [activity_5]",
                    "composition": "Golden view",
                    "mood": "Peaceful gratitude"
                }
            ],
            "6": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Secret knock at treehouse for [activity_1]",
                    "composition": "Special entry",
                    "mood": "Exclusive fun"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Pulling up rope ladder at [activity_2]",
                    "composition": "Safe hideaway",
                    "mood": "Adventurous security"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Planning adventures during [activity_3]",
                    "composition": "Map making",
                    "mood": "Imaginative scheming"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Snack time in treehouse at [activity_4]",
                    "composition": "Cozy eating",
                    "mood": "Simple pleasure"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Being king of the forest at [activity_5]",
                    "composition": "Pretend royalty",
                    "mood": "Powerful imagination"
                },
                {
                    "panel": 6,
                    "slot": "activity_6",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Promising to return tomorrow at [activity_6]",
                    "composition": "Until next time",
                    "mood": "Anticipating return"
                }
            ]
        }
    },
    {
        "template_id": 20,
        "name": "Snow Day Wonder",
        "theme": "Magical winter playtime",
        "panels": {
            "2": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Discovering snow for [activity_1]",
                    "composition": "Winter surprise",
                    "mood": "Amazed excitement"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Catching snowflakes during [activity_2]",
                    "composition": "Tongue out joy",
                    "mood": "Silly wonder"
                }
            ],
            "3": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Bundling up for [activity_1]",
                    "composition": "Warm layers",
                    "mood": "Cozy preparation"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Building snowman during [activity_2]",
                    "composition": "Snowy creation",
                    "mood": "Happy building"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Proud of snowman at [activity_3]",
                    "composition": "Creative pride",
                    "mood": "Accomplished joy"
                }
            ],
            "4": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Putting on mittens for [activity_1]",
                    "composition": "Getting ready",
                    "mood": "Eager anticipation"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Making snow angels at [activity_2]",
                    "composition": "Ground art",
                    "mood": "Carefree fun"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Sledding down hill during [activity_3]",
                    "composition": "Speedy slide",
                    "mood": "Thrilling rush"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Hot cocoa warmth after [activity_4]",
                    "composition": "Warming up",
                    "mood": "Cozy happiness"
                }
            ],
            "5": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "First step in fresh snow at [activity_1]",
                    "composition": "Pristine footprint",
                    "mood": "Pioneer excitement"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Rolling giant snowball for [activity_2]",
                    "composition": "Growing ball",
                    "mood": "Determined effort"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Friendly snowball fight at [activity_3]",
                    "composition": "Playful battle",
                    "mood": "Giggly combat"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Building snow fort at [activity_4]",
                    "composition": "Winter castle",
                    "mood": "Architectural pride"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Warm and tired after [activity_5]",
                    "composition": "Peaceful rest",
                    "mood": "Satisfied exhaustion"
                }
            ],
            "6": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Looking out at snow world for [activity_1]",
                    "composition": "Window wonder",
                    "mood": "Magical amazement"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Running into snow at [activity_2]",
                    "composition": "Joyful plunge",
                    "mood": "Wild freedom"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Decorating snowman during [activity_3]",
                    "composition": "Finishing touches",
                    "mood": "Creative satisfaction"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Sliding on ice at [activity_4]",
                    "composition": "Slippery fun",
                    "mood": "Wobbly laughter"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Perfect snowflake catch at [activity_5]",
                    "composition": "Tiny miracle",
                    "mood": "Wonder struck"
                },
                {
                    "panel": 6,
                    "slot": "activity_6",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Dreaming of more snow after [activity_6]",
                    "composition": "Hopeful wish",
                    "mood": "Happy anticipation"
                }
            ]
        }
    },
    {
        "template_id": 21,
        "name": "Wacky Hair Day",
        "theme": "Turning hair into the craziest, funniest styles ever",
        "panels": {
            "2": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Spraying colorful hair paint for [activity_1]",
                    "composition": "Rainbow spray fun",
                    "mood": "Excited mess"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Laughing at wild hair in mirror during [activity_2]",
                    "composition": "Mirror surprise face",
                    "mood": "Hilarious joy"
                }
            ],
            "3": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Teasing hair super tall for [activity_1]",
                    "composition": "Tower hair building",
                    "mood": "Big hair energy"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Adding toys and bows in [activity_2]",
                    "composition": "Hair decoration party",
                    "mood": "Creative giggles"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Hair defying gravity during [activity_3]",
                    "composition": "Floating hair shock",
                    "mood": "Impossible happiness"
                }
            ],
            "4": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Making spiky monster hair for [activity_1]",
                    "composition": "Gel spikes",
                    "mood": "Monster prep"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Turning hair into ice cream cone in [activity_2]",
                    "composition": "Sweet swirl",
                    "mood": "Yummy hair"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Adding googly eyes to hair in [activity_3]",
                    "composition": "Living hair",
                    "mood": "Silly eyes"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Best hair wins funny prize during [activity_4]",
                    "composition": "Winner grin",
                    "mood": "Proud joy"
                }
            ],
            "5": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Starting with plain hair for [activity_1]",
                    "composition": "Before shot",
                    "mood": "Ready for crazy"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Making rainbow streaks in [activity_2]",
                    "composition": "Color explosion",
                    "mood": "Rainbow fun"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Building hair nest for birds in [activity_3]",
                    "composition": "Bird home",
                    "mood": "Tweet tweet"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Hair dancing in wind during [activity_4]",
                    "composition": "Wild hair dance",
                    "mood": "Free joy"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Remembering funny hair day after [activity_5]",
                    "composition": "Happy memory",
                    "mood": "Warm smile"
                }
            ],
            "6": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Planning craziest style for [activity_1]",
                    "composition": "Idea sketching",
                    "mood": "Inspired fun"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Using pipe cleaners as curls in [activity_2]",
                    "composition": "Boing boing",
                    "mood": "Springy hair"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Making hair look like octopus in [activity_3]",
                    "composition": "Tentacle hair",
                    "mood": "Wiggly fun"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Friends copying each others hair in [activity_4]",
                    "composition": "Hair twins",
                    "mood": "Matching giggles"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Group hair flip photo in [activity_5]",
                    "composition": "Epic flip",
                    "mood": "Superstar joy"
                },
                {
                    "panel": 6,
                    "slot": "activity_6",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Planning next wacky hair day for [activity_6]",
                    "composition": "Dreamy look",
                    "mood": "More crazy ahead"
                }
            ]
        }
    },
    {
        "template_id": 22,
        "name": "Puppet Show Adventure",
        "theme": "Putting on a silly puppet show with handmade characters",
        "panels": {
            "2": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Making sock puppet face for [activity_1]",
                    "composition": "Sock crafting",
                    "mood": "Creative excitement"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Puppet singing funny song during [activity_2]",
                    "composition": "Silly voice face",
                    "mood": "Laughing performance"
                }
            ],
            "3": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Drawing eyes on puppet for [activity_1]",
                    "composition": "Googly eyes",
                    "mood": "Silly face making"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Practicing puppet voices in [activity_2]",
                    "composition": "Funny voices",
                    "mood": "Voice giggles"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Audience clapping for puppets during [activity_3]",
                    "composition": "Proud performer",
                    "mood": "Stage joy"
                }
            ],
            "4": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Building cardboard theater for [activity_1]",
                    "composition": "Stage building",
                    "mood": "Builder fun"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Puppets dancing behind curtain in [activity_2]",
                    "composition": "Sneak dance",
                    "mood": "Secret moves"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Puppet telling jokes in [activity_3]",
                    "composition": "Punchline wait",
                    "mood": "Joke anticipation"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Big puppet bow after show in [activity_4]",
                    "composition": "Curtain call",
                    "mood": "Star happiness"
                }
            ],
            "5": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Creating puppet family for [activity_1]",
                    "composition": "Puppet crew",
                    "mood": "Character fun"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Writing silly story for puppets in [activity_2]",
                    "composition": "Story planning",
                    "mood": "Imaginative giggles"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Rehearsing puppet fight scene in [activity_3]",
                    "composition": "Gentle battle",
                    "mood": "Play fighting"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Puppets take final bow during [activity_4]",
                    "composition": "Encore face",
                    "mood": "Applause joy"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Packing puppets carefully after [activity_5]",
                    "composition": "Gentle care",
                    "mood": "Sweet goodbye"
                }
            ],
            "6": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Choosing puppet names for [activity_1]",
                    "composition": "Name tags",
                    "mood": "Funny names"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Making puppet clothes in [activity_2]",
                    "composition": "Tiny fashion",
                    "mood": "Dress up fun"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Puppet tea party scene in [activity_3]",
                    "composition": "Polite sipping",
                    "mood": "Fancy giggles"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Adding surprise guest puppet in [activity_4]",
                    "composition": "Special entrance",
                    "mood": "Guest excitement"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Whole audience laughing at ending in [activity_5]",
                    "composition": "Big laugh",
                    "mood": "Show success"
                },
                {
                    "panel": 6,
                    "slot": "activity_6",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Planning next puppet story for [activity_6]",
                    "composition": "Idea dreaming",
                    "mood": "More shows ahead"
                }
            ]
        }
    },
    {
        "template_id": 23,
        "name": "Backyard Safari",
        "theme": "Exploring the backyard like its a wild jungle",
        "panels": {
            "2": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Putting on explorer hat for [activity_1]",
                    "composition": "Safari ready",
                    "mood": "Adventure excitement"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Spotting giant backyard bug during [activity_2]",
                    "composition": "Bug surprise face",
                    "mood": "Amazed joy"
                }
            ],
            "3": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Making binoculars from hands for [activity_1]",
                    "composition": "Spy pose",
                    "mood": "Searching fun"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Crawling through grass jungle in [activity_2]",
                    "composition": "Low adventure",
                    "mood": "Stealth giggles"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Friendly butterfly landing on nose during [activity_3]",
                    "composition": "Butterfly tickle",
                    "mood": "Magical happiness"
                }
            ],
            "4": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Packing adventure backpack for [activity_1]",
                    "composition": "Snack stuffing",
                    "mood": "Prepared fun"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Crossing the clothesline river in [activity_2]",
                    "composition": "Balance walk",
                    "mood": "Wobbly crossing"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Discovering hidden flower treasure in [activity_3]",
                    "composition": "Pretty find",
                    "mood": "Treasure joy"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Hearing bird concert during [activity_4]",
                    "composition": "Listening wonder",
                    "mood": "Nature music"
                }
            ],
            "5": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Drawing safari map of backyard for [activity_1]",
                    "composition": "Map making",
                    "mood": "Planning adventure"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Following ant trail in [activity_2]",
                    "composition": "Tiny parade",
                    "mood": "Ant watching"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Building stick house for bugs in [activity_3]",
                    "composition": "Bug hotel",
                    "mood": "Kind building"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Ladybug landing on finger during [activity_4]",
                    "composition": "Gentle friend",
                    "mood": "Lucky joy"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Waving goodbye to backyard animals after [activity_5]",
                    "composition": "Sweet farewell",
                    "mood": "Happy explorer"
                }
            ],
            "6": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Whispering safari rules for [activity_1]",
                    "composition": "Quiet talk",
                    "mood": "Secret mission"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Hiding behind bush camouflage in [activity_2]",
                    "composition": "Leaf disguise",
                    "mood": "Sneaky fun"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Taking photos with imaginary camera in [activity_3]",
                    "composition": "Click click",
                    "mood": "Photographer pose"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Naming all the backyard creatures in [activity_4]",
                    "composition": "Name giving",
                    "mood": "Friendly naming"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Finding rainbow after tiny rain in [activity_5]",
                    "composition": "Rainbow wonder",
                    "mood": "Magical end"
                },
                {
                    "panel": 6,
                    "slot": "activity_6",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Planning tomorrows safari for [activity_6]",
                    "composition": "Adventure dreams",
                    "mood": "More exploring"
                }
            ]
        }
    },
    {
        "template_id": 24,
        "name": "Silly Song Concert",
        "theme": "Making up goofy songs and performing them",
        "panels": {
            "2": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Grabbing toy microphone for [activity_1]",
                    "composition": "Rock star pose",
                    "mood": "Stage ready"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Singing about banana phones during [activity_2]",
                    "composition": "Silly lyrics face",
                    "mood": "Song joy"
                }
            ],
            "3": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Writing nonsense lyrics for [activity_1]",
                    "composition": "Rhyme time",
                    "mood": "Word fun"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Dancing with pots and spoons in [activity_2]",
                    "composition": "Kitchen band",
                    "mood": "Noisy fun"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Big finish with silly pose during [activity_3]",
                    "composition": "Dramatic end",
                    "mood": "Concert happiness"
                }
            ],
            "4": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Making cardboard guitar for [activity_1]",
                    "composition": "Instrument craft",
                    "mood": "Rock crafting"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Practicing head banging gently in [activity_2]",
                    "composition": "Careful rock",
                    "mood": "Head fun"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Singing duet with stuffed animal in [activity_3]",
                    "composition": "Animal harmony",
                    "mood": "Friend song"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Encore demanded by family during [activity_4]",
                    "composition": "More more face",
                    "mood": "Star joy"
                }
            ],
            "5": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Setting up bedroom stage for [activity_1]",
                    "composition": "Concert prep",
                    "mood": "Showtime ready"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Inventing dance moves in [activity_2]",
                    "composition": "New steps",
                    "mood": "Move creation"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Singing about flying pizzas in [activity_3]",
                    "composition": "Food song",
                    "mood": "Hungry lyrics"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Whole family joining sing-along in [activity_4]",
                    "composition": "Group chorus",
                    "mood": "Together joy"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Humming new song after show [activity_5]",
                    "composition": "Ear worm",
                    "mood": "Catchy happiness"
                }
            ],
            "6": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Choosing band name for [activity_1]",
                    "composition": "Name brainstorm",
                    "mood": "Silly titles"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Making drum from buckets in [activity_2]",
                    "composition": "Beat making",
                    "mood": "Rhythm fun"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Slow ballad about lost socks in [activity_3]",
                    "composition": "Sad funny song",
                    "mood": "Sock tears"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Fast rap about breakfast in [activity_4]",
                    "composition": "Food rap",
                    "mood": "Quick words"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Grand finale group jump in [activity_5]",
                    "composition": "Jump pose",
                    "mood": "Highest joy"
                },
                {
                    "panel": 6,
                    "slot": "activity_6",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Signing autographs on paper for [activity_6]",
                    "composition": "Famous feeling",
                    "mood": "Rock star dreams"
                }
            ]
        }
    },
    {
        "template_id": 25,
        "name": "Giggle Picnic",
        "theme": "Having the silliest picnic with funny food faces",
        "panels": {
            "2": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Spreading picnic blanket for [activity_1]",
                    "composition": "Blanket toss",
                    "mood": "Picnic ready"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Sandwich smiling back during [activity_2]",
                    "composition": "Food face surprise",
                    "mood": "Yummy laughter"
                }
            ],
            "3": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Packing silly snacks for [activity_1]",
                    "composition": "Basket stuffing",
                    "mood": "Food fun"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Making fruit faces in [activity_2]",
                    "composition": "Edible art",
                    "mood": "Creative eating"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Ant joining picnic politely during [activity_3]",
                    "composition": "Tiny guest",
                    "mood": "Friendly sharing"
                }
            ],
            "4": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Drawing funny picnic menu for [activity_1]",
                    "composition": "Food art",
                    "mood": "Planning giggles"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Balancing plate on head in [activity_2]",
                    "composition": "Plate hat",
                    "mood": "Wobbly serving"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Talking to food before eating in [activity_3]",
                    "composition": "Food chat",
                    "mood": "Polite bites"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Juice box straw mustache during [activity_4]",
                    "composition": "Straw fun",
                    "mood": "Silly drink joy"
                }
            ],
            "5": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Finding perfect picnic spot for [activity_1]",
                    "composition": "Spot hunting",
                    "mood": "Location excitement"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Making cookie monsters in [activity_2]",
                    "composition": "Cookie eyes",
                    "mood": "Monster munch"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Playing food orchestra in [activity_3]",
                    "composition": "Veggie music",
                    "mood": "Noisy eating"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Cloud animals watching picnic in [activity_4]",
                    "composition": "Sky friends",
                    "mood": "Heavenly joy"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Full tummy happy sigh after [activity_5]",
                    "composition": "Satisfied rest",
                    "mood": "Picnic peace"
                }
            ],
            "6": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Inviting stuffed animals to picnic for [activity_1]",
                    "composition": "Guest list",
                    "mood": "Party planning"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Serving tiny plates to toys in [activity_2]",
                    "composition": "Polite serving",
                    "mood": "Host fun"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Singing picnic songs in [activity_3]",
                    "composition": "Food tunes",
                    "mood": "Musical meal"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Playing pass the sandwich in [activity_4]",
                    "composition": "Food game",
                    "mood": "Sharing laughs"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Dessert tower reveal in [activity_5]",
                    "composition": "Sweet surprise",
                    "mood": "Sugar joy"
                },
                {
                    "panel": 6,
                    "slot": "activity_6",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Watching sunset with empty basket after [activity_6]",
                    "composition": "Golden end",
                    "mood": "Perfect day"
                }
            ]
        }
    },
    {
        "template_id": 26,
        "name": "Jumpy Castle Kingdom",
        "theme": "Bouncing like crazy in an inflatable castle",
        "panels": {
            "2": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Running toward bouncy castle for [activity_1]",
                    "composition": "Excited dash",
                    "mood": "Cant wait"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Hair flying while bouncing high during [activity_2]",
                    "composition": "Mid-air joy",
                    "mood": "Flying happiness"
                }
            ],
            "3": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Taking shoes off fast for [activity_1]",
                    "composition": "Quick undress",
                    "mood": "Hurry fun"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "First big bounce in [activity_2]",
                    "composition": "Boing launch",
                    "mood": "Up up joy"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Falling down laughing during [activity_3]",
                    "composition": "Soft landing",
                    "mood": "Giggle pile"
                }
            ],
            "4": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Choosing bouncy castle color for [activity_1]",
                    "composition": "Rainbow pick",
                    "mood": "Color excitement"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Crawling through tunnel in [activity_2]",
                    "composition": "Wobbly crawl",
                    "mood": "Tunnel adventure"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Sliding down fast in [activity_3]",
                    "composition": "Whoosh slide",
                    "mood": "Speed joy"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Super high jump with friends during [activity_4]",
                    "composition": "Group bounce",
                    "mood": "Together fun"
                }
            ],
            "5": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Waiting in line bouncing in place for [activity_1]",
                    "composition": "Impatient hops",
                    "mood": "Anticipation"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Doing bum bounces in [activity_2]",
                    "composition": "Bottom boing",
                    "mood": "Silly sitting"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Playing bouncy tag in [activity_3]",
                    "composition": "Chase bounce",
                    "mood": "Cant catch"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Making bounce wave with everyone in [activity_4]",
                    "composition": "Wave face",
                    "mood": "Group power"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Tired happy legs after bouncing [activity_5]",
                    "composition": "Wobbly walk",
                    "mood": "Best tired"
                }
            ],
            "6": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Planning bounce tricks for [activity_1]",
                    "composition": "Trick talk",
                    "mood": "Strategy fun"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Trying front flip gently in [activity_2]",
                    "composition": "Soft tumble",
                    "mood": "Flip giggles"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Bouncing on knees in [activity_3]",
                    "composition": "Knee boing",
                    "mood": "New way"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Making bounce train with friends in [activity_4]",
                    "composition": "Connected jumps",
                    "mood": "Team bounce"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Highest bounce ever in [activity_5]",
                    "composition": "Sky face",
                    "mood": "Cloud joy"
                },
                {
                    "panel": 6,
                    "slot": "activity_6",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Dreaming of more bounces for [activity_6]",
                    "composition": "Sleepy bounce",
                    "mood": "Happy dreams"
                }
            ]
        }
    },
    {
        "template_id": 27,
        "name": "Funny Face Contest",
        "theme": "Making the silliest faces and laughing together",
        "panels": {
            "2": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Getting ready for face contest for [activity_1]",
                    "composition": "Mirror prep",
                    "mood": "Warm up fun"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Winning with monster face during [activity_2]",
                    "composition": "Scary funny",
                    "mood": "Victory joy"
                }
            ],
            "3": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Practicing fish face for [activity_1]",
                    "composition": "Puffy cheeks",
                    "mood": "Bubble fun"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Copying each others faces in [activity_2]",
                    "composition": "Mirror game",
                    "mood": "Copy giggles"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Cant hold face from laughing during [activity_3]",
                    "composition": "Breaking face",
                    "mood": "Laugh explosion"
                }
            ],
            "4": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Making bunny face for [activity_1]",
                    "composition": "Teeth pose",
                    "mood": "Cute silly"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Slow motion face change in [activity_2]",
                    "composition": "Transform fun",
                    "mood": "Shape shift"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Adding sound effects to faces in [activity_3]",
                    "composition": "Noisy face",
                    "mood": "Sound giggles"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Group funniest face photo in [activity_4]",
                    "composition": "All in face",
                    "mood": "Together joy"
                }
            ],
            "5": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Setting face contest rules for [activity_1]",
                    "composition": "Judge pose",
                    "mood": "Fair play"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Trying elephant trunk face in [activity_2]",
                    "composition": "Arm trunk",
                    "mood": "Long nose"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Making surprised face chain in [activity_3]",
                    "composition": "Shock wave",
                    "mood": "Contagious surprise"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Ultimate silly face combo in [activity_4]",
                    "composition": "Everything face",
                    "mood": "Face champion"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Normal face feels boring after [activity_5]",
                    "composition": "Plain smile",
                    "mood": "Happy normal"
                }
            ],
            "6": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Warming up face muscles for [activity_1]",
                    "composition": "Stretch face",
                    "mood": "Face yoga"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Doing face freeze game in [activity_2]",
                    "composition": "Statue face",
                    "mood": "Hold it"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Making old person face in [activity_3]",
                    "composition": "Wrinkle fun",
                    "mood": "Grandma giggles"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Mirror face battle with friend in [activity_4]",
                    "composition": "Vs face",
                    "mood": "Face fight"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Everyone breaks at once in [activity_5]",
                    "composition": "Laugh collapse",
                    "mood": "Cant stop joy"
                },
                {
                    "panel": 6,
                    "slot": "activity_6",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Smiling normally feels best after [activity_6]",
                    "composition": "Real smile",
                    "mood": "True happiness"
                }
            ]
        }
    },
    {
        "template_id": 28,
        "name": "Blanket Boat Voyage",
        "theme": "Sailing across the floor on a blanket boat",
        "panels": {
            "2": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Climbing aboard blanket boat for [activity_1]",
                    "composition": "Captain pose",
                    "mood": "Sail ready"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Spotting sofa island during [activity_2]",
                    "composition": "Land ahoy face",
                    "mood": "Discovery joy"
                }
            ],
            "3": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Making paper hat for captain for [activity_1]",
                    "composition": "Hat fold",
                    "mood": "Sailor prep"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Rowing across carpet sea in [activity_2]",
                    "composition": "Row row",
                    "mood": "Wave fun"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Friendly pillow whale appears during [activity_3]",
                    "composition": "Whale hello",
                    "mood": "Sea friend joy"
                }
            ],
            "4": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Drawing treasure map for [activity_1]",
                    "composition": "X marks spot",
                    "mood": "Pirate planning"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Sailing past table mountain in [activity_2]",
                    "composition": "Careful steer",
                    "mood": "Navigation fun"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Singing sea shanties in [activity_3]",
                    "composition": "Heave ho",
                    "mood": "Song joy"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Finding cookie treasure in [activity_4]",
                    "composition": "Yum treasure",
                    "mood": "Sweet victory"
                }
            ],
            "5": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Building blanket boat strong for [activity_1]",
                    "composition": "Boat craft",
                    "mood": "Sturdy fun"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Hoisting towel sail in [activity_2]",
                    "composition": "Wind catch",
                    "mood": "Sail up"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Spotting toy fish jumping in [activity_3]",
                    "composition": "Sea life",
                    "mood": "Fish friends"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Gentle wave rocking boat in [activity_4]",
                    "composition": "Rock a bye",
                    "mood": "Calm adventure"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Docking at bed harbor after [activity_5]",
                    "composition": "Safe home",
                    "mood": "Voyage end"
                }
            ],
            "6": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Naming the blanket ship for [activity_1]",
                    "composition": "Ship christening",
                    "mood": "Name pride"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Casting off from couch dock in [activity_2]",
                    "composition": "Departure",
                    "mood": "Bon voyage"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Looking through paper telescope in [activity_3]",
                    "composition": "Far seeing",
                    "mood": "Spotting fun"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Sharing captain duties in [activity_4]",
                    "composition": "Team sail",
                    "mood": "Crew joy"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Sunset over rug ocean in [activity_5]",
                    "composition": "Golden sea",
                    "mood": "Beautiful end"
                },
                {
                    "panel": 6,
                    "slot": "activity_6",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Planning next sea journey for [activity_6]",
                    "composition": "Dream sail",
                    "mood": "More waves"
                }
            ]
        }
    },
    {
        "template_id": 29,
        "name": "Dress-Up Box Magic",
        "theme": "Finding magical costumes in a dress-up box",
        "panels": {
            "2": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Opening old dress-up box for [activity_1]",
                    "composition": "Treasure open",
                    "mood": "Wonder excitement"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Becoming real fairy princess during [activity_2]",
                    "composition": "Magic face",
                    "mood": "Enchanted joy"
                }
            ],
            "3": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Trying on oversized shoes for [activity_1]",
                    "composition": "Clown feet",
                    "mood": "Big step fun"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Mixing costumes together in [activity_2]",
                    "composition": "Crazy combo",
                    "mood": "Silly mix"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Magic costume works during [activity_3]",
                    "composition": "Power face",
                    "mood": "Real magic joy"
                }
            ],
            "4": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Finding sparkly cape in [activity_1]",
                    "composition": "Cape swirl",
                    "mood": "Hero ready"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Wearing crown sideways in [activity_2]",
                    "composition": "Tilt crown",
                    "mood": "Royal funny"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Adding multiple hats in [activity_3]",
                    "composition": "Hat stack",
                    "mood": "Tall head"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Perfect costume found during [activity_4]",
                    "composition": "Yes face",
                    "mood": "Dream come true"
                }
            ],
            "5": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Diving into dress-up box for [activity_1]",
                    "composition": "Costume dive",
                    "mood": "Treasure hunt"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Trying wizard beard in [activity_2]",
                    "composition": "Beard fun",
                    "mood": "Wise silly"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Mixing pirate and fairy in [activity_3]",
                    "composition": "Fairy pirate",
                    "mood": "New character"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Costume gives real powers in [activity_4]",
                    "composition": "Power glow",
                    "mood": "Super joy"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Carefully folding costumes back after [activity_5]",
                    "composition": "Gentle care",
                    "mood": "Magic waiting"
                }
            ],
            "6": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Choosing todays character for [activity_1]",
                    "composition": "Decision time",
                    "mood": "Who today"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Layering many costumes in [activity_2]",
                    "composition": "Costume onion",
                    "mood": "More more"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Adding sound effect props in [activity_3]",
                    "composition": "Noise makers",
                    "mood": "Sound fun"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Creating backstory for character in [activity_4]",
                    "composition": "Story telling",
                    "mood": "Deep voice"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Character comes alive in [activity_5]",
                    "composition": "Alive face",
                    "mood": "Real magic"
                },
                {
                    "panel": 6,
                    "slot": "activity_6",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Saving favorite piece for tomorrow after [activity_6]",
                    "composition": "Special keep",
                    "mood": "Next adventure"
                }
            ]
        }
    },
    {
        "template_id": 30,
        "name": "Shadow Play Theater",
        "theme": "Making funny shadow animals on the wall",
        "panels": {
            "2": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Turning on flashlight for [activity_1]",
                    "composition": "Light on",
                    "mood": "Show starting"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Shadow bunny hopping during [activity_2]",
                    "composition": "Bunny joy face",
                    "mood": "Shadow magic"
                }
            ],
            "3": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Making bird shadow for [activity_1]",
                    "composition": "Wing flap",
                    "mood": "Fly practice"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Shadow dog barking in [activity_2]",
                    "composition": "Woof hands",
                    "mood": "Dog fun"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Shadow monster turns friendly during [activity_3]",
                    "composition": "Scary to nice",
                    "mood": "Friend joy"
                }
            ],
            "4": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Finding perfect wall spot for [activity_1]",
                    "composition": "Wall test",
                    "mood": "Location hunt"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Making butterfly shadow in [activity_2]",
                    "composition": "Pretty wings",
                    "mood": "Flutter fun"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Shadow animals dancing in [activity_3]",
                    "composition": "Shadow party",
                    "mood": "Dance joy"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Making own face shadow during [activity_4]",
                    "composition": "Self shadow",
                    "mood": "Me joy"
                }
            ],
            "5": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Setting up sheet screen for [activity_1]",
                    "composition": "Theater build",
                    "mood": "Show prep"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Practicing shadow cat in [activity_2]",
                    "composition": "Meow hands",
                    "mood": "Cat fun"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Shadow story beginning in [activity_3]",
                    "composition": "Once upon",
                    "mood": "Story time"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Shadow friends hug in [activity_4]",
                    "composition": "Shadow love",
                    "mood": "Warm joy"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Turning light off gently after [activity_5]",
                    "composition": "Dark calm",
                    "mood": "Show over peace"
                }
            ],
            "6": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Learning new shadow trick for [activity_1]",
                    "composition": "Hand practice",
                    "mood": "New skill"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Making elephant shadow in [activity_2]",
                    "composition": "Trunk swing",
                    "mood": "Big animal"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Shadow chase game in [activity_3]",
                    "composition": "Run shadows",
                    "mood": "Catch fun"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Adding voice to shadows in [activity_4]",
                    "composition": "Talking hands",
                    "mood": "Character voices"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Big shadow finale in [activity_5]",
                    "composition": "Grand show",
                    "mood": "Amazing joy"
                },
                {
                    "panel": 6,
                    "slot": "activity_6",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Saving flashlight for next show after [activity_6]",
                    "composition": "Careful save",
                    "mood": "More shadows"
                }
            ]
        }
    },
    {
        "template_id": 31,
        "name": "Animal Friends",
        "theme": "Building joyful connections with animal companions",
        "panels": {
            "2": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Meeting a friendly animal at [activity_1]",
                    "composition": "Curious greeting",
                    "mood": "Gentle wonder"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Laughing as animal plays during [activity_2]",
                    "composition": "Pure delight",
                    "mood": "Animal joy"
                }
            ],
            "3": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Arriving at petting zoo for [activity_1]",
                    "composition": "Animal world entry",
                    "mood": "Excited curiosity"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Gently feeding treats during [activity_2]",
                    "composition": "Gentle connection",
                    "mood": "Careful kindness"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Animal nuzzling close at [activity_3]",
                    "composition": "Tender moment",
                    "mood": "Heart melting"
                }
            ],
            "4": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Learning about animal at [activity_1]",
                    "composition": "Education fun",
                    "mood": "Curious listening"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Playing chase with animal in [activity_2]",
                    "composition": "Playful running",
                    "mood": "Energetic fun"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Grooming animal during [activity_3]",
                    "composition": "Gentle brushing",
                    "mood": "Caring attention"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Sharing special bond at [activity_4]",
                    "composition": "Soul connection",
                    "mood": "Deep friendship"
                }
            ],
            "5": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "First time meeting animal at [activity_1]",
                    "composition": "New friend intro",
                    "mood": "Nervous excitement"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Animal warming up during [activity_2]",
                    "composition": "Trust building",
                    "mood": "Growing comfort"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Playing together at [activity_3]",
                    "composition": "Fun games",
                    "mood": "Playful partnership"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Animal showing love during [activity_4]",
                    "composition": "Love shown",
                    "mood": "Overwhelmed happiness"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Saying see you later at [activity_5]",
                    "composition": "Promise to visit",
                    "mood": "Bittersweet parting"
                }
            ],
            "6": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Preparing animal treats for [activity_1]",
                    "composition": "Gift making",
                    "mood": "Thoughtful love"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Approaching animal home at [activity_2]",
                    "composition": "Gentle approach",
                    "mood": "Respectful visit"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Sharing quiet time during [activity_3]",
                    "composition": "Peaceful together",
                    "mood": "Calm connection"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Animal doing tricks at [activity_4]",
                    "composition": "Showing off",
                    "mood": "Impressed delight"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Best friends forever at [activity_5]",
                    "composition": "BFF moment",
                    "mood": "Eternal bond"
                },
                {
                    "panel": 6,
                    "slot": "activity_6",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Planning next visit after [activity_6]",
                    "composition": "Future dreams",
                    "mood": "Happy anticipation"
                }
            ]
        }
    },
    {
        "template_id": 32,
        "name": "Cloud Explorers",
        "theme": "Finding magic in the sky and weather wonders",
        "panels": {
            "2": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Lying on grass looking up at [activity_1]",
                    "composition": "Relaxed sky watching",
                    "mood": "Peaceful curiosity"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Seeing amazing cloud shape during [activity_2]",
                    "composition": "Amazed sky face",
                    "mood": "Enchanted wonder"
                }
            ],
            "3": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Finding perfect cloud watching spot for [activity_1]",
                    "composition": "Cozy position",
                    "mood": "Comfort seeking"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Pointing at cloud during [activity_2]",
                    "composition": "Discovery point",
                    "mood": "Excited finding"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Imagining cloud story at [activity_3]",
                    "composition": "Dreamy face",
                    "mood": "Imagination soaring"
                }
            ],
            "4": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Spreading blanket for [activity_1]",
                    "composition": "Picnic setup",
                    "mood": "Preparation joy"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Running with wind at [activity_2]",
                    "composition": "Breeze playing",
                    "mood": "Wild freedom"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Flying kite during [activity_3]",
                    "composition": "Kite soaring",
                    "mood": "Sky connection"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Rainbow appearing at [activity_4]",
                    "composition": "Rainbow wonder",
                    "mood": "Magic witnessed"
                }
            ],
            "5": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Morning sky watching at [activity_1]",
                    "composition": "Dawn colors",
                    "mood": "Fresh wonder"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Seeing animal shapes in clouds during [activity_2]",
                    "composition": "Animal clouds",
                    "mood": "Creative seeing"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Breeze picking up hair at [activity_3]",
                    "composition": "Wind embrace",
                    "mood": "Nature touch"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Plane leaving trail during [activity_4]",
                    "composition": "Sky writing",
                    "mood": "Travel dreams"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Sunset clouds at [activity_5]",
                    "composition": "Golden sky",
                    "mood": "Peaceful ending"
                }
            ],
            "6": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Cloud journal ready for [activity_1]",
                    "composition": "Drawing prep",
                    "mood": "Artist explorer"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Chasing cloud shadows on ground at [activity_2]",
                    "composition": "Shadow chase",
                    "mood": "Playful hunt"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Making up cloud names during [activity_3]",
                    "composition": "Naming game",
                    "mood": "Creative thinking"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Gentle rain starting at [activity_4]",
                    "composition": "Rain drops",
                    "mood": "Splash fun"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Double rainbow moment at [activity_5]",
                    "composition": "Double magic",
                    "mood": "Twice the wonder"
                },
                {
                    "panel": 6,
                    "slot": "activity_6",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Drawing cloud memories after [activity_6]",
                    "composition": "Journal art",
                    "mood": "Captured magic"
                }
            ]
        }
    },
    {
        "template_id": 33,
        "name": "Storybook Magic",
        "theme": "Imagination coming alive through reading adventures",
        "panels": {
            "2": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Choosing special book for [activity_1]",
                    "composition": "Library browsing",
                    "mood": "Story hunting"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Eyes wide at magical part during [activity_2]",
                    "composition": "Transported face",
                    "mood": "Book wonder"
                }
            ],
            "3": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Building reading fort for [activity_1]",
                    "composition": "Cozy corner",
                    "mood": "Nesting joy"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Acting out voices during [activity_2]",
                    "composition": "Character play",
                    "mood": "Creative reading"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Favorite page reveal at [activity_3]",
                    "composition": "Best part face",
                    "mood": "Peak excitement"
                }
            ],
            "4": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Snuggling with book buddy for [activity_1]",
                    "composition": "Cuddle reading",
                    "mood": "Warm start"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Dancing like story character in [activity_2]",
                    "composition": "Story dance",
                    "mood": "Living book"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Making sound effects during [activity_3]",
                    "composition": "Noisy reading",
                    "mood": "Interactive story"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Happy ending moment at [activity_4]",
                    "composition": "Satisfied smile",
                    "mood": "Story complete joy"
                }
            ],
            "5": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Visiting library for [activity_1]",
                    "composition": "Book heaven",
                    "mood": "Overwhelmed choice"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Librarian recommending book during [activity_2]",
                    "composition": "Expert help",
                    "mood": "Trust in guides"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Getting lost in story at [activity_3]",
                    "composition": "Deep reading",
                    "mood": "World immersion"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Plot twist reaction during [activity_4]",
                    "composition": "Shocked face",
                    "mood": "Surprised delight"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Dreaming of story after [activity_5]",
                    "composition": "Book dreams",
                    "mood": "Inspired imagination"
                }
            ],
            "6": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Setting up reading nook for [activity_1]",
                    "composition": "Perfect spot",
                    "mood": "Nest building"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Opening brand new book at [activity_2]",
                    "composition": "New book smell",
                    "mood": "Fresh story"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Drawing story characters during [activity_3]",
                    "composition": "Art break",
                    "mood": "Creative pause"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Sharing book with friend at [activity_4]",
                    "composition": "Story sharing",
                    "mood": "Book friendship"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Best book ever realization at [activity_5]",
                    "composition": "Love face",
                    "mood": "Book true love"
                },
                {
                    "panel": 6,
                    "slot": "activity_6",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Placing book on special shelf after [activity_6]",
                    "composition": "Treasure stored",
                    "mood": "Forever keeper"
                }
            ]
        }
    },
    {
        "template_id": 34,
        "name": "Music Makers",
        "theme": "Discovering rhythm melody and the joy of creating sounds",
        "panels": {
            "2": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Picking up instrument for [activity_1]",
                    "composition": "First touch",
                    "mood": "Curious testing"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Playing song triumphantly during [activity_2]",
                    "composition": "Music joy face",
                    "mood": "Rhythm victory"
                }
            ],
            "3": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Entering music room for [activity_1]",
                    "composition": "Sound space",
                    "mood": "Instrument wonder"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Learning notes during [activity_2]",
                    "composition": "Practice focus",
                    "mood": "Determined learning"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "First complete song at [activity_3]",
                    "composition": "Achievement face",
                    "mood": "Musical pride"
                }
            ],
            "4": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Making instruments from objects for [activity_1]",
                    "composition": "DIY music",
                    "mood": "Creative crafting"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Marching to beat during [activity_2]",
                    "composition": "Parade march",
                    "mood": "Rhythm movement"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Jamming with friends at [activity_3]",
                    "composition": "Band together",
                    "mood": "Harmony joy"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Solo performance shine during [activity_4]",
                    "composition": "Star moment",
                    "mood": "Confident glory"
                }
            ],
            "5": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Listening to different sounds for [activity_1]",
                    "composition": "Sound exploring",
                    "mood": "Audio curiosity"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Clapping rhythm during [activity_2]",
                    "composition": "Body percussion",
                    "mood": "Beat feeling"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Singing along at [activity_3]",
                    "composition": "Voice freedom",
                    "mood": "Singing joy"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Making up own melody during [activity_4]",
                    "composition": "Composition moment",
                    "mood": "Creator pride"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Humming new tune after [activity_5]",
                    "composition": "Music memory",
                    "mood": "Melody heart"
                }
            ],
            "6": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Choosing favorite instrument for [activity_1]",
                    "composition": "Selection moment",
                    "mood": "Music calling"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Dancing while playing at [activity_2]",
                    "composition": "Dance music",
                    "mood": "Body expression"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Teaching friend to play during [activity_3]",
                    "composition": "Sharing music",
                    "mood": "Teacher joy"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Recording music at [activity_4]",
                    "composition": "Capture sound",
                    "mood": "Professional feel"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Playing for family at [activity_5]",
                    "composition": "Concert face",
                    "mood": "Loved performer"
                },
                {
                    "panel": 6,
                    "slot": "activity_6",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Dreaming of next song after [activity_6]",
                    "composition": "Music dreams",
                    "mood": "Future melodies"
                }
            ]
        }
    },
    {
        "template_id": 35,
        "name": "Kindness Garden",
        "theme": "Planting seeds of kindness that bloom into happiness",
        "panels": {
            "2": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Preparing kind gift for [activity_1]",
                    "composition": "Thoughtful making",
                    "mood": "Giving heart"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Seeing recipients smile during [activity_2]",
                    "composition": "Joy spread",
                    "mood": "Kindness returned"
                }
            ],
            "3": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Making kindness cards for [activity_1]",
                    "composition": "Heart creation",
                    "mood": "Love crafting"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Delivering surprise during [activity_2]",
                    "composition": "Secret giving",
                    "mood": "Anonymous joy"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Watching kindness spread at [activity_3]",
                    "composition": "Ripple effect",
                    "mood": "Heart overflowing"
                }
            ],
            "4": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Choosing flowers to share for [activity_1]",
                    "composition": "Flower picking",
                    "mood": "Beauty sharing"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Helping elderly neighbor during [activity_2]",
                    "composition": "Community care",
                    "mood": "Helpful spirit"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Complimenting stranger at [activity_3]",
                    "composition": "Kind words",
                    "mood": "Brave kindness"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Thank you hug received during [activity_4]",
                    "composition": "Gratitude embrace",
                    "mood": "Kindness circle"
                }
            ],
            "5": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Making kindness plan for [activity_1]",
                    "composition": "Good deed list",
                    "mood": "Strategic love"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Sharing lunch with lonely friend during [activity_2]",
                    "composition": "Friendship offering",
                    "mood": "Including heart"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Cheering up sad person at [activity_3]",
                    "composition": "Comfort giving",
                    "mood": "Empathy action"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Kindness coming back during [activity_4]",
                    "composition": "Returned love",
                    "mood": "Universe balance"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Feeling warm glow after [activity_5]",
                    "composition": "Inner light",
                    "mood": "Kindness reward"
                }
            ],
            "6": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Writing thank you notes for [activity_1]",
                    "composition": "Gratitude practice",
                    "mood": "Appreciation mindset"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Donating toys during [activity_2]",
                    "composition": "Generous giving",
                    "mood": "Sharing abundance"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Helping with chores at [activity_3]",
                    "composition": "Family helper",
                    "mood": "Contribution joy"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Standing up for friend during [activity_4]",
                    "composition": "Brave defender",
                    "mood": "Protective love"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Community thanking during [activity_5]",
                    "composition": "Recognition moment",
                    "mood": "Public appreciation"
                },
                {
                    "panel": 6,
                    "slot": "activity_6",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Planning more kindness after [activity_6]",
                    "composition": "Endless giving",
                    "mood": "Kindness lifestyle"
                }
            ]
        }
    },
    {
        "template_id": 36,
        "name": "Starlight Dreamers",
        "theme": "Finding comfort and wonder in nighttime rituals and celestial magic",
        "panels": {
            "2": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Setting up stargazing spot for [activity_1]",
                    "composition": "Night preparation",
                    "mood": "Cosmic anticipation"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Seeing shooting star during [activity_2]",
                    "composition": "Star struck face",
                    "mood": "Wish magic"
                }
            ],
            "3": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Spreading blanket under stars for [activity_1]",
                    "composition": "Cozy setup",
                    "mood": "Night comfort"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Pointing out constellations during [activity_2]",
                    "composition": "Star teaching",
                    "mood": "Cosmic knowledge"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Making wish on brightest star at [activity_3]",
                    "composition": "Wish face",
                    "mood": "Magical belief"
                }
            ],
            "4": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Preparing warm cocoa for [activity_1]",
                    "composition": "Cozy drink",
                    "mood": "Warm beginning"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Walking to stargazing spot during [activity_2]",
                    "composition": "Night adventure",
                    "mood": "Quiet excitement"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Telling star stories at [activity_3]",
                    "composition": "Story sharing",
                    "mood": "Imaginative tales"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Moon glowing bright during [activity_4]",
                    "composition": "Moon awe",
                    "mood": "Celestial wonder"
                }
            ],
            "5": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Sunset watching before stars at [activity_1]",
                    "composition": "Day ending",
                    "mood": "Transition magic"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "First star appearing during [activity_2]",
                    "composition": "Star hello",
                    "mood": "Evening greeting"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Counting stars at [activity_3]",
                    "composition": "Endless counting",
                    "mood": "Infinite wonder"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Milky Way visible during [activity_4]",
                    "composition": "Galaxy awe",
                    "mood": "Universe connection"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Sleepy under stars after [activity_5]",
                    "composition": "Peaceful rest",
                    "mood": "Cosmic comfort"
                }
            ],
            "6": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Checking star map for [activity_1]",
                    "composition": "Navigator prep",
                    "mood": "Explorer mindset"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Setting up telescope during [activity_2]",
                    "composition": "Science fun",
                    "mood": "Closer look"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Finding planet at [activity_3]",
                    "composition": "Planet discovery",
                    "mood": "Space explorer"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Snuggling in sleeping bag during [activity_4]",
                    "composition": "Cozy warmth",
                    "mood": "Wrapped comfort"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Meteor shower moment at [activity_5]",
                    "composition": "Sky fireworks",
                    "mood": "Breathless magic"
                },
                {
                    "panel": 6,
                    "slot": "activity_6",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Falling asleep under stars after [activity_6]",
                    "composition": "Star blanket",
                    "mood": "Dreaming of cosmos"
                }
            ]
        }
    },
    {
        "template_id": 37,
        "name": "Ocean Discovery",
        "theme": "Exploring underwater wonders and beach treasures",
        "panels": {
            "2": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "First ocean view for [activity_1]",
                    "composition": "Horizon reveal",
                    "mood": "Big blue wonder"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Finding special shell during [activity_2]",
                    "composition": "Treasure found",
                    "mood": "Ocean gift joy"
                }
            ],
            "3": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Putting on snorkel gear for [activity_1]",
                    "composition": "Dive prep",
                    "mood": "Underwater ready"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Seeing colorful fish during [activity_2]",
                    "composition": "Fish parade",
                    "mood": "Rainbow sea"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Coral reef amazement at [activity_3]",
                    "composition": "Underwater city",
                    "mood": "Ocean wonder"
                }
            ],
            "4": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Tide pool discovering at [activity_1]",
                    "composition": "Mini ocean",
                    "mood": "Small world"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Following crab during [activity_2]",
                    "composition": "Crab walk",
                    "mood": "Sideways chase"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Feeling starfish at [activity_3]",
                    "composition": "Gentle touch",
                    "mood": "Sea creature friend"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Finding sea glass during [activity_4]",
                    "composition": "Smooth treasure",
                    "mood": "Beach jewel joy"
                }
            ],
            "5": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Beach exploration start at [activity_1]",
                    "composition": "Adventure begins",
                    "mood": "Discovery spirit"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Watching hermit crabs during [activity_2]",
                    "composition": "Shell homes",
                    "mood": "Creature curiosity"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Swimming with fish at [activity_3]",
                    "composition": "Ocean friend",
                    "mood": "Fish dance"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Dolphin sighting during [activity_4]",
                    "composition": "Dolphin smile",
                    "mood": "Magic encounter"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Collecting shells after [activity_5]",
                    "composition": "Beach treasures",
                    "mood": "Ocean gifts"
                }
            ],
            "6": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Packing ocean adventure kit for [activity_1]",
                    "composition": "Explorer prep",
                    "mood": "Beach scientist"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Wading into water at [activity_2]",
                    "composition": "Water entry",
                    "mood": "Brave steps"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Underwater exploring during [activity_3]",
                    "composition": "Sea safari",
                    "mood": "Deep discovery"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Building reef castle at [activity_4]",
                    "composition": "Sandy art",
                    "mood": "Ocean creation"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Best ocean moment at [activity_5]",
                    "composition": "Sea joy",
                    "mood": "Perfect discovery"
                },
                {
                    "panel": 6,
                    "slot": "activity_6",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Saying bye to ocean after [activity_6]",
                    "composition": "Wave goodbye",
                    "mood": "Until next time"
                }
            ]
        }
    },
    {
        "template_id": 38,
        "name": "Bubble Bath Party",
        "theme": "Splashing fun in a magical bubble wonderland",
        "panels": {
            "2": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Running bath with bubbles for [activity_1]",
                    "composition": "Bubble mountain",
                    "mood": "Fizzy excitement"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Bubble beard laughing during [activity_2]",
                    "composition": "Foam face",
                    "mood": "Silly clean joy"
                }
            ],
            "3": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Adding bubble bath for [activity_1]",
                    "composition": "Magic pouring",
                    "mood": "Potion excitement"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Making bubble sculptures during [activity_2]",
                    "composition": "Foam art",
                    "mood": "Creative clean"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Catching floating bubble at [activity_3]",
                    "composition": "Bubble catch",
                    "mood": "Pop joy"
                }
            ],
            "4": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Choosing bath toys for [activity_1]",
                    "composition": "Toy selection",
                    "mood": "Play planning"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Boat race in tub during [activity_2]",
                    "composition": "Tub sailing",
                    "mood": "Wave fun"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Building bubble tower at [activity_3]",
                    "composition": "Foam castle",
                    "mood": "Building joy"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Biggest splash ever during [activity_4]",
                    "composition": "Splash face",
                    "mood": "Wet happiness"
                }
            ],
            "5": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Bath bomb fizzing for [activity_1]",
                    "composition": "Color explosion",
                    "mood": "Magic water"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Blowing bubbles in bath during [activity_2]",
                    "composition": "Bubble breath",
                    "mood": "Floaty fun"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Submarine diving at [activity_3]",
                    "composition": "Under bubbles",
                    "mood": "Deep dive"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Rainbow in bubbles during [activity_4]",
                    "composition": "Bubble rainbow",
                    "mood": "Magical colors"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Wrapping in warm towel after [activity_5]",
                    "composition": "Cozy wrap",
                    "mood": "Clean and warm"
                }
            ],
            "6": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Testing water temperature for [activity_1]",
                    "composition": "Perfect warmth",
                    "mood": "Cozy ready"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Jumping into bubbles at [activity_2]",
                    "composition": "Foam splash",
                    "mood": "Bubble dive"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Singing bath songs during [activity_3]",
                    "composition": "Echo voice",
                    "mood": "Bathroom concert"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Playing with squirt toys at [activity_4]",
                    "composition": "Water weapons",
                    "mood": "Spray battle"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Giant bubble pop during [activity_5]",
                    "composition": "Pop joy",
                    "mood": "Bubble burst"
                },
                {
                    "panel": 6,
                    "slot": "activity_6",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Squeaky clean and happy after [activity_6]",
                    "composition": "Fresh glow",
                    "mood": "Bath complete"
                }
            ]
        }
    },
    {
        "template_id": 39,
        "name": "Dance Party Fever",
        "theme": "Moving grooving and expressing through dance",
        "panels": {
            "2": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Music starting for [activity_1]",
                    "composition": "Ready to move",
                    "mood": "Beat beginning"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Best move ever during [activity_2]",
                    "composition": "Dance face",
                    "mood": "Groove glory"
                }
            ],
            "3": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Warming up body for [activity_1]",
                    "composition": "Stretch time",
                    "mood": "Body awakening"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Learning new moves during [activity_2]",
                    "composition": "Step learning",
                    "mood": "Move copying"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Freestyle magic at [activity_3]",
                    "composition": "Free spirit",
                    "mood": "Dance freedom"
                }
            ],
            "4": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Choosing dance outfit for [activity_1]",
                    "composition": "Style pick",
                    "mood": "Fashion fun"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Group dance starting during [activity_2]",
                    "composition": "Together moves",
                    "mood": "Sync joy"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Spinning around at [activity_3]",
                    "composition": "Twirl time",
                    "mood": "Dizzy fun"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Dance battle win during [activity_4]",
                    "composition": "Victory face",
                    "mood": "Dance champion"
                }
            ],
            "5": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Setting up dance floor for [activity_1]",
                    "composition": "Stage prep",
                    "mood": "Party ready"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Slow song gentle moves during [activity_2]",
                    "composition": "Soft sway",
                    "mood": "Graceful feeling"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Fast song energy at [activity_3]",
                    "composition": "High energy",
                    "mood": "Crazy moves"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Making up signature move during [activity_4]",
                    "composition": "Signature creation",
                    "mood": "Original style"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Cool down stretch after [activity_5]",
                    "composition": "Body thanks",
                    "mood": "Happy tired"
                }
            ],
            "6": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Making playlist for [activity_1]",
                    "composition": "Song selection",
                    "mood": "Beat choosing"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "First dance break at [activity_2]",
                    "composition": "Initial moves",
                    "mood": "Starting groove"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Teaching dance to friend during [activity_3]",
                    "composition": "Dance teacher",
                    "mood": "Sharing moves"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Conga line forming at [activity_4]",
                    "composition": "Line dance",
                    "mood": "Train fun"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Favorite song moment during [activity_5]",
                    "composition": "Best beat",
                    "mood": "Peak dance"
                },
                {
                    "panel": 6,
                    "slot": "activity_6",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Last dance of night after [activity_6]",
                    "composition": "Final moves",
                    "mood": "Dance memories"
                }
            ]
        }
    },
    {
        "template_id": 40,
        "name": "Hide and Seek Champions",
        "theme": "Finding the best hiding spots and seeking adventures",
        "panels": {
            "2": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Squeezing into hiding spot for [activity_1]",
                    "composition": "Perfect hide",
                    "mood": "Sneaky excitement"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Being found with giggles during [activity_2]",
                    "composition": "Found face",
                    "mood": "Caught joy"
                }
            ],
            "3": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Counting at home base for [activity_1]",
                    "composition": "Eyes covered",
                    "mood": "Ready set go"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Searching everywhere during [activity_2]",
                    "composition": "Hunter mode",
                    "mood": "Detective search"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Finding hidden friend at [activity_3]",
                    "composition": "Gotcha face",
                    "mood": "Discovery thrill"
                }
            ],
            "4": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Scouting best spots for [activity_1]",
                    "composition": "Strategy forming",
                    "mood": "Clever planning"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Tiptoeing to spot during [activity_2]",
                    "composition": "Silent feet",
                    "mood": "Ninja mode"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Holding breath while hiding at [activity_3]",
                    "composition": "Super still",
                    "mood": "Invisible feeling"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Last one found victory during [activity_4]",
                    "composition": "Champion face",
                    "mood": "Hiding master"
                }
            ],
            "5": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "full_body",
                    "description": "Deciding whos it for [activity_1]",
                    "composition": "Fair picking",
                    "mood": "Game start"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Running to secret spot during [activity_2]",
                    "composition": "Dash to hide",
                    "mood": "Speed hiding"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Seeker getting closer at [activity_3]",
                    "composition": "Danger near",
                    "mood": "Heart pounding"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Epic escape to base during [activity_4]",
                    "composition": "Race face",
                    "mood": "Thrilling dash"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Safe at base celebrating after [activity_5]",
                    "composition": "Victory pose",
                    "mood": "Winning feeling"
                }
            ],
            "6": [
                {
                    "panel": 1,
                    "slot": "activity_1",
                    "narrative_type": "establishing",
                    "view": "half_body",
                    "description": "Agreeing on boundaries for [activity_1]",
                    "composition": "Rule setting",
                    "mood": "Fair play"
                },
                {
                    "panel": 2,
                    "slot": "activity_2",
                    "narrative_type": "rising",
                    "view": "full_body",
                    "description": "Scattering to hide at [activity_2]",
                    "composition": "Everyone runs",
                    "mood": "Chaos fun"
                },
                {
                    "panel": 3,
                    "slot": "activity_3",
                    "narrative_type": "rising",
                    "view": "three_quarter",
                    "description": "Creative hiding spot at [activity_3]",
                    "composition": "Genius location",
                    "mood": "Smart hiding"
                },
                {
                    "panel": 4,
                    "slot": "activity_4",
                    "narrative_type": "rising",
                    "view": "half_body",
                    "description": "Distracting seeker during [activity_4]",
                    "composition": "Clever trick",
                    "mood": "Sneaky help"
                },
                {
                    "panel": 5,
                    "slot": "activity_5",
                    "narrative_type": "climax",
                    "view": "face_closeup",
                    "description": "Best game ever during [activity_5]",
                    "composition": "Joy burst",
                    "mood": "Ultimate fun"
                },
                {
                    "panel": 6,
                    "slot": "activity_6",
                    "narrative_type": "resolution",
                    "view": "profile",
                    "description": "Planning rematch after [activity_6]",
                    "composition": "Next game",
                    "mood": "Eager again"
                }
            ]
        }
    }]


def get_all_templates():
    """Get list of all templates with basic info."""
    return [
        {
            "template_id": t["template_id"],
            "name": t["name"],
            "theme": t["theme"]
        }
        for t in STORY_TEMPLATES
    ]


def get_template(template_id: int):
    """Get a template by ID."""
    for t in STORY_TEMPLATES:
        if t["template_id"] == template_id:
            return t
    return None


def get_template_frames(template_id: int, panel_count: int):
    """Get frame specifications for a template and panel count."""
    template = get_template(template_id)
    if not template:
        return None
    
    frame_key = str(panel_count)
    if frame_key not in template["panels"]:
        return None
    
    return template["panels"][frame_key]


def get_random_template():
    """Get a random template."""
    import random
    return random.choice(STORY_TEMPLATES)
