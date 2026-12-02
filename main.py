import os

PIZZA_PITCH = (
    'Forget cardboard "fit" crusts: this 1 kg pan pizza packs ~160 g of protein '
    "using supermarket staples and one 240\u00b0C home oven. Knead 220 g bread "
    "flour with 230 g Greek yogurt for a chewy, blistered 450 g dough\u2014no "
    "yeast wait\u2014then layer 120 g garlicky crushed tomatoes, 160 g bubbling "
    "part-skim mozzarella, 40 g nutty Parmesan, 180 g seared chili-garlic "
    "chicken, and 50 g charred red onion and jalape\u00f1os. Bake 14 minutes on "
    "a preheated tray for crisp golden edges, real cheese pull, and a whole "
    "kilo of legitimate pizza you can crush guilt-free tonight."
)


def emit_pizza_pitch() -> None:
    assert 1 <= len(PIZZA_PITCH) <= 600
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(PIZZA_PITCH)


if __name__ == "__main__":
    emit_pizza_pitch()
