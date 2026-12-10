"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'Loot ESP': 'Loot ESP for Gray Zone Warfare.',
    'Aimbot': 'Preset Aimbot on the Gray Zone Warfare page.',
    'Task Tracker': 'Gray Zone Warfare entry called Task Tracker.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# 52yr-0d3d
